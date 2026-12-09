#!/usr/bin/env python3
"""Write the cat's one-line review of its human's life choices.

Entry for the make.fun bounty "Your Cat's One-Line Review of Your Life
Choices": a program that writes one line (at most 199 characters) to
/output/entry.txt, in the cat's own voice.
"""

import os

LINE = (
    "He works sixty hours a week to afford this apartment, then spends his "
    "one day off scrubbing my hairball off the rug. Of all his life "
    "choices, I approve of one: me."
)


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry() -> str:
    path = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
