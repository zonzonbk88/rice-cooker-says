#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say — writes one line in the
voice of a rice cooker to /output/entry.txt."""

import os

ENTRY = "The red light means cooking. The orange light means warm. There is no light for how I feel."

def main():
    assert 1 <= len(ENTRY) <= 140, "gate: entry must be 1-140 characters"
    assert "\n" not in ENTRY, "gate: entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
