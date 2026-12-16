#!/usr/bin/env python3
"""Write a rescue plan for an oversalted pot of vegetable soup."""

import os

PLAN = """Two-Pot Dilution Rescue
1. Ladle half the soup, about 2 litres, into a second pot. Freeze it for another meal, to dilute then; nothing is wasted.
2. Add 1.5 litres hot water, 150g rinsed red lentils, 2 carrots and 1 potato, both cut in 1cm dice, to the serving pot. Simmer 12 minutes, stirring twice.
3. Stir in 1 tablespoon olive oil, juice of half a lemon, 1 teaspoon black pepper and a handful of chopped parsley. Taste: if still sharp, add 250ml hot water. Simmer 2 minutes; serve with unsalted bread.
Why it works: only dilution truly lowers salt; unsalted lentils and vegetables restore body, while lemon and oil soften the salty edge.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
