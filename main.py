"""The Microwave's Best Excuse — v5 entry.

The microwave confesses: it spent the whole cycle heating the plate,
while the food merely went along for the ride.
"""

import os
from pathlib import Path

EXCUSE_PARTS = {
    "confession": "I've been heating the plate this whole time",
    "punchline": "the food was just along for the ride and never once asked to be warmed up",
}

MAX_CHARS = 280


def build_excuse(parts):
    return parts["confession"] + " \u2014 " + parts["punchline"]


def checked_line():
    line = build_excuse(EXCUSE_PARTS)
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("excuse must be 1-280 characters, got %d" % len(line))
    if line != line.strip() or "\n" in line:
        raise ValueError("excuse must be a single clean line")
    return line


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(checked_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
