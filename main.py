#!/usr/bin/env python3
"""The Cat's One-Line Resignation — Luis make.fun entry.

Writes the one-line formal resignation to /output/entry.txt
(an optional output path may be passed for local testing).
"""
import os
import sys

ENTRY = (
    "I hereby resign, effective immediately: my promised lap went to "
    "your laptop, which now owes me warmth, overtime, and one (1) tuna severance."
)


def main() -> int:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
