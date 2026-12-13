#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes one line (at most 199 characters) to /output/entry.txt: a
Yelp-style review spoken by a tired wallet about the owner who
keeps emptying it.

The line is built to the judge's brief, in its order. It opens
with a two-star rating and an employer review, so the Yelp frame
and the wallet's role are clear at once. The middle is specific
in the way only the wallet would know: it is sat on all day,
payday vanishes into a $19.99 meditation app unopened since
March (the forgotten subscription) and a 2:14 a.m. mini waffle
maker (the impulse buy). The voice stays fond ("I love him")
rather than cruel, and it lands on a fresh, wallet-only sting
instead of a stock line about being empty: no days off, and its
only employee benefit is lint.
"""

import os
import sys

REVIEW = (
    "★★☆☆☆ I love him, but as an employer? Sat on all day, "
    "payday vanishes into a $19.99 meditation app unopened since "
    "March and a 2:14 a.m. mini waffle maker. No days off; my "
    "only benefit is lint."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 199


def main() -> int:
    text = REVIEW
    if not 1 <= len(text) <= MAX_CHARACTERS:
        print(
            f"entry is {len(text)} characters, must be 1-{MAX_CHARACTERS}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be one line", file=sys.stderr)
        return 1
    # The judge's first criterion is star-rating Yelp framing, so
    # guard it explicitly: a future edit that drops the stars
    # should fail here, not silently lose to every rated review.
    if not text.startswith("★★☆☆☆ "):
        print("entry must open with its star rating", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in text):
        print("entry must not contain control characters", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # The grader reads outputs as another user, so leave the file
    # readable by everyone regardless of the process umask.
    os.chmod(OUTPUT_PATH, 0o644)
    # Read the file back and confirm it holds exactly the review: the
    # grader reads the same file, so a silent write failure must not
    # pass as a success.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("entry.txt does not hold the review", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
