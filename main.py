#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single original one-line defense of a weird food combination
to /output/entry.txt. The line must be 1-199 characters (UTF-8, not only
whitespace) to pass the competition gate. The program is fully
deterministic: it always writes the same line.
"""

import os
import sys

# The entry: one sentence, 1-199 characters, defending a weird combo.
# The combo is vanilla ice cream melting into hot instant noodles:
# temperature contrast (cold cream vs. hot salty broth) turns the
# broth into dessert. Original wording, written for this entry.
ENTRY = (
    "A spoonful of vanilla ice cream melting into hot instant noodles "
    "turns salty steam into dessert, and the broth never saw it coming."
)

# The gate counts every character in the file, so the program writes
# exactly this line and nothing else: no trailing newline, no extra
# whitespace. Keep it that way if the wording is ever revised.
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Raise ValueError unless the line passes the competition gate."""
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry is {len(line)} chars, must be 1-199")
    if not line.strip():
        raise ValueError("entry is only whitespace")


def main() -> int:
    # Validate the gate before writing: 1-199 characters, not blank.
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
