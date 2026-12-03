"""One Pan, One Perfect Omelette.

Writes the complete recipe text to /output/entry.txt (995 chars, under the
1000-character gate). No input, no network, no dependencies.
"""

import os

RECIPE = """One Pan, One Perfect Omelette — for my father, home from night shift. The first bite makes him sit down.

3 large eggs, 1 tbsp cold water, 1/4 tsp salt, pinch of white pepper, 15 g cold butter, 40 g Gruyere, grated, 2 tbsp chives.

Whisk eggs, water, salt and pepper 30 seconds until no white streaks remain. Melt butter in a 20 cm pan over medium-low heat until it foams, about 1 minute; never let it brown. Pour in the eggs, stir constantly with a fork 20 seconds, then stop and let the base set 30 seconds. Scatter cheese and chives on top, tilt and roll the omelette onto a plate. Rest 1 minute — the inside stays creamy, never rubbery.

Variations: smoked salmon and dill with creme fraiche; or mushrooms fried first in the same pan with garlic, folded in with thyme.

Tips: (1) Fluffy — cold water and 30 seconds of whisking trap air. (2) Golden — medium-low heat; butter that foams, never browns. (3) Never rubbery — slide it off while the top is still glossy; the pan's heat finishes it."""


def main() -> None:
    text = RECIPE
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, gate is 1-1000"
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
