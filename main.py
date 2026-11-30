"""Your Fridge's Worst Advice — entry 1.

Writes one line of terrible advice from a smart doorbell to its owner
to /output/entry.txt, as the sealed gate scorer requires, and prints it.
"""

import os

LINE = "The man at the door looks trustworthy enough, so I've unlocked it for you — you're welcome."
MAX_CHARS = 280


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
