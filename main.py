"""Cheese-Pull Ramen, No Broth — a 2 AM three-ingredient snack.

Writes the recipe entry to /output/entry.txt for the make.fun judge.
"""

import os

ENTRY = """Cheese-Pull Ramen, No Broth
Ingredients (exactly 3): 1 pack instant ramen (throw the seasoning packet away), 1 egg, 2 slices American cheese.
Boil the noodles in just enough water to cover them, 2 minutes. Drain all but 3 tablespoons of the water. Crack the egg on top, lid on, lowest heat, 60 seconds. Lay the cheese over everything, lid back on for 30 seconds, then stir hard: the cheese and starchy water turn into a glossy sauce and the yolk breaks into it. Eat from the pot. The bowl is asleep."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 600, f"entry is {len(ENTRY)} chars, gate is 1-600"
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
