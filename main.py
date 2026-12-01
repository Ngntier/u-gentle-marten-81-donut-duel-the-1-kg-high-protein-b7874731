import os

RECIPE = """Brown-Butter Pillow Donuts — Crisp Outside, Custardy Inside
Nutty brown butter, a crisp shell, a soft custardy crumb.

Ingredients: strong flour 1000 g, instant yeast 11 g, sugar 110 g, salt 16 g, eggs 3 (about 150 g), milk 430 ml, butter 90 g, browned and cooled. 60% hydration.

1. Brown butter until nutty and amber; cool to warm.
2. Mix flour, yeast, sugar, salt. Add eggs, warm milk (35°C), butter. Rest 10 min, knead 12 min to windowpane.
3. Bulk proof 75 min until doubled.
4. Roll, cut rings, proof 40 min until puffy.
5. Fry at 172°C, 75 s per side, until deep golden.
6. Drain on a wire rack.

Toppings: (1) Brown-butter glaze: whisk brown butter, icing sugar, milk, vanilla; dip warm donuts. (2) Cinnamon sugar: toss warm donuts in caster sugar and cinnamon.

Tips: 1. Hold oil at 172°C — too cool is greasy, too hot is raw inside. 2. Do not over-proof, or they collapse in the oil. 3. Fry in small batches so oil stays hot; drain on a wire rack, not paper, to stay crisp."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
