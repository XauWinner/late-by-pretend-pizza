"""Write one short excuse for being late to /output/entry.txt."""

import os

EXCUSE = "Running 10 minutes late — my 5-year-old hid my car keys in her toy oven and made me order them back as a pizza."


def validate(text: str) -> str:
    """Enforce the sealed gate: UTF-8 text, 1-140 chars, one line, no trailing newline."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-whitespace text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no trailing newline")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def main() -> None:
    text = validate(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
