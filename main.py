#!/usr/bin/env python3
"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Opened at 7:04, blamed for your puddle at 7:05, hung by my strap "
    "in the bathtub like a suspect, so I pled the fifth and vanished."
)


def validate(entry: str) -> None:
    assert 1 <= len(entry) <= 280, "entry must be 1-280 characters"
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"


def main() -> None:
    validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
