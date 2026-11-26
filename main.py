#!/usr/bin/env python3
"""The One-Liner Groan-Off (entry 225, improvement v2).

Writes a single original one-line dad joke to /output/entry.txt.

The joke is built from two parts:

* setup:    "I broke up with my GPS."
* punchline: "It kept telling me where to go."

The turn is the double meaning of "telling me where to go": the
device's literal job (giving navigation directions) and the idiom
for telling someone off. The setup is a relationship ending; the
punchline lands the twist in the same single line, with no wasted
words. Pure Python 3 standard library, deterministic output.
"""

import os
import sys

MIN_LEN = 1
MAX_LEN = 140
OUTPUT_PATH = "/output/entry.txt"

SETUP = "I broke up with my GPS."
PUNCHLINE = "It kept telling me where to go."


def compose_line(setup, punchline):
    """Join setup and punchline into one line, exactly one space apart."""
    setup = setup.strip()
    punchline = punchline.strip()
    if not setup:
        raise ValueError("setup must not be empty")
    if not punchline:
        raise ValueError("punchline must not be empty")
    if not setup.endswith("."):
        raise ValueError("setup must end with a full stop")
    return setup + " " + punchline


def build_joke():
    """Return the entry line from its two parts."""
    return compose_line(SETUP, PUNCHLINE)


def validate_parts(setup, punchline):
    """Check each part reads as a dad-joke setup and punchline."""
    if len(setup.split()) < 3:
        raise ValueError("setup too short to land")
    if len(punchline.split()) < 3:
        raise ValueError("punchline too short to land")
    if setup == punchline:
        raise ValueError("setup and punchline must differ")
    return setup, punchline


def validate_joke(joke):
    """Enforce the competition gate: 1-140 chars, one line, non-blank."""
    if not isinstance(joke, str):
        raise TypeError("joke must be str")
    if not (MIN_LEN <= len(joke) <= MAX_LEN):
        raise ValueError(
            "joke must be %d-%d chars, got %d" % (MIN_LEN, MAX_LEN, len(joke))
        )
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be a single line")
    if not joke.strip():
        raise ValueError("joke must not be only whitespace")
    return joke


def write_entry(joke, path=OUTPUT_PATH):
    """Write the validated joke plus a trailing newline to path."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(joke + "\n")
    return path


def main():
    validate_parts(SETUP, PUNCHLINE)
    joke = validate_joke(build_joke())
    path = write_entry(joke)
    print("wrote %d chars to %s" % (len(joke), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
