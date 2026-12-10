#!/usr/bin/env python3
"""
Simple academic firewall-rule CSV validator.
This script checks the assignment's example rule table for common review issues.
It does NOT configure a firewall or test live network traffic.
"""
import argparse
import csv
import sys
from pathlib import Path

REQUIRED_COLUMNS = {"Boundary", "Allowed example", "Default restriction / control"}

def main():
    parser = argparse.ArgumentParser(description="Review a firewall rules CSV.")
    parser.add_argument("csv_file", nargs="?", default="config/firewall_rules.csv",
                        help="Path to firewall_rules.csv")
    args = parser.parse_args()
    path = Path(args.csv_file)

    if not path.is_file():
        print(f"ERROR: File not found: {path}")
        return 2

    with path.open("r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        columns = set(reader.fieldnames or [])
        missing = REQUIRED_COLUMNS - columns
        if missing:
            print("ERROR: Missing required columns: " + ", ".join(sorted(missing)))
            return 2
        rows = list(reader)

    if not rows:
        print("ERROR: No firewall rules found.")
        return 2

    issues = []
    for number, row in enumerate(rows, start=2):
        boundary = (row.get("Boundary") or "").strip()
        allowed = (row.get("Allowed example") or "").strip().lower()
        restriction = (row.get("Default restriction / control") or "").strip().lower()

        if not boundary:
            issues.append((number, "Boundary is empty"))
        if not allowed:
            issues.append((number, "Allowed example is empty"))
        if not restriction:
            issues.append((number, "Default restriction / control is empty"))
        if "any-any" in allowed or "0.0.0.0/0" in allowed or "allow all" in allowed:
            issues.append((number, "Potentially unrestricted traffic is allowed"))
        if restriction and not any(term in restriction for term in ("deny", "no ", "default", "restrict")):
            issues.append((number, "Review whether a clear restriction is documented"))

    print(f"Checked {len(rows)} firewall rule rows in: {path}")
    if issues:
        print(f"Review findings: {len(issues)}")
        for row_number, message in issues:
            print(f"  Row {row_number}: {message}")
        return 1

    print("No basic CSV review issues found.")
    print("Reminder: this is a documentation check, not a live firewall security test.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
