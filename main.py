"""The Robot Vacuum's Funniest Excuse.

Writes a single line (at most 120 characters) to /output/entry.txt:
the excuse a robot vacuum gives for missing a spot.
Pure Python standard library, no network, no secrets.
"""

import os

ENTRY = (
    "That spot unionised with the dust bunnies under the couch, "
    "so I went on strike and returned to my dock."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
