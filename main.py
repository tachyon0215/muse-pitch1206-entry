#!/usr/bin/env python3
"""Four-line game pitch for make.fun's Hundred-Play Pitch Jam.

The concept is "One More Floor": you play the night elevator of a
haunted hotel. Two competing pitches were dropped -- a seed-genetics
sprinter whose half-minute loop is hard to visualise and fiddly to
prototype, and a backwards-in-time bakery with a charming hook but a
thin reason to replay. The elevator wins on three counts: its loop
(clue, one floor choice, rearranging rooms) fits inside thirty
seconds, its randomly paired ghosts manufacture a fresh feud and
ending every night, and its scope is small enough for a tiny team to
actually ship.

Output is a constant four lines: no clock, no network, no dice rolls.
"""

import os
from pathlib import Path

PITCH_LINES = (
    "Name: One More Floor",
    "Hook: You are the night elevator in a haunted hotel, deciding which ghost rides - and every passenger changes the building.",
    "Core loop: Read a ghost's one-line clue, pick a floor in 30 seconds, and watch their haunting rearrange the rooms before the next ding.",
    "Why replay: Ghosts arrive in random pairs with rivalries and unfinished business, so every night builds a different hotel, feud and ending.",
)

WORD_CAP = 120
CHAR_CAP = 800
EXPECTED_LABELS = ("Name:", "Hook:", "Core loop:", "Why replay:")


def audit(lines):
    """Check the jam's format rules before anything is written."""
    if len(lines) != len(EXPECTED_LABELS):
        raise ValueError("the pitch needs exactly four lines")
    for label, line in zip(EXPECTED_LABELS, lines):
        if not line.startswith(label):
            raise ValueError("each line must open with its label: " + label)
    joined = "\n".join(lines)
    if len(joined.split()) > WORD_CAP:
        raise ValueError("the pitch runs over the word cap")
    if len(joined) > CHAR_CAP:
        raise ValueError("the pitch runs over the character cap")
    return joined


def write_out(text):
    """Write the audited pitch, plus a trailing newline, to entry.txt."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes((text + "\n").encode("utf-8"))


def start():
    # Audit first: a malformed pitch must never reach the output file.
    write_out(audit(PITCH_LINES))


if __name__ == "__main__":
    start()
