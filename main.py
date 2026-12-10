#!/usr/bin/env python3
"""Write one brown-butter brioche donut recipe to /output/entry.txt.

No dependencies, no network, no files outside the repo are read.
The recipe text is fully contained in this file.
"""

import os

RECIPE = """Brown-Butter Brioche Donuts with Maple Glaze and Toasted Pecans
Makes 12. Brown 90 g butter over medium heat until nutty and amber, 4 minutes, then cool.
Dough: 500 g bread flour (4 cups), 7 g instant yeast (2 1/4 tsp), 60 g sugar (1/4 cup), 10 g salt (1 3/4 tsp), 2 large eggs, room temperature, 220 ml warm milk (just under 1 cup, 38 C), 60 g brown butter, cooled.
Mix dry ingredients, add eggs and milk, knead 8 minutes. Knead in brown butter 5 more minutes until smooth. Cover and proof 1 hour until doubled.
Roll 1.5 cm thick, cut 12 rings with an 8 cm cutter, proof on floured parchment 30-40 minutes until puffy. Heat oil to 175 to 180 C (350 to 360 F); fry 3 at a time, 60 to 75 seconds per side, until deep golden. Drain, cool 5 minutes.
Glaze: whisk 150 g powdered sugar (1 1/4 cups), 60 ml maple syrup (1/4 cup), 30 g melted brown butter, 30 ml milk (2 tbsp) and a pinch of salt. Dip warm donuts, sprinkle 60 g toasted pecans, chopped, and set 10 minutes. Best the same day.
"""

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    """Entry must be non-empty, non-whitespace, and at most 1000 chars."""
    if not text or not text.strip():
        raise ValueError("recipe text is empty")
    if len(text) > 1000:
        raise ValueError("recipe text is %d chars, over the 1000 limit" % len(text))
    return text


def write_entry(text):
    """Create /output if needed (0755), then write entry.txt (0644)."""
    if not os.path.isdir(OUTPUT_DIR):
        os.mkdir(OUTPUT_DIR, 0o755)
        try:
            os.chmod(OUTPUT_DIR, 0o755)
        except OSError:
            pass
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(OUTPUT_FILE, 0o644)


def main():
    text = validate(RECIPE)
    write_entry(text)
    print("Wrote %s (%d characters)" % (OUTPUT_FILE, len(text)))


if __name__ == "__main__":
    main()
