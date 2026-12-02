#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest entry (make.fun).

Writes one original toast recipe to /output/entry.txt: one thick slice of
white bread plus exactly four ordinary pantry ingredients, ready in four
minutes. Stdlib only.
"""

import os

RECIPE = """Midnight toast that bites back: creamy peanut butter, hot chili crisp, sweet honey, salty flakes on crackling bread. Four minutes, no cooking.

1 thick slice white bread
2 tbsp peanut butter
1 tsp chili crisp
1 tsp honey
1 pinch flaky salt

Toast the bread deep golden. Spread the peanut butter edge to edge while hot so it melts in. Drizzle the honey, spoon the chili crisp over, finish with salt. Eat it over the sink — crunch, slow heat, sweet-salty drip."""

MIN_LEN = 1
MAX_LEN = 600


def main() -> None:
    text = RECIPE.strip()
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise ValueError(
            f"recipe must be {MIN_LEN}-{MAX_LEN} characters, got {len(text)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
