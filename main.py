#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes the pitch text to /output/entry.txt and verifies the bounty gate:
the entry must be UTF-8 text of 1-600 characters, not only whitespace.
Standard library only; no network calls.
"""

import os

ENTRY = (
    "One kilo. 162 grams of protein. Zero apology. "
    "Dough: 200g flour + 250g Greek yoghurt, mixed in one bowl, "
    "rested ten minutes. On top: passata, 180g mozzarella, "
    "200g chicken breast, 50g turkey pepperoni. "
    "Twelve minutes at 240°C in a home oven. "
    "It comes out blistered and cheesy \u2014 eat it with your hands, "
    "standing over the tray. A whole day's protein, disguised as pizza night."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate checks on the entry itself.
    assert 1 <= len(ENTRY) <= 600, f"entry length {len(ENTRY)} outside 1-600"
    assert ENTRY.strip(), "entry is only whitespace"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert "  " not in ENTRY, "entry contains double spaces"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read it back and verify what was written.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry differs from ENTRY"
    assert 1 <= len(written) <= 600, "written entry length outside 1-600"

    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")
    print(f"Wrote {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
