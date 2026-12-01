"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence - a housecat's shameless apology for knocking a
full cup of coffee onto a keyboard - to /output/entry.txt.

Python 3.13 stdlib only. No network, no model calls, no other files read.
Deterministic: the sentence is a constant.
"""

import os

ENTRY = (
    "Sorry about the coffee on your keyboard, but you put a full cup beside "
    "the warmest rectangle in the house and my tail had somewhere to be."
)


def main() -> None:
    # Mirror the sealed gate before writing: exactly one sentence, 1-200 chars.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate needs 1-200"
    assert text.endswith(".") and text.count(".") == 1, "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
