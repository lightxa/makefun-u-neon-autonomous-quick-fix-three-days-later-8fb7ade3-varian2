"""Write the one-line status entry for Quick Fix, Three Days Later."""

from pathlib import Path

ENTRY = (
    "Update: I went in to change the logo color in the footer, "
    "a five-minute job. The footer was holding up billing, so "
    "three days and one billing rebuild later, the rewrite ships "
    "and the logo is a different wrong color, #FE0000 instead of "
    "#FF0000. So close."
)
MAX_CHARS = 280


def validate(text: str) -> str:
    """Return text unchanged if it satisfies the one-line gate."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(ENTRY)
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
