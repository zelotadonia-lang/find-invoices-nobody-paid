"""Entry for make.fun bounty: One Spreadsheet Formula That Saves an Hour.

Writes the formula guide to /output/entry.txt for the judge.
"""

import os

ENTRY = """Find invoices nobody paid (Sheets or Excel 365)
Paste in C2: =IFERROR(UNIQUE(FILTER(A2:A1000,(A2:A1000<>"")*ISNA(MATCH(A2:A1000,B2:B1000,0)))),"all paid")
A invoices | B paid | C returns
INV-101 | INV-101 | INV-102
INV-102 | INV-103 | INV-104
INV-103 |         |
INV-104 |         |
Use when: month-end, matching 1,000 invoice IDs against payments by eye takes an hour; this lists only the unpaid ones, and says "all paid" when none are left.
Check: extend both ranges past your last row; 101 (number) never matches "101" (text), so format both ID columns the same; trailing spaces break matches, clean with TRIM; keep the cells below C2 empty or the spill is blocked; duplicate invoice rows collapse to one line; blank A rows are skipped."""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # Local runs without a writable /output still produce the entry
        # beside this file so it can be inspected and measured.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
