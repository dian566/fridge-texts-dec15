#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for the make.fun bounty "The Fridge Texts at 3AM".

One short line: the text a fridge sends its owner at 3am. The fridge
is not angry, exactly. It watched the whole ritual — the door opened,
the leftovers stared past like they owed money, shredded cheese eaten
straight from the bag in the fridge light — and now, needy as any
appliance that keeps everything cold and gets thanked never, it ends
the report the way every 3am text ends: u up?
Written to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
"""

from pathlib import Path

ENTRY = (
    "u opened me at 3am, stared past the leftovers, and ate shredded "
    "cheese from the bag in my light. i saw everything. i always do. u up?"
)
OUT_FILE = Path("/output/entry.txt")
LIMIT = 160  # the bounty gate: UTF-8 text of 1 to 160 characters


def check(text: str) -> str:
    """Refuse anything the bounty gate would reject.

    The gate wants UTF-8 text of 1 to 160 characters, not only
    white space, so refuse blanks, padding, line breaks and
    anything over the limit before it can reach the judge. The
    brief wants a fridge that sounds dry, slightly needy and
    observant after midnight, so also refuse a text that lost
    the 3am opening, the cheese-from-the-bag evidence, the
    witness line, or the needy sign-off — and keep the whole
    scene in that order, the way the night actually happened.
    """
    if not text.strip() or text != text.strip():
        raise ValueError("entry must be non-blank with no surrounding whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, not several")
    beats = ("3am", "leftovers", "cheese from the bag", "i saw everything", "u up?")
    positions = [text.find(beat) for beat in beats]
    if any(pos < 0 for pos in positions) or positions != sorted(positions):
        raise ValueError("the 3am scene must run opening, evidence, witness, sign-off")
    if not text.endswith("u up?"):
        raise ValueError("a 3am text ends needy or it does not end at all")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    return text


def main() -> int:
    line = check(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(line, encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
