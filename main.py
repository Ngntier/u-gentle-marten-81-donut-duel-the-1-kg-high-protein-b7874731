"""Donut Duel: The 1 kg High-Protein Recipe.

Writes the complete donut recipe to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). Python 3.13 standard library only; deterministic,
no network, no wall clock, no randomness.
"""

import os

RECIPE = """Cloud-Soft 1 kg Donuts — pillowy, golden, never greasy.
Ingredients: 1000 g high-protein flour, 11 g instant yeast, 110 g sugar, 16 g salt, 3 eggs, 450 ml warm milk, 90 g soft butter.
1. Mix flour, yeast, sugar and salt. Add eggs and warm milk (35 C); knead 10 min, add butter, knead 2 min more to a smooth dough that passes the windowpane test.
2. Rest 10 min so the strong flour relaxes, then bulk proof 75 min at 28 C until doubled.
3. Roll 1.5 cm thick, cut 8 cm rings, proof 35 min until puffy.
4. Fry in oil at 172 C, 75 seconds per side, until deep golden; drain on a rack.
Toppings: (a) Vanilla glaze — 150 g icing sugar + 3 tbsp milk + vanilla. (b) Cinnamon sugar — 100 g sugar + 2 tsp cinnamon, tossed warm.
Tips: 1. Keep oil at 170-175 C — too cool soaks up grease, too hot burns the outside and leaves dough raw. 2. Never over-proof: puffy, not collapsed, or rings sink in the oil. 3. Cool on a rack, not paper, so steam escapes and donuts stay crisp outside, soft inside.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
