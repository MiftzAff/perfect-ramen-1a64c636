#!/usr/bin/env python3
"""Frothed Tonkotsu, Torched Chashu — one-line ramen recipe (<=200 chars).

Design: every clause is a cookable instruction, no slogan filler. The line
packs the five beats the brief asks for, in cooking order:
  1. broth built   — 1kg pork bones + ginger simmered 8h, 350ml tonkotsu
  2. seasoning     — 30ml shoyu tare + 1tsp black garlic oil whisked in
  3. noodles       — 120g straight (Hakata-style) noodles, boiled 60s firm
  4. toppings      — torched chashu, ajitama, scallion
  5. the trick     — froth the broth 10s so it lands like a cappuccino foam
Quantities are per bowl, so the recipe can be cooked exactly as written.
The froth is the memorable move: ten seconds with a blender turns heavy
tonkotsu light and aromatic without diluting it. Line length: 198/200 chars.
"""

import os
from pathlib import Path

LINE = (
    "Simmer 1kg pork bones+ginger 8h; whisk 30ml shoyu tare+1tsp black "
    "garlic oil into 350ml tonkotsu broth, add 120g straight noodles "
    "boiled 60s, top torched chashu, ajitama, scallion; trick: froth 10s."
)


# Each beat the brief requires, as keywords that must survive any edit.
REQUIRED_BEATS = {
    "broth": ("pork bones", "8h", "tonkotsu broth"),
    "noodle timing": ("120g straight noodles", "boiled 60s"),
    "seasoning": ("30ml shoyu tare", "black garlic oil"),
    "topping": ("torched chashu", "ajitama", "scallion"),
    "trick": ("trick: froth 10s",),
}


def validated_line() -> str:
    line = LINE.strip()
    assert line, "line must be non-empty"
    assert "\n" not in line and "\r" not in line, "line must be one line only"
    assert len(line) <= 200, f"line is {len(line)} chars, limit is 200"
    lowered = line.lower()
    for beat, keywords in REQUIRED_BEATS.items():
        for keyword in keywords:
            assert keyword in lowered, f"missing {beat} detail: {keyword!r}"
    return line


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(validated_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
