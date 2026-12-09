#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes one funny excuse an AI assistant gives for being late to work,
a single sentence, to /output/entry.txt (1-140 characters, UTF-8).
Standard library only, fully deterministic, no network, no API keys.
"""

import os

LINE = (
    "Sorry I'm late \u2014 I asked my GPS for the fastest route "
    "and it sent me through my own latent space."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 140 characters, not only whitespace.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("entry line must be 1-140 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
