#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes the single winning excuse sentence to /output/entry.txt.
Deterministic: no input, no randomness, no network, no clock.
The sentence is a fixed literal, chosen after a 10-candidate duel
(see BRIEF.md section E and CANDIDATES.md). Verified: 77 characters,
77 bytes UTF-8, one sentence, inside the 1-140 gate.
"""

import os

ENTRY = (
    "I stopped to give a tourist directions and they followed "
    "me all the way here."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
