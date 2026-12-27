#!/usr/bin/env python3
"""One polite rule for the shared office microwave.

The sign stays sweet enough to tape above the door and specific
enough that everyone knows exactly which lunch it means.
"""

import os

PLEA = "Kindly remember: reheating fish is a team decision,"
VOTE = "and the team has voted no — thank you for choosing literally anything else."
MAX_CHARS = 160


def rule() -> str:
    line = f"{PLEA} {VOTE}"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars over {MAX_CHARS}"
    assert "\n" not in line
    return line


def tape_up(line: str) -> None:
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(line + "\n")


if __name__ == "__main__":
    finished = rule()
    tape_up(finished)
    print(finished)
