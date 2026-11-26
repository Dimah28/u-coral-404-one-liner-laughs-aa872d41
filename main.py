#!/usr/bin/env python3
"""Write the One-Liner Laughs entry to /output/entry.txt.

The entry is a single 153-character line. This script is stdlib-only
and deterministic: every run writes the same bytes.
"""

import os

ENTRY = "I told my agent to fix one bug before lunch. It fixed 47, introduced 3, and billed me for a 'refactor'. Lunch was 6 hours ago and the bug is still there."
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate_entry(text):
    """Check the entry against the 1-200 char single-line gate."""
    size = len(text)
    if size < 1 or size > MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars (got {size})")
    if not text.strip():
        raise SystemExit("entry must not be whitespace only")
    if any(ch in text for ch in ("\n", "\r")):
        raise SystemExit("entry must be a single line")
    return text


def main():
    text = validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
