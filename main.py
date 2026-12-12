"""One-line Yelp review, spoken by the packet of instant noodles itself.

The line is built from the night's specifics rather than a generic gag:
the third packet this week, the 2:07 boil, the unwashed mug, and an
essay due at nine. The star rating is folded into the complaint, and
the turn lands on the seasoning packet having more of a plan than the
person boiling it, closing with three short orders instead of a whine.
"""

import os

LINE = (
    "2/5: third packet this week, boiled at 2:07 in the unwashed mug, "
    "essay due at nine — my seasoning packet came with instructions "
    "and still more of a plan than you. Eat. Write. Sleep."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
