#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line describing one very specific cat to /output/entry.txt.
The line is fixed text: no randomness, no input, no network.
"""

import os

LINE = (
    "At 4 a.m. sharp, Mochi — orange tabby, one white sock — "
    "headbutts my bedroom door open, steals my chair, and shoves "
    "the basil plant off the sill, then purrs like he pays rent."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
