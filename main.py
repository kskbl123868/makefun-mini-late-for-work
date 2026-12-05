#!/usr/bin/env python3
"""Write this entry's one-line excuse to /output/entry.txt.

The line lives in entry.txt next to this script; this program reads it
and writes it out byte for byte. If entry.txt is missing, it falls back
to the embedded copy of the same line.
"""

import os
import sys

ENTRY = "Sorry I'm late \u2014 my cat staged a sit-in on my laptop and wouldn't move until I renegotiated her breakfast."


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as fh:
            line = fh.read()
    except OSError:
        line = ENTRY
    # Gate check, mirroring the bounty scorer: 1-120 chars, not only
    # whitespace, single line. Fail loudly instead of writing an entry
    # the judge would refuse.
    if not (1 <= len(line) <= 120) or not line.strip() or "\n" in line:
        print("error: entry fails the 1-120 char single-line gate", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
