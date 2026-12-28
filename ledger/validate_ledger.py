#!/usr/bin/env python3
"""Validate a project ledger: schema, provenance, staleness, expiry.

Usage:
    python3 ledger/validate_ledger.py ~/workspace/projects/<slug>/ledger.yaml
    python3 ledger/validate_ledger.py ledger.yaml --stale-days 14

Exit code 0 when there are no errors (warnings are printed but pass).
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ledger_lib import LedgerError, load_ledger, validate_ledger  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", nargs="+", help="path(s) to ledger.yaml")
    parser.add_argument("--stale-days", type=int, default=30,
                        help="warn when state was verified more than N days ago")
    args = parser.parse_args()

    failed = False
    for name in args.ledger:
        path = Path(name).expanduser()
        try:
            ledger = load_ledger(path)
        except (OSError, LedgerError) as exc:
            print(f"{path}: cannot read ledger: {exc}")
            failed = True
            continue
        errors, warnings = validate_ledger(ledger, stale_days=args.stale_days)
        for warning in warnings:
            print(f"{path}: warning: {warning}")
        for error in errors:
            print(f"{path}: error: {error}")
        if errors:
            failed = True
        else:
            print(f"{path}: valid"
                  + (f" ({len(warnings)} warning(s))" if warnings else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
