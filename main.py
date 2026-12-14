"""Emit one small, lime-bright memory of home."""

import os

LINE = "Mom's chicken soup: simmer bones low until broth turns clear gold, then a squeeze of lime before serving — skip it and it's just soup; add it and you're twelve again, being called to the table."
MAX_CHARS = 200


def check_entry(text: str) -> None:
    """Guard the one-line promise before anything reaches disk."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must hold 1..{MAX_CHARS} characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on a single line")
    if text != text.strip():
        raise ValueError("entry must not carry edge whitespace")


def main() -> None:
    check_entry(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != LINE:
        raise RuntimeError("saved entry drifted from LINE")
    print(LINE)


if __name__ == "__main__":
    main()
