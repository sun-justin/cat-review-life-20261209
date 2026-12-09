# SPDX-License-Identifier: MIT
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line (at most 199 characters): the review a cat would write
about its human's life choices, in the cat's own voice. Standard library only.

The verdict: the human works late to buy an $80 toy the cat ignores, then
eats his own dinner standing over the sink like an animal -- and the cat,
who eats from a bowl on the floor with more dignity, files a one-star review.
"""

import os

LINE = (
    "He works late to afford the $80 toy I never touch, "
    "then eats noodles standing over the sink. "
    "One star. Would not feed again."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"entry is {len(LINE)} characters, must be 1-199")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
