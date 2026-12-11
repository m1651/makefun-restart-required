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

# The sealed gate: /output/entry.txt must be UTF-8 text of 1-199 characters,
# not only white space. Refuse to write an entry that would fail it.
MAX_CHARS = 199


def validate(text: str) -> str:
    if not text.strip():
        raise SystemExit("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    return text


def main() -> None:
    import os

    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
