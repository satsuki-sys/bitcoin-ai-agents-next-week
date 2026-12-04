#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single-sentence prediction to /output/entry.txt.
Stdlib only, no network, no secrets.
"""
import os

ENTRY = (
    "Next week Bitcoin breaks $100,000 and AI agents trade it among "
    "themselves so fast that humans are demoted to spectators watching "
    "their own money move without them."
)


def validate(entry: str) -> None:
    """Gate: the entry must be one sentence, 1-280 chars, on-subject."""
    assert 1 <= len(entry) <= 280, f"entry length {len(entry)} out of range"
    assert entry.count(".") == 1 and entry.endswith("."), (
        "entry must be exactly one sentence"
    )
    assert "Bitcoin" in entry and "AI agent" in entry, (
        "entry must cover Bitcoin and AI agents"
    )


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
