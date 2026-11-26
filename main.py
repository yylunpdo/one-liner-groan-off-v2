#!/usr/bin/env python3
"""The One-Liner Groan-Off (entry 225, improvement v2).

Writes a single original one-line dad joke to /output/entry.txt.

The joke: a breakup with a GPS. The setup is a relationship ending;
the turn is the double meaning of "telling me where to go" -- the
device's literal job (navigation directions) and the idiom for
telling someone off. One line, no wasted words, punchline at the end.
"""

import os

MIN_LEN = 1
MAX_LEN = 140
OUTPUT_PATH = "/output/entry.txt"

JOKE = "I broke up with my GPS. It kept telling me where to go."


def build_joke():
    """Return the entry line, stripped of any surrounding whitespace."""
    return JOKE.strip()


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
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(joke + "\n")
    return path


def main():
    joke = validate_joke(build_joke())
    write_entry(joke)


if __name__ == "__main__":
    main()
