#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams entry.

Writes one short recipe: every ingredient in grams, whisking and
layering in order, one temperature tip. Deterministic, standard
library only.
"""
import os
import sys

# Revised from a looser draft ("mix matcha with hot water, pour
# over milk and ice"): every amount is now in grams on one line,
# the sweetener dissolves in the warm shot instead of sinking
# through cold milk, the pour is slow and over the ice so the
# layer actually forms, and the single tip (75C, not boiling) is
# the same temperature the whisk step uses, so nothing conflicts.
RECIPE = (
    "Perfect iced matcha latte (1 glass)\n"
    "4g ceremonial matcha, 60g water, 180g cold milk, "
    "10g honey or sugar, 100g ice.\n"
    "Sift matcha into a bowl, add sweetener and the water at "
    "75\u00b0C, and whisk in a fast M shape for 20 seconds until "
    "smooth and lightly frothy.\n"
    "Fill a glass with the ice, pour in the milk, then slowly "
    "pour the matcha over the ice so it layers. Stir before "
    "drinking.\n"
    "Tip: 75\u00b0C water, not boiling, keeps matcha sweet, "
    "not bitter."
)


def main() -> None:
    # Gate self-check: UTF-8 text, 1-500 characters, not blank,
    # and every required element present (grams, whisk, layer, tip).
    assert 1 <= len(RECIPE) <= 500 and RECIPE.strip()
    for needle in ("4g ceremonial matcha", "60g water", "180g cold milk",
                   "10g honey or sugar", "whisk", "layers", "Tip:"):
        assert needle in RECIPE, needle
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
