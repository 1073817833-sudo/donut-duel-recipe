#!/usr/bin/env python3
"""Donut Duel entry: writes one donut recipe to /output/entry.txt.

Gate (from the kit spec): the file must be UTF-8 text of 1 to 1000
characters, not only white space.
"""

import os
import sys

RECIPE = """Brown-Butter Miso-Glazed Ring Donuts (makes 8)

Dough: 250g bread flour, 7g instant yeast, 40g caster sugar, 4g fine salt, 120ml warm whole milk (40\u00b0C), 1 large egg, beaten, 30g soft unsalted butter, plus oil for frying.

Glaze: 60g white miso, 80g icing sugar, 30ml warm milk, 1 tsp toasted sesame seeds.

1. Mix flour, yeast, sugar and salt. Add milk and egg; knead 8 minutes until smooth. Knead in the butter; knead 2 minutes more. Cover and rise 60 minutes, until doubled.
2. Roll the dough 1.5cm thick. Cut 8 rings with an 8cm cutter and a 3cm hole. Rest 30 minutes until puffy.
3. Heat oil to 175\u00b0C. Fry 90 seconds per side until deep golden. Drain on paper.
4. Whisk miso, icing sugar and milk until smooth. Dip the warm donuts, sprinkle with sesame, and serve within 2 hours.

Safety: hot oil burns - use a thermometer, never leave the pan alone, keep children away. Store airtight for 1 day; do not refrigerate.
"""


MAX_CHARS = 1000
MIN_CHARS = 1


def main() -> int:
    text = RECIPE
    # Gate: 1 to 1000 characters, not only white space, valid UTF-8.
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only white space"
    encoded = text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Verify the file round-trips byte-identically to the intended recipe.
    with open(path, "rb") as f:
        assert f.read() == encoded, "entry.txt does not match the recipe bytes"
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
