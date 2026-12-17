#!/usr/bin/env python3
"""Inspired-by Libre recipe: emits the grams and steps."""
import os

RECIPE_LINES = [
    "Inspired-by Libre perfume (one 30 g bottle, original blend from the public notes)",
    "You need: perfumer's alcohol 24 g, lavender oil 1.8 g, mandarin oil 1.2 g, blackcurrant bud absolute 0.3 g, petitgrain oil 0.6 g, orange blossom absolute 0.7 g, jasmine absolute 0.5 g, vanilla absolute 0.5 g, white musk accord 0.4 g, a dark glass bottle.",
    "1. Add the absolutes and musk to the bottle first, then the lavender, petitgrain and mandarin; swirl until fully dissolved.",
    "2. Pour in the alcohol slowly, cap, and shake gently for 30 seconds.",
    "3. Rest it in a dark cupboard 14 days, shaking once a day; the lavender should stay bright while the vanilla rounds the edges.",
    "4. If it smells sharp, rest 7 more days. Spray on pulse points, never on broken skin; patch-test first and keep away from flame.",
]


def bottle_recipe() -> None:
    assert len("\n".join(RECIPE_LINES)) <= 800  # gate: at most 800 characters
    shelf = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(shelf, exist_ok=True)
    label = os.path.join(shelf, "entry.txt")
    with open(label, "w", encoding="utf-8") as bottle:
        bottle.write("\n".join(RECIPE_LINES) + "\n")


if __name__ == "__main__":
    bottle_recipe()
