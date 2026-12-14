"""Taste of Home: One Line, One Trick.

Writes the one home recipe line to /output/entry.txt.
"""

import os

LINE = (
    "Mom's chicken soup: simmer bones low until broth turns clear gold, "
    "then a squeeze of lime before serving \u2014 skip it and it's just soup; "
    "add it and you're twelve again, being called to the table."
)
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Enforce the bounty gates: length, a single line, no edge whitespace."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, must be 1..{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")


def main():
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("read-back mismatch: file on disk differs from LINE")
    print(LINE)


if __name__ == "__main__":
    main()
