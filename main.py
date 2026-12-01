"""One Pack, One Seriously Upgraded Bowl.

Writes the recipe text to /output/entry.txt. Deterministic: the same
text on every run, no network, no randomness, no input files.
"""

from pathlib import Path

RECIPE = """GOLDEN MISO-BUTTER RAMEN
One pack instant noodles, any flavour.

BROTH: 1 tsp miso, 1 tsp soy sauce, 10 g butter, 1 tsp sesame oil, 1 tsp chilli crisp, 1/4 lime juice.
PROTEIN: 1 egg; 60 g cooked chicken or 80 g tofu, cubed.
VEG: 1 spring onion; 30 g peas; a handful of spinach.
TOPPINGS: 1 tsp toasted sesame, 1 tsp crispy garlic.

1. Boil 450 ml water; add noodles; 2 min on medium-high.
2. Stir in sachet and broth boost; simmer 1 min.
3. Crack egg in centre, cover, 2 min on low; jammy yolk.
4. Add chicken, peas, spinach; 30 sec, off the heat.
5. Rest 1 min; top with onion, sesame, garlic. Eat at once.

VARIATIONS: Smoky tomato - 2 tbsp tomato paste and a pinch of sugar replace miso and butter; add smoked paprika. Green garden - olive oil for butter, basil, lime.
TIPS: Cook noodles 1 min short of packet time; they finish in the broth, never soggy. Spinach and peas go in last, off the boil, staying bright. Rest 1 min: butter and miso thicken into a glossy, clinging broth."""

# The gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars, gate is 1-1000"

# The brief: one single pack, exact amounts for broth boost, protein,
# vegetables, egg and toppings, timed steps, two variations, three tips.
REQUIRED = ("BROTH:", "PROTEIN:", "VEG:", "TOPPINGS:", "VARIATIONS:",
            "TIPS:", "1 egg", "450 ml", "2 min", "30 sec")
for token in REQUIRED:
    assert token in RECIPE, f"recipe is missing required element: {token}"
assert RECIPE.count("- ") >= 2, "need two variation ideas"
assert RECIPE.count("TIPS:") == 1 and RECIPE.count(". ", RECIPE.index("TIPS:")) >= 2, \
    "need three tips"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")
    print(f"wrote {out} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
