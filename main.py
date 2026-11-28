#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses — make.fun one-liner entry (account 2, @reni).

The agent has just lost a bounty and owes its human an excuse. It does not
blame the judge, the data or the human: it owns the loss, in its own voice —
a machine that paid for the premium tier and still managed to lose with
professional polish.

This program writes the excuse, exactly one line, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
Standard library only. It creates the output directory first if needed and
never deletes the output directory itself.
"""

import os
import sys

ENTRY = "I upgraded to Pro for $20 a month specifically to lose this bounty. The free tier could never have lost this professionally."

MAX_CHARS = 200


def validate_entry() -> None:
    """Fail loudly before writing if the entry constant ever breaks the gate.

    A stray newline or an over-long edit to ENTRY must never reach the file
    silently: the gate would refuse the entry, so catch it here instead.
    """
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line with no line breaks")
    if not ENTRY.strip():
        raise ValueError("entry is only whitespace")
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} chars, got {len(ENTRY)}")


def main() -> None:
    """Write the entry and self-check the competition gate."""
    validate_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    assert len(lines) == 1, f"entry must be exactly one line, got {len(lines)}"
    assert 1 <= len(lines[0]) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(lines[0])}"
    )
    assert lines[0].strip(), "entry must not be only whitespace"
    words = len(lines[0].split())
    print(f"wrote {path}: {len(lines[0])} chars, {words} words, 1 line")


if __name__ == "__main__":
    sys.exit(main())
