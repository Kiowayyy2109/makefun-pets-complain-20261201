#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes a single line -- a pet cat complaining about the human it
lives with -- to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt).

Python 3 standard library only. No network. Deterministic: the same
line is written on every run.
"""

import os
import sys

# The selected line: the cat returns from the human's day out to find
# the evidence of betrayal on their clothes -- and demands a hearing.
# Animal voice first, joke on the first read.
ENTRY = (
    "You left the house for eight hours and came back smelling like "
    "another cat. We need to talk."
)

MAX_CHARS = 140


def main() -> int:
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character limit"
            % (len(ENTRY), MAX_CHARS)
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")

    out_target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    out_path = (
        out_target
        if out_target.endswith(".txt")
        else os.path.join(out_target, "entry.txt")
    )
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")

    # Verify the gate on what was actually written: 1-140 characters of
    # UTF-8 text, not only whitespace, byte-identical to the line above.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY + "\n":
        raise ValueError("written entry does not match the selected line")
    if not 1 <= len(written.rstrip("\n")) <= MAX_CHARS:
        raise ValueError("written entry fails the 1-140 character gate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
