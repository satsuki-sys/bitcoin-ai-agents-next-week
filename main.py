#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single-sentence prediction to /output/entry.txt.
Stdlib only, no network, no secrets.
"""
import os

ENTRY = (
    "Next week Bitcoin breaks $100,000 and AI agents start trading it "
    "among themselves so quickly that humans are demoted to spectators "
    "watching their own money move without them."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
