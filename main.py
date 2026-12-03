#!/usr/bin/env python3
"""Doomsday prediction entry for make.fun.

Writes one line: the funniest doomsday prediction — Pi Day 2027.
Output directory honours MAKEFUN_OUTPUT_DIR, falling back to /output.
Pure standard library; no input files needed.
"""

import os

ENTRY = (
    "March 14, 2027: the world ends when every Pi Day pie is eaten at once "
    "and the universe, out of pi, quietly divides by zero."
)
# Entry is 123 characters: inside the competition's 1-200 character gate.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
