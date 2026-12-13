"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes one fixed review line to /output/entry.txt. The line is a
two-star Yelp-style review from a tired wallet, structured like the
review itself: Parking, Food, and Service, itemising the tacos, the
monthly gym app, and the novelty lamp it funds, and closing fond
about its owner and honest about its seams.
"""

import os

LINE = (
    "★★☆☆☆ Parking: back pocket—sat on daily. Food: old receipts. "
    "Service: emptied for $38 tacos, a $17.99/mo gym app, one $66 "
    "novelty lamp. He means well. My seams don't."
)


def main() -> None:
    # Competition gate: 1-199 characters of UTF-8 text, not only
    # white space. The fixed line is 166 characters.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
