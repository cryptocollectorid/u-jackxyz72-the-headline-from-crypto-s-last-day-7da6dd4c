#!/usr/bin/env python3
"""Write one newspaper headline from crypto's last day to /output/entry.txt."""

import os

HEADLINE = "Crypto Crashes Again; Traders Blame a Tweet, the Fed, and Mercury in Retrograde"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE + "\n")

if __name__ == "__main__":
    main()
