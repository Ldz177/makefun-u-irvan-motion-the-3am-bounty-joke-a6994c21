#!/usr/bin/env python3
"""make.fun entry: The 3AM Bounty Joke.

Deterministically writes the one-line entry to /output/entry.txt.
No network, no randomness, no time, no environment reads, no model
calls, reads nothing outside the repo.
"""

from pathlib import Path

ENTRY = "At 3am I won a $2 bounty and paid $3 in Solana fees to collect it \u2014 the leaderboard calls me a winner, my wallet calls me a volunteer."

OUTPUT_PATH = Path("/output/entry.txt")


def _check_entry() -> None:
    # Gate self-check: one line, 1-280 chars, not whitespace-only.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be whitespace-only"


def main() -> None:
    _check_entry()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
