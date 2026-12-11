#!/usr/bin/env python3
"""Donut Duel: Recipes Go Head to Head — a deterministic duel scorecard.

Fresh architecture: a duel scorecard. Two donut recipes (a classic
glazed ring and a filled brioche bomb) are scored on four criteria
(flavour, texture, effort, crowd joy); the scorecard prints both
recipes in short form and declares the winner. A gate enforces the
1000-character cap. Pure stdlib, no network, no clock, no randomness.
"""

import os
import sys

# (name, ingredients, steps, scores: flavour, texture, effort, joy)
RECIPES = [
    ("Classic Glazed Ring",
     "500 g flour, 7 g yeast, 60 g sugar, 2 eggs, 60 g butter, 180 ml milk; glaze: 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla",
     "knead 10 min, rise 1 h, cut rings, rise 30 min, fry 90 s a side at 175 C, dip in glaze while warm",
     (4, 5, 5, 4)),
    ("Brioche Bomb, custard-filled",
     "500 g flour, 10 g yeast, 80 g sugar, 3 eggs, 100 g butter, 150 ml milk; filling: 300 ml custard, dusting sugar",
     "knead 12 min, rise 90 min, roll balls, rise 45 min, fry 2 min a side at 170 C, pipe custard in, dust",
     (5, 4, 3, 5)),
]
CRITERIA = ("flavour", "texture", "effort", "crowd joy")
MAX_CHARS = 1000


def scorecard(recipes):
    lines = ["DONUT DUEL - TWO RECIPES, ONE WINNER"]
    lines.append("")
    totals = {}
    for name, ingredients, steps, scores in recipes:
        lines.append(f"{name.upper()}: {ingredients}.")
        lines.append(f"Method: {steps}.")
        marks = ", ".join(f"{c} {s}/5" for c, s in zip(CRITERIA, scores))
        lines.append(f"Scores: {marks}.")
        lines.append("")
        totals[name] = sum(scores)
    winner = max(totals, key=totals.get)
    lines.append(
        f"WINNER: {winner} ({totals[winner]} points) - the custard bomb wins "
        f"on flavour and joy, even though the glazed ring is quicker to make."
    )
    return "\n".join(lines) + "\n"


def gate(text):
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"gate: duel is {len(text)} chars, must be 1-{MAX_CHARS}")
    if "WINNER" not in text:
        raise SystemExit("gate: duel must declare a winner")
    if "GLAZED RING" not in text or "BRIOCHE BOMB" not in text:
        raise SystemExit("gate: duel must present both recipes")


def main(argv):
    text = scorecard(RECIPES)
    gate(text)
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return text


if __name__ == "__main__":
    main(sys.argv)
