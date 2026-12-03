#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — writes the champion recipe to /output/entry.txt.

Deterministic: no network, no clock, no randomness. The recipe text below
is the champion of a 12-candidate pool judged head-to-head by the RULES.txt
rubric (completeness, deliciousness, beginner clarity, inventive variations,
fluffy-and-golden technique): smoked salmon, cream cheese, dill and lemon
zest over soft French-style eggs.
"""

from pathlib import Path

RECIPE = """THE BRUNCH OMELETTE — 1 serving, 6 minutes
You need: 3 large eggs, 1 tbsp cold water, 1/4 tsp salt, 1 tbsp butter, 2 slices smoked salmon torn into ribbons, 1 tbsp cream cheese, 1 tbsp chopped dill, 1 tsp lemon zest.
1. Whisk eggs, water and salt 30 sec until uniform.
2. Melt butter in an 8-inch pan over medium-low heat, 1 min, until foaming.
3. Pour in eggs, stir small circles with a fork 25 sec as curds form.
4. Stop stirring, push set edges to the center 30 sec until the top is just wet.
5. Lay salmon, cream cheese and dill on one half. Fold, rest 20 sec, slide onto a plate, finish with lemon zest.
Variations: (1) Smoked trout + creme fraiche + chives. (2) Crab meat + butter + tarragon for special occasions.
Tips: (1) Salmon never touches the hot pan — it goes on finished eggs so it stays silky, not grey. (2) Low heat keeps eggs pale gold; high heat browns them fast. (3) Fold while the top is glossy: cream cheese melts from leftover heat, omelette stays fluffy, never rubbery."""

def main() -> None:
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(RECIPE, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(RECIPE, encoding="utf-8")

if __name__ == "__main__":
    main()
