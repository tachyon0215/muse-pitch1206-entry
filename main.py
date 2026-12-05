#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "The Hundred-Play Pitch Jam": Chosen over a seed-genetics sprint (replayable, but its 30-second loop is harder to picture and to build small) and a reverse-time baker (original hook, thin replay engine): One More Floor gives one clue, one floor choice and rooms rearranging inside 30 seconds, random ghost pairs with rivalries and unfinished business make every night a different hotel, feud and ending, and the scope - one elevator, one clue, one choice - is buildable by a small team.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

TEXT_BODY = "Name: One More Floor\nHook: You are the night elevator in a haunted hotel, deciding which ghost rides - and every passenger changes the building.\nCore loop: Read a ghost's one-line clue, pick a floor in 30 seconds, and watch their haunting rearrange the rooms before the next ding.\nWhy replay: Ghosts arrive in random pairs with rivalries and unfinished business, so every night builds a different hotel, feud and ending."
TEXT = TEXT_BODY + "\n"
MAX_CHARS = 800
LINES = 4


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if len(body.split("\n")) != LINES:
        raise ValueError("entry line count out of range")

    if len(body.split()) > 120:
        raise ValueError("pitch must be at most 120 words")
    for prefix, line in zip(("Name:", "Hook:", "Core loop:", "Why replay:"), body.split("\n")):
        if not line.startswith(prefix):
            raise ValueError("pitch lines must be Name / Hook / Core loop / Why replay")


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
