#!/usr/bin/env python3
"""Render ledger.yaml to LEDGER.md next to it (or print with --stdout).

Usage:
    python3 ledger/render_ledger.py ~/workspace/projects/<slug>/ledger.yaml
    python3 ledger/render_ledger.py path/to/ledger.yaml --stdout
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ledger_lib import LedgerError, load_ledger, render_ledger, validate_ledger  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", help="path to ledger.yaml")
    parser.add_argument("--stdout", action="store_true",
                        help="print the rendering instead of writing LEDGER.md")
    args = parser.parse_args()

    path = Path(args.ledger).expanduser()
    try:
        ledger = load_ledger(path)
    except (OSError, LedgerError) as exc:
        print(f"Cannot read ledger: {exc}", file=sys.stderr)
        return 1
    errors, _warnings = validate_ledger(ledger)
    if errors:
        print("Ledger is invalid; fix these before rendering:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    rendered = render_ledger(ledger)
    if args.stdout:
        print(rendered, end="")
    else:
        out = path.parent / "LEDGER.md"
        out.write_text(rendered, encoding="utf-8")
        print(f"Wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
