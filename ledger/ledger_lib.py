#!/usr/bin/env python3
"""Project-ledger format: parser, validator and renderer.

Standard library only. ``ledger.yaml`` uses a deliberately small YAML
subset so no third-party parser is needed:

- ``key: value`` mappings, nested by indentation (2 spaces per level),
- ``- item`` lists, including lists of mappings (``- key: value`` with the
  remaining keys indented under the item),
- scalars: plain text, "double-quoted" text, true/false, null, ``[]``,
- full-line ``#`` comments and blank lines.

Anything outside that subset (anchors, flow mappings, multi-line strings)
is rejected with a clear error instead of being silently misread.
"""
from __future__ import annotations

import re
from datetime import date, datetime
from pathlib import Path

STATUSES = ("active", "paused", "done")
OWNERS = ("user", "agent")
TOP_LEVEL = (
    "project", "goal", "status", "constraints", "decisions",
    "state", "open_items", "approvals", "log",
)


class LedgerError(ValueError):
    """Raised when a ledger file cannot be parsed."""


# --------------------------------------------------------------------------
# Parsing (YAML subset)
# --------------------------------------------------------------------------

def _scalar(text: str):
    text = text.strip()
    if text in ("", "null", "~"):
        return None
    if text == "[]":
        return []
    if text == "{}":
        return {}
    if text.lower() in ("true", "false"):
        return text.lower() == "true"
    if len(text) >= 2 and text[0] == '"' and text[-1] == '"':
        return text[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    if len(text) >= 2 and text[0] == "'" and text[-1] == "'":
        return text[1:-1].replace("''", "'")
    return text


def _lines(text: str) -> list[tuple[int, str, int]]:
    out = []
    for number, raw in enumerate(text.splitlines(), 1):
        if "\t" in raw[: len(raw) - len(raw.lstrip())]:
            raise LedgerError(f"line {number}: tabs are not allowed for indentation")
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        out.append((indent, stripped, number))
    return out


def _parse_block(lines, index, indent):
    """Parse the block starting at lines[index] with the given indent."""
    if index >= len(lines):
        return None, index
    first_indent, first_text, _ = lines[index]
    if first_indent < indent:
        return None, index
    if first_text.startswith("- ") or first_text == "-":
        return _parse_list(lines, index, first_indent)
    return _parse_map(lines, index, first_indent)


def _parse_map(lines, index, indent):
    result: dict = {}
    while index < len(lines):
        line_indent, text, number = lines[index]
        if line_indent < indent:
            break
        if line_indent > indent:
            raise LedgerError(f"line {number}: unexpected indentation")
        if text.startswith("- "):
            break
        match = re.match(r"^([A-Za-z0-9_-]+):(?:\s+(.*))?$", text)
        if not match:
            raise LedgerError(f"line {number}: expected 'key: value', got {text!r}")
        key, value = match.group(1), match.group(2)
        if key in result:
            raise LedgerError(f"line {number}: duplicate key {key!r}")
        index += 1
        if value is not None and value.strip() != "":
            result[key] = _scalar(value)
        elif index < len(lines) and lines[index][0] > indent:
            result[key], index = _parse_block(lines, index, lines[index][0])
        elif (
            index < len(lines)
            and lines[index][0] == indent
            and (lines[index][1].startswith("- ") or lines[index][1] == "-")
        ):
            # YAML allows a list at the same indent as its key.
            result[key], index = _parse_list(lines, index, indent)
        else:
            result[key] = None
    return result, index


def _parse_list(lines, index, indent):
    result: list = []
    while index < len(lines):
        line_indent, text, number = lines[index]
        if line_indent != indent or not (text.startswith("- ") or text == "-"):
            break
        item_text = text[1:].strip()
        index += 1
        if not item_text:
            if index < len(lines) and lines[index][0] > indent:
                value, index = _parse_block(lines, index, lines[index][0])
                result.append(value)
            else:
                result.append(None)
            continue
        match = re.match(r"^([A-Za-z0-9_-]+):(?:\s+(.*))?$", item_text)
        if match:
            # Mapping item: first key on the dash line, rest indented under it.
            item: dict = {}
            key, value = match.group(1), match.group(2)
            if value is not None and value.strip() != "":
                item[key] = _scalar(value)
            elif index < len(lines) and lines[index][0] > indent + 2:
                item[key], index = _parse_block(lines, index, lines[index][0])
            else:
                item[key] = None
            if index < len(lines) and lines[index][0] == indent + 2:
                rest, index = _parse_map(lines, index, indent + 2)
                for rest_key, rest_value in rest.items():
                    if rest_key in item:
                        raise LedgerError(f"duplicate key {rest_key!r} in list item")
                    item[rest_key] = rest_value
            result.append(item)
        else:
            result.append(_scalar(item_text))
    return result, index


def parse_ledger(text: str) -> dict:
    lines = _lines(text)
    if not lines:
        raise LedgerError("ledger is empty")
    value, index = _parse_block(lines, 0, lines[0][0])
    if index != len(lines):
        raise LedgerError(f"line {lines[index][2]}: could not parse the rest of the file")
    if not isinstance(value, dict):
        raise LedgerError("ledger top level must be a mapping")
    return value


def load_ledger(path) -> dict:
    return parse_ledger(Path(path).read_text(encoding="utf-8"))


# --------------------------------------------------------------------------
# Validation
# --------------------------------------------------------------------------

def _parse_date(value) -> date | None:
    if not isinstance(value, str):
        return None
    text = value.strip()
    for fmt in ("%Y-%m-%d", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M"):
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    try:
        return datetime.fromisoformat(text.replace("Z", "+00:00")).date()
    except ValueError:
        return None


def validate_ledger(ledger: dict, today: date | None = None,
                    stale_days: int = 30) -> tuple[list[str], list[str]]:
    """Return (errors, warnings). Errors break the schema; warnings are
    staleness/expiry signals a human or agent should look at."""
    errors: list[str] = []
    warnings: list[str] = []
    today = today or date.today()

    for key in ledger:
        if key not in TOP_LEVEL:
            errors.append(f"unknown top-level field {key!r}")
    for field in ("project", "goal", "status"):
        if not ledger.get(field):
            errors.append(f"missing required field {field!r}")
    if ledger.get("status") and ledger["status"] not in STATUSES:
        errors.append(f"status must be one of {STATUSES}, got {ledger['status']!r}")

    def entries(name):
        value = ledger.get(name)
        if value is None:
            return []
        if not isinstance(value, list):
            errors.append(f"{name} must be a list")
            return []
        return value

    def require(name, entry, fields):
        if not isinstance(entry, dict):
            errors.append(f"{name} entry must be a mapping, got {entry!r}")
            return False
        ok = True
        for field in fields:
            if entry.get(field) in (None, ""):
                errors.append(f"{name} entry missing {field!r} (provenance is required): {entry!r}")
                ok = False
        return ok

    def check_date(name, entry, field, required=True):
        value = entry.get(field)
        if value in (None, ""):
            return None
        parsed = _parse_date(value)
        if parsed is None:
            errors.append(f"{name} entry {field} is not an ISO date: {value!r}")
        return parsed

    for entry in entries("constraints"):
        if require("constraints", entry, ("rule", "set_by", "date", "source")):
            check_date("constraints", entry, "date")

    for entry in entries("decisions"):
        if require("decisions", entry,
                   ("choice", "alternatives", "decided_by", "date", "reversible")):
            check_date("decisions", entry, "date")
            if not isinstance(entry.get("reversible"), bool):
                errors.append(f"decisions entry reversible must be true/false: {entry!r}")

    state = ledger.get("state")
    if state is not None:
        if not isinstance(state, dict):
            errors.append("state must be a mapping of name -> {value, verified_at, how}")
        else:
            for name, entry in state.items():
                if not isinstance(entry, dict):
                    errors.append(f"state.{name} must be a mapping with value/verified_at/how")
                    continue
                for field in ("value", "verified_at", "how"):
                    if entry.get(field) in (None, ""):
                        errors.append(f"state.{name} missing {field!r}: state requires evidence")
                verified = check_date(f"state.{name}", entry, "verified_at")
                if verified and (today - verified).days > stale_days:
                    warnings.append(
                        f"state.{name} is stale: verified {verified.isoformat()} "
                        f"({(today - verified).days} days ago, limit {stale_days})"
                    )

    for entry in entries("open_items"):
        if require("open_items", entry, ("task", "owner", "next_step")):
            if entry.get("owner") not in OWNERS:
                errors.append(f"open_items owner must be one of {OWNERS}: {entry!r}")

    for entry in entries("approvals"):
        if require("approvals", entry, ("what", "scope", "date")):
            check_date("approvals", entry, "date")
            expires = check_date("approvals", entry, "expires", required=False)
            if expires and expires < today:
                warnings.append(
                    f"approval expired {expires.isoformat()}: {entry.get('what')!r} "
                    f"(scope: {entry.get('scope')!r})"
                )

    for entry in entries("log"):
        if require("log", entry, ("at", "actor", "change", "evidence")):
            check_date("log", entry, "at")

    return errors, warnings


# --------------------------------------------------------------------------
# Rendering
# --------------------------------------------------------------------------

def _cell(value) -> str:
    if value is None:
        return ""
    if isinstance(value, bool):
        return "yes" if value else "no"
    return str(value).replace("|", "\\|").replace("\n", " ")


def render_ledger(ledger: dict) -> str:
    lines = [
        f"# Project ledger: {_cell(ledger.get('project'))}",
        "",
        f"**Goal:** {_cell(ledger.get('goal'))}",
        "",
        f"**Status:** {_cell(ledger.get('status'))}",
        "",
        "> Generated from `ledger.yaml` by `ledger/render_ledger.py`. "
        "Edit the YAML, not this file.",
        "",
    ]

    def section(title, rows, headers, keys):
        lines.append(f"## {title}")
        lines.append("")
        if not rows:
            lines.append("_None recorded._")
            lines.append("")
            return
        lines.append("| " + " | ".join(headers) + " |")
        lines.append("|" + "---|" * len(headers))
        for row in rows:
            lines.append("| " + " | ".join(_cell(row.get(h_key)) for h_key in keys) + " |")
        lines.append("")

    section("Constraints (binding)", ledger.get("constraints") or [],
            ["Rule", "Set by", "Date", "Source"], ["rule", "set_by", "date", "source"])

    section("Decisions", ledger.get("decisions") or [],
            ["Choice", "Alternatives considered", "Decided by", "Date", "Reversible"], ["choice", "alternatives", "decided_by", "date", "reversible"])

    lines.append("## Current state (verified facts only)")
    lines.append("")
    state = ledger.get("state") or {}
    if not state:
        lines.append("_None recorded._")
        lines.append("")
    else:
        lines.append("| Fact | Value | Verified at | How |")
        lines.append("|---|---|---|---|")
        for name in sorted(state):
            entry = state[name] or {}
            lines.append(
                f"| {_cell(name)} | {_cell(entry.get('value'))} | "
                f"{_cell(entry.get('verified_at'))} | {_cell(entry.get('how'))} |"
            )
        lines.append("")

    section("Open items", ledger.get("open_items") or [],
            ["Task", "Owner", "Blocked by", "Next step"], ["task", "owner", "blocked_by", "next_step"])

    section("Approvals", ledger.get("approvals") or [],
            ["What", "Scope", "Date", "Expires"], ["what", "scope", "date", "expires"])

    section("Log (append-only)", ledger.get("log") or [],
            ["At", "Actor", "Change", "Evidence"], ["at", "actor", "change", "evidence"])

    return "\n".join(lines).rstrip() + "\n"
