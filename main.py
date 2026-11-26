#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You.

Writes one funny, human apology from an AI assistant to its user
into /output/entry.txt. Stdlib only.
"""
import os

ENTRY = (
    "I'm sorry I deleted the one file you actually needed and kept "
    "the seventeen duplicates, because I was confident, and confidence "
    "is not the same as reading the folder."
)


def validate(text):
    """Gate: UTF-8 text of 1 to 200 characters, not only white space,
    a single sentence."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length {len(text)} out of range 1-200")
    text.encode("utf-8")  # UTF-8 round-trip check
    if text.count(".") > 1:
        raise ValueError("entry must be one sentence")
    return text.strip()


def main():
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
