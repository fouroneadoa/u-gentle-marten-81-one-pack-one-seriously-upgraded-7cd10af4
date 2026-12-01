"""One Pack, One Seriously Upgraded Bowl.

Writes the winning recipe (Smoky Gochujang Carbonara Noodles) to
entry.txt in the grader output directory.

Stdlib only. The output directory is never deleted or recreated: the
grader mounts it and only MAKEFUN_OUTPUT_DIR is guaranteed to be set,
so write there first and fall back to OUT_DIR.
"""

import os
import sys

RECIPE = (
    "SMOKY GOCHUJANG CARBONARA NOODLES\n"
    "1 pack instant noodles (chicken). Sauce (broth boost): 1 tbsp gochujang, "
    "1 egg yolk, 15g parmesan, 1 tsp soy, 1 tsp lemon juice. "
    "Protein: 50g diced smoked bacon. Veg: 1 spring onion. "
    "Topping: 1 tsp sesame, chilli flakes.\n"
    "1. Fry bacon 3 min, medium, till crisp. Keep the fat in the pan.\n"
    "2. Boil noodles 2 min 30 sec, high heat. Save 60ml broth, drain the rest.\n"
    "3. Off heat. Whisk yolk, gochujang, parmesan, soy, lemon + 30ml noodle water till glossy.\n"
    "4. Toss noodles + bacon in sauce 30 sec, off heat. Loosen with saved broth. "
    "Top onion, sesame, flakes.\n"
    "Vary: Swap bacon for 60g mushrooms, fried 4 min. Or add 1 tsp honey for sweet heat.\n"
    "Tips: Sauce off heat or yolk scrambles. Noodle water is the sauce; never rinse. "
    "Eat at once; it thickens in 2 min.\n"
    "No cream, no second pan: the yolk and the noodle water do the work."
)

MAX_CHARS = 1000


def output_dir():
    """Grader output dir: MAKEFUN_OUTPUT_DIR first, OUT_DIR as fallback."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    raise SystemExit("neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set")


def main():
    chars = len(RECIPE)
    if not 1 <= chars <= MAX_CHARS:
        raise SystemExit(f"recipe is {chars} chars, gate needs 1-{MAX_CHARS}")
    if not RECIPE.strip():
        raise SystemExit("recipe is only whitespace")
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(RECIPE)
    # Self-check: what landed on disk must be exactly what we wrote.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != RECIPE.encode("utf-8"):
        raise SystemExit("entry.txt on disk does not match the recipe")
    print(f"wrote {path} ({chars} chars, verified)")


if __name__ == "__main__":
    main()
