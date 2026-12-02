#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

Writes one original pitch (<= 600 characters) to /output/entry.txt.
Deterministic, no network, no secrets: the pitch is a constant below.
Local test: OUTPUT_DIR=/tmp/smoke python3 main.py
"""

import os

# The pitch: one kilo of pizza, protein made concrete and believable.
# Dough 250 g Greek yogurt (~25 g protein) + 250 g flour (~30 g),
# 200 g low-fat mozzarella (~44 g), 200 g chicken breast (~62 g):
# about 160 g protein in all, so "over 140 grams" stays honest.
# Weights add up to the kilo: 500 g dough + ~100 g sauce + 200 g
# cheese + 200 g chicken.
PITCH = (
    "One kilo of pizza, over 140 grams of protein, zero compromise. "
    "A Greek-yogurt dough \u2014 250 g yogurt kneaded with 250 g flour \u2014 "
    "bakes crisp outside, chewy inside. Spread San Marzano tomato sauce, "
    "scatter 200 g of low-fat mozzarella until it pools golden, then crown "
    "it with 200 g of herb-roasted chicken breast, still juicy from the oven. Mix, roll, load, bake "
    "12 minutes at 220\u00b0C in your home oven: no protein powder, no "
    "special kit, just shop-bought ingredients doing honest work. One "
    "quarter of the pie is a quarter of your day's protein. "
    "Bake it tonight."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = PITCH.strip()
    assert 1 <= len(text) <= 600, f"pitch is {len(text)} chars, must be 1-600"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
