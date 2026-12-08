#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes one line, spoken by a CAPTCHA challenge to the human proving
they are not a robot, to /output/entry.txt.

Deterministic: stdlib only, no network, no randomness, no input files.
"""

import os

ENTRY = (
    "Please select all squares containing a bicycle. "
    "There are no bicycles. "
    "We just wanted to watch you look."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
