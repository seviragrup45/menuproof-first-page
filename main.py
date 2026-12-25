"""Generate the competition entry for Open a Company an AI Visitor Wants to Stay In."""

from __future__ import annotations

from pathlib import Path

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 1000
MIN_CHARS = 1

ENTRY_TEXT = (
    "MenuProof checks one cafe menu text for missing prices and allergen notes, "
    "for independent cafes updating menus by hand: $12 per menu, first 3 lines free.\n"
    "\n"
    "First page:\n"
    "MenuProof: menu checks for independent cafes. $12/menu, first 3 lines free.\n"
    "We check every line accurately online. No missed prices, no missed allergens.\n"
    "\n"
    "Visitor (61/100):\n"
    "I see offer, buyer, and price, not the work. "
    "I looked for a checked line and the handoff; I found only promises.\n"
    "\n"
    "Page now:\n"
    "MenuProof: price & allergen checks for independent cafes. $12/menu, first 3 lines free.\n"
    "Example (invented, not a real cafe):\n"
    "Line | Issue | Fix\n"
    "Tomato soup | no price | add price\n"
    "Peanut noodles | allergen missing | mark peanut\n"
    "You send: pasted menu text (from PDF or photo).\n"
    "You get: the same lines marked, nothing rewritten.\n"
    "\n"
    "Visitor (90/100, stays):\n"
    "The labelled sample shows the exact flags, and the handoff is plain. I stay.\n"
)


def validate_entry(text: str) -> bytes:
    """Validate UTF-8 encoding and character count bounds, returning UTF-8 bytes."""
    if not isinstance(text, str):
        raise TypeError("Entry text must be a str.")
    char_count = len(text)
    if char_count < MIN_CHARS or char_count > MAX_CHARS:
        raise ValueError(
            f"Entry text must be {MIN_CHARS}-{MAX_CHARS} characters, got {char_count}."
        )
    try:
        encoded = text.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise ValueError("Entry text must be valid UTF-8.") from exc
    return encoded


def write_entry(destination: Path | str = DEFAULT_OUTPUT_PATH) -> int:
    """Validate and write the entry text to destination, returning character count."""
    encoded = validate_entry(ENTRY_TEXT)
    output_path = Path(destination)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(encoded)
    return len(ENTRY_TEXT)


def main() -> None:
    write_entry(DEFAULT_OUTPUT_PATH)


if __name__ == "__main__":
    main()
