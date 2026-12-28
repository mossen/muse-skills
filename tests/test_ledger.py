#!/usr/bin/env python3
"""Tests for the project-ledger tooling in ledger/. Standard library only."""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ledger"))

from ledger_lib import (  # noqa: E402
    LedgerError,
    load_ledger,
    parse_ledger,
    render_ledger,
    validate_ledger,
)

TODAY = date(2026, 12, 28)

VALID = """
project: "Demo"
goal: "Ship it"
status: active
constraints:
  - rule: "No fixed counts in public copy"
    set_by: "Owner"
    date: 2026-12-27
    source: "Owner said so in chat"
decisions:
  - choice: "Small first"
    alternatives: "Big launch"
    decided_by: "Owner"
    date: 2026-12-27
    reversible: true
state:
  repo_head:
    value: "abc1234"
    verified_at: 2026-12-28
    how: "git log -1"
open_items:
  - task: "Pick a name"
    owner: user
    blocked_by: ""
    next_step: "Owner chooses"
approvals: []
log:
  - at: 2026-12-28
    actor: "agent"
    change: "Created the ledger"
    evidence: "this file"
"""


class TestParsing(unittest.TestCase):
    def test_parses_full_ledger(self):
        ledger = parse_ledger(VALID)
        self.assertEqual(ledger["project"], "Demo")
        self.assertEqual(ledger["constraints"][0]["set_by"], "Owner")
        self.assertIs(ledger["decisions"][0]["reversible"], True)
        self.assertEqual(ledger["state"]["repo_head"]["value"], "abc1234")
        self.assertEqual(ledger["approvals"], [])

    def test_template_parses_and_validates(self):
        ledger = load_ledger(ROOT / "ledger" / "template.yaml")
        errors, _ = validate_ledger(ledger, today=date(2026, 1, 2))
        self.assertEqual(errors, [])

    def test_rejects_garbage(self):
        with self.assertRaises(LedgerError):
            parse_ledger("this is not a mapping at all")
        with self.assertRaises(LedgerError):
            parse_ledger("")

    def test_rejects_duplicate_keys(self):
        with self.assertRaises(LedgerError):
            parse_ledger("project: a\nproject: b\n")


class TestValidation(unittest.TestCase):
    def test_valid_ledger_passes(self):
        errors, warnings = validate_ledger(parse_ledger(VALID), today=TODAY)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_missing_provenance_is_an_error(self):
        text = VALID.replace('    source: "Owner said so in chat"\n', "")
        errors, _ = validate_ledger(parse_ledger(text), today=TODAY)
        self.assertTrue(any("source" in e for e in errors), errors)

    def test_state_without_evidence_is_an_error(self):
        text = VALID.replace('    how: "git log -1"\n', "")
        errors, _ = validate_ledger(parse_ledger(text), today=TODAY)
        self.assertTrue(any("how" in e for e in errors), errors)

    def test_bad_status_and_owner_are_errors(self):
        text = VALID.replace("status: active", "status: someday")
        text = text.replace("owner: user", "owner: nobody")
        errors, _ = validate_ledger(parse_ledger(text), today=TODAY)
        self.assertTrue(any("status" in e for e in errors), errors)
        self.assertTrue(any("owner" in e for e in errors), errors)

    def test_unknown_top_level_field_is_an_error(self):
        errors, _ = validate_ledger(parse_ledger(VALID + "\nextra: nope\n"), today=TODAY)
        self.assertTrue(any("extra" in e for e in errors), errors)

    def test_stale_state_warns_not_errors(self):
        text = VALID.replace("verified_at: 2026-12-28", "verified_at: 2026-10-01")
        errors, warnings = validate_ledger(parse_ledger(text), today=TODAY)
        self.assertEqual(errors, [])
        self.assertTrue(any("stale" in w for w in warnings), warnings)

    def test_expired_approval_warns(self):
        text = VALID.replace(
            "approvals: []",
            "approvals:\n"
            '  - what: "Push"\n'
            '    scope: "one feature"\n'
            "    date: 2026-12-01\n"
            "    expires: 2026-12-20",
        )
        errors, warnings = validate_ledger(parse_ledger(text), today=TODAY)
        self.assertEqual(errors, [])
        self.assertTrue(any("expired" in w for w in warnings), warnings)


class TestRenderingAndCli(unittest.TestCase):
    def test_render_contains_all_sections(self):
        rendered = render_ledger(parse_ledger(VALID))
        for heading in ("Constraints", "Decisions", "Current state",
                        "Open items", "Approvals", "Log"):
            self.assertIn(heading, rendered)
        self.assertIn("abc1234", rendered)

    def test_cli_validate_and_render(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ledger.yaml"
            path.write_text(VALID, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(ROOT / "ledger" / "validate_ledger.py"), str(path)],
                capture_output=True, text=True, timeout=60,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            result = subprocess.run(
                [sys.executable, str(ROOT / "ledger" / "render_ledger.py"), str(path)],
                capture_output=True, text=True, timeout=60,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertTrue((Path(tmp) / "LEDGER.md").is_file())

    def test_cli_rejects_invalid_ledger(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ledger.yaml"
            path.write_text("project: x\n", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(ROOT / "ledger" / "validate_ledger.py"), str(path)],
                capture_output=True, text=True, timeout=60,
            )
            self.assertEqual(result.returncode, 1)


if __name__ == "__main__":
    unittest.main()
