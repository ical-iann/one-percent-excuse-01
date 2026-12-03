#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes exactly one line: the excuse a laptop gives as it dies at
one percent battery. Deterministic, no network, no randomness.
"""
import os

LINE = "That 1% was a bluff. I died anyway — but your panic was worth it."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
