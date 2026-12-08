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

# Competition gate: /output/entry.txt must be UTF-8 text, 1 to 200
# characters, not only whitespace. Fail loudly here rather than
# producing an invalid entry.
if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
    raise SystemExit(
        f"ENTRY fails the 1-200 character gate: "
        f"{len(ENTRY)} characters (must be 1-200, non-whitespace)"
    )


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
