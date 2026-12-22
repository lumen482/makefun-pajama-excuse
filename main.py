#!/usr/bin/env python3
"""Writes one line: the funniest excuse for wearing pajamas all day."""
import os
import sys

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

# The excuse, in two parts, so the punchline lands last.
SETUP = "I got dressed at 7 a.m. - jeans, shoes, the works - but my boss turned out to be a Zoom filter,"
LINE = SETUP + " so by noon I was back in pajamas, negotiating a raise."


def main() -> int:
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
