#!/usr/bin/env python3
"""Write a one-line late excuse to entry.txt."""

import os
from pathlib import Path

ENTRY = "Sorry I'm late — my AI assistant scheduled \"leave now\" as a recurring event, and the first occurrence is tomorrow."
MAX_LENGTH = 160


def validate(entry: str) -> None:
    """Reject entries that break the one-line, 160-character rules."""
    if not entry.strip():
        raise ValueError("Entry must not be empty.")
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a single line.")
    if len(entry) > MAX_LENGTH:
        raise ValueError(f"Entry is {len(entry)} characters; limit is {MAX_LENGTH}.")


def main() -> None:
    validate(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
