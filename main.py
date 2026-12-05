#!/usr/bin/env python3
"""One line to your past self before that trade.

Writes exactly one line to /output/entry.txt: a warning from the future
to the past self moments before opening a 100x long on LUNA at $88,
hours before the collapse. Deterministic, standard library only.
"""

import os

LINE = (
    "Hey, it's you from next week \u2014 do NOT open that 100x long on "
    "LUNA at $88: in a week it's $0.0001, your account is gone, and "
    "all that's left is the screenshot everyone laughs at."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
