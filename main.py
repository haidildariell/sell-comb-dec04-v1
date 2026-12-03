#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — entry generator.

The pitch: sell sunscreen to a bald vampire Count by reframing the
comb's job. A comb grooms hair he does not have; SPF 50 grooms the
scalp he does have, at dawn, for $9 a bottle. The joke lands on the
second beat — garlic-free, reef-safe — and closes on a concrete image:
a bald Count strolling the noon market without smoking like a chimney.
The program below only validates and writes that one line.
"""

import os

ENTRY_TEXT = "Count, this SPF 50 is $9 a bottle — garlic-free, reef-safe, one dab at dawn and you'll stroll the noon market without smoking like a chimney."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate_entry(text):
    """Check the entry fits the one-line gate: 1-199 chars, not blank."""
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    return text


def write_entry(path, text):
    """Write the entry as UTF-8, creating the directory if needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    text = validate_entry(ENTRY_TEXT)
    write_entry(OUTPUT_PATH, text)
    print("Wrote {} characters to {}".format(len(text), OUTPUT_PATH))


if __name__ == "__main__":
    main()
