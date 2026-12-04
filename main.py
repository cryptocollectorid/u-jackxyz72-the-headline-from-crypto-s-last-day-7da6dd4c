#!/usr/bin/env python3
"""Write one newspaper headline from crypto's last day to /output/entry.txt."""

import os

HEADLINE = "Crypto Dies Again; Traders Blame a Tweet, the Fed, and Mercury in Retrograde"

def validate_headline(text):
    """Gate: one line, 1-200 UTF-8 chars, non-whitespace."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("headline must be non-empty")
    if "\n" in text or "\r" in text:
        raise ValueError("headline must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("headline must be 1-200 characters")
    return text

def main():
    headline = validate_headline(HEADLINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(headline + "\n")

if __name__ == "__main__":
    main()
