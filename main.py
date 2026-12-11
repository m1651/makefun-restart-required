#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes the entry line — one brutally honest 'Restart Required to Install
Updates' popup — to /output/entry.txt. Deterministic, standard library only.
"""

ENTRY = (
    "Restart required to install updates. In 60 seconds your 40 unsaved tabs, "
    "the report due in 10 minutes, and your will to live will all be gone. "
    "[Restart Now]"
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
