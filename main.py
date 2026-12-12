#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

make.fun entry: writes one line (at most 199 characters) to
/output/entry.txt — a Yelp-style review spoken by a single pack of instant
noodles about the person boiling it at 2 a.m. instead of sleeping.
"""

import os

ENTRY = (
    "2 stars: third packet this week, boiled in the unwashed mug at "
    "2 a.m. for an assignment due at nine — I am not dinner, I am a "
    "cry for help with seasoning."
)

MIN_CHARS = 1
MAX_CHARS = 199


def validate(text: str) -> None:
    """Enforce the gate: UTF-8, 1-199 chars, one single line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
