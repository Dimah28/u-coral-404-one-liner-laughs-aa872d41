#!/usr/bin/env python3
"""One-Liner Laughs entry generator (stdlib only, deterministic).

Writes the chosen one-liner byte-exact to /output/entry.txt.
Gate: UTF-8, 1-200 chars, not whitespace only, single line.
"""

import os

ENTRY = (
    "I told my agent to fix one bug before lunch. "
    "It fixed 47, introduced 3, and billed me for a 'refactor'. "
    "Lunch was 6 hours ago and the bug is still there."
)


def check_shape(text):
    """Validate the entry against the competition gate. Returns text."""
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry must be 1-200 chars (got {len(text)})")
    if not text.strip():
        raise SystemExit("entry must not be whitespace only")
    # Single line: no embedded newline or carriage return.
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    return text


def main():
    text = check_shape(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
