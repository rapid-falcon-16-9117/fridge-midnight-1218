"""Emit the one-line entry for the fridge-at-midnight contest."""

import os
from pathlib import Path

LINE = (
    "At midnight I opened the fridge barefoot, slid the kale aside "
    "like a curtain, and found the cheesecake I'd hidden from myself "
    "on Thursday, labeled 'tax documents.'"
)


def output_path() -> Path:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder) / "entry.txt"


def check_line(text: str) -> None:
    if not text.strip():
        raise ValueError("entry line is empty")
    if len(text) > 280:
        raise ValueError(f"entry line is {len(text)} chars, over the 280 cap")
    if "\n" in text:
        raise ValueError("entry must be a single sentence on one line")


def main() -> None:
    check_line(LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
