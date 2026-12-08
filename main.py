#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun entry.

Writes the entry (an invented memecoin name plus one straight-faced
pitch sentence) to /output/entry.txt. Deterministic, stdlib only: the
same text comes out on every run, with no input, no network and no
randomness.
"""

from pathlib import Path

# The entry: a memecoin that does not exist, pitched in one sentence.
# Snaccident is the coin you only meant to buy a little of — the pun
# (snack + accident) is the joke, and the pitch is the straight-faced
# confession that it quietly became your whole portfolio.
ENTRY = (
    "Snaccident ($SNAC): the coin you only meant to buy a little of, "
    "and now it is your entire portfolio."
)

OUTPUT_PATH = Path("/output/entry.txt")

# The gate allows 1 to 160 characters of UTF-8 text, not only whitespace.
MAX_CHARS = 160


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if text.isspace():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
