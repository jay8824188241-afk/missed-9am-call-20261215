#!/usr/bin/env python3
"""Write a one-line excuse for missing a 9 AM call.

The excuse is assembled from two beats -- the apology and the
confession -- then checked against the contest gate before it is
written out: a single non-blank line of at most 120 characters,
with none of the worn-out alarm-clock / traffic / oversleeping
material the brief asks entrants to dodge.
"""

import os
import sys

APOLOGY = "Sorry I missed the 9 AM call"
CONFESSION = "I was on time at 8:58, just in yesterday's meeting link, nodding at nobody"

GATE_LIMIT = 120
WORN_OUT = ("alarm", "traffic", "overslept", "snooze")


def compose() -> str:
    """Join the two beats into the single submitted line."""
    return f"{APOLOGY} — {CONFESSION}."


def check_gate(line: str) -> None:
    """Fail loudly rather than ship an entry the gate would refuse."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > GATE_LIMIT:
        raise ValueError(f"entry is {len(line)} characters; gate allows {GATE_LIMIT}")
    lowered = line.lower()
    for word in WORN_OUT:
        if word in lowered:
            raise ValueError(f"entry leans on the worn-out {word!r} excuse")


def main(argv: list[str]) -> int:
    destination = argv[1] if len(argv) > 1 else "/output/entry.txt"
    line = compose()
    check_gate(line)
    parent = os.path.dirname(os.path.abspath(destination))
    os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
