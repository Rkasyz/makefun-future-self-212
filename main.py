#!/usr/bin/env python3
"""Texts From Your Future Self — one funny text message from your future self.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (UTF-8, no trailing
newline). Gate: 1-200 characters, not only whitespace.
"""

import os
import sys

ENTRY = (
    "Future you here: stop buying courses and start finishing one. "
    "Also, the plant is dead. It has been dead. Let it go."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
        print("entry fails the 1-200 char gate", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
