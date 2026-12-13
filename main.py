"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes one fixed review line to /output/entry.txt. The line is a
two-star Yelp-style review from a tired wallet: fond of its owner,
itemising the generosity it funds for everyone else, and closing
with the wallet identifying itself as the evidence.
"""

import os

LINE = (
    "★★☆☆☆ Generous to everyone but me: 25% tips, birthday rounds, "
    "a $49 plant named Greg, and a $12.99 weather app—then he asks "
    "why I can't cover rent. Sir, I am the evidence."
)


def main() -> None:
    # Competition gate: 1-199 characters of UTF-8 text.
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
