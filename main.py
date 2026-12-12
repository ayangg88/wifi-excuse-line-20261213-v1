"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes one funny line, in the router's own voice, to /output/entry.txt.
The line stacks concrete router detail (a cheap box, one blinking light,
walls and a fish tank eating the signal) and saves its twist for the end:
the orange light as a resignation letter.
"""

import os

LINE = (
    "Sorry — I'm a $19 router with one blinking light, and you wanted a "
    "stadium stream through two walls and a fish tank; orange was my "
    "resignation letter."
)


def main() -> None:
    # Gate: one UTF-8 line of 1-200 characters, nothing else.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
