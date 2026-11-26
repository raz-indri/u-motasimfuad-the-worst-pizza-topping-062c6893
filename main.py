"""The Worst Pizza Topping — one funny line pitching a terrible topping.

Writes exactly the winning line (and nothing else) to entry.txt.
"""

import os

LINE = "Our new topping is the pizza box itself \u2014 cardboard, extra grease, zero flavour, and somehow still the best part."


def main():
    # The gate counts every character, so write the line exactly once
    # with no trailing newline and no extra whitespace.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
