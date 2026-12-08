#!/usr/bin/env python3
"""The Office One-Liner Open — entry #447.

Writes one line about office life to /output/entry.txt.
"""

import os

ENTRY = (
    "My calendar finally had a free hour, so my manager booked it "
    "to discuss why I am behind on everything."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
