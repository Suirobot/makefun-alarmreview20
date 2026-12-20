"""Funniest one-line alarm clock review.

The joke: the snooze button is a parole hearing, and nine
minutes of freedom costs exactly one slap.
"""

from pathlib import Path

ENTRY = (
    "Five stars: at 6:30 my alarm clock shrieks like it caught me "
    "stealing, then sells me nine minutes of parole for one slap."
)
MAX_CHARS = 140


def validate(text: str) -> str:
    """Check the entry obeys the one-line contract."""
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit {MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    return text


def emit(text: str) -> None:
    """Write the entry to the output file and stdout."""
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


def main() -> None:
    emit(validate(ENTRY))


if __name__ == "__main__":
    main()
