#!/usr/bin/env python3
"""Emit a single validated line for the quick-fix story entry."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_LENGTH = 280

OPENING = (
    "Update: I went in to change the logo color in the footer, "
    "a five-minute job. "
)
MIDDLE = (
    "The footer was holding up billing, so three days and one "
    "billing rebuild later, "
)
ENDING = (
    "the rewrite ships and the logo is a different wrong color, "
    "#FE0000 instead of #FF0000. So close."
)


def compose_entry() -> str:
    """Assemble the entry from its three narrative beats."""
    return "".join((OPENING, MIDDLE, ENDING))


def validate_entry(entry: str) -> None:
    """Reject empty, multiline, or overlong entries."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_LENGTH:
        raise ValueError(f"entry exceeds {MAX_LENGTH} characters: {len(entry)}")


def write_entry(entry: str, destination: Path = OUTPUT_PATH) -> None:
    """Create parent directories and persist the entry plus newline."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry + "\n", encoding="utf-8")


def main() -> None:
    entry = compose_entry()
    validate_entry(entry)
    write_entry(entry)


if __name__ == "__main__":
    main()
