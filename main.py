#!/usr/bin/env python3
"""Emit the selected one-line entry for the Wi-Fi password punchline bounty."""

import os
import sys
from pathlib import Path


ENTRY_TEXT = "I changed the Wi-Fi password after we split. The smart TV asked for visiting rights."


def validate_entry(text):
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if text != text.strip():
        raise ValueError("entry must not carry leading or trailing whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry length must be between 1 and 140 characters")


def main():
    validate_entry(ENTRY_TEXT)
    destination = Path(os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(ENTRY_TEXT.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
