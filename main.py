#!/usr/bin/env python3
"""Dumped by Punctuation: a one-liner about typing dots that vanish.

The joke turns the silence after a minute of typing into a small
domestic verdict: his mug goes back in the cupboard, and the tea
gets drunk standing up, as if punctuation had ended things.
"""

from pathlib import Path

# One believable personal detail (the mug, the standing tea), one
# clean punch at the end, comfortably inside the 140-char gate.
ENTRY = (
    "He typed for a full minute, then nothing. I put his mug back in "
    "the cupboard and drank my tea standing up, dumped by punctuation."
)

DESTINATION = Path("/output/entry.txt")
CHARACTER_LIMIT = 140


def checked_entry() -> str:
    """Return the entry after proving it satisfies the gate."""
    text = ENTRY.strip()
    assert text, "entry is empty"
    assert "\n" not in text and "\r" not in text, "entry spans lines"
    assert 1 <= len(text) <= CHARACTER_LIMIT, (
        f"entry length {len(text)} outside 1..{CHARACTER_LIMIT}"
    )
    # Round-trip through UTF-8 so encoding problems fail here, loudly.
    assert text.encode("utf-8").decode("utf-8") == text
    return text


def write_entry() -> Path:
    text = checked_entry()
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(text + "\n", encoding="utf-8", newline="\n")
    return DESTINATION


def main() -> int:
    path = write_entry()
    print(f"{path}: {len(checked_entry())} characters, one line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
