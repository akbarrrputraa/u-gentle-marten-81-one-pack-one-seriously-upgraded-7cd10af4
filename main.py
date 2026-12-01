"""One Pack, One Seriously Upgraded Bowl.

Writes the complete upgraded instant-noodle recipe to /output/entry.txt
(the scorer's gate: UTF-8 text, 1-1000 characters).
"""

import os

RECIPE = """One-Pack Miso-Butter Ramen

Broth boost: 1 pack instant ramen (chicken/shoyu), 1 tbsp white miso, 1 tsp soy sauce, 1/2 tsp sesame oil, 1 tsp chilli crisp, 400 ml water.
Protein: 2 slices deli ham (60 g), torn.
Vegetables: 1 spring onion, sliced; 30 g baby spinach.
Egg: 1 egg, soft-boiled 6.5 min.
Toppings: 1 tsp butter, 1 tsp sesame seeds.

1. Boil 400 ml water on high. Cook noodles 2 min.
2. Stir in sachet, miso, soy sauce; simmer on medium 1 min.
3. Add ham and spinach; cook 1 min until spinach wilts.
4. Boil the egg 6.5 min, ice bath 1 min, peel, halve.
5. Bowl it up, top with egg, spring onion, butter, sesame, chilli crisp. Eat at once.

Variations: (1) Peanut-lime: swap miso for 1 tbsp peanut butter + a lime wedge. (2) Tuna-corn: swap ham for half a tin of tuna + 2 tbsp sweetcorn; skip butter.

Tips: (1) Cook noodles 30 sec under pack time - they finish in the broth. (2) Stir miso in off the boil so it stays fragrant. (3) Eat within 5 minutes; noodles go soggy fast.
"""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
