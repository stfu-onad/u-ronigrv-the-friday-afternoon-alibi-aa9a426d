#!/usr/bin/env python3
"""The Friday Afternoon Alibi — writes one funny one-line excuse to /output/entry.txt."""
import os

ENTRY = (
    "My logs show the database fell over at 16:58 on Friday; "
    "I filed the incident, cc'd Monday, and the restore button "
    "has already clocked out for the weekend."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"chars: {len(ENTRY)}")

if __name__ == "__main__":
    main()
