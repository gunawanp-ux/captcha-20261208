#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes the CAPTCHA's line to entry.txt. The grader runs this program
with MAKEFUN_OUTPUT_DIR set to the output mount (or /output by
default); the line is written with no trailing newline so the gate
counts exactly the joke's characters.
"""

import os

ONE_LINER = (
    "Congratulations, you clicked the bicycles correctly -- now prove "
    "you're human by explaining why you also clicked the motorcycle "
    "twice."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ONE_LINER)


if __name__ == "__main__":
    main()
