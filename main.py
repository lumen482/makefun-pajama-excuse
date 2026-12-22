#!/usr/bin/env python3
"""Writes one line to /output/entry.txt: the funniest excuse for wearing pajamas all day."""
import os
import sys


def excuse() -> str:
    """The line, in two parts so the punchline lands last."""
    setup = "I got dressed at 7 a.m. - jeans, shoes, the works - but my boss turned out to be a Zoom filter,"
    punchline = " so by noon I was back in pajamas, negotiating a raise."
    return setup + punchline


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(excuse() + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
