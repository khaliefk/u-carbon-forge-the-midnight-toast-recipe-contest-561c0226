"""Midnight toast recipe entry for make.fun.

Writes one toast recipe to entry.txt in $MAKEFUN_OUTPUT_DIR
(falling back to /output when the variable is unset).
"""

import os
import sys

ENTRY = """Midnight Miso-Honey Brown Butter Egg Toast
1 slice thick sourdough
1 large egg
1 tbsp butter
1 tsp white miso
1 tsp honey

1. Toast sourdough 3 min until deep golden and crunchy. Press center with a spoon into a shallow well.
2. Melt butter in a skillet on medium-low 2 min until foaming, amber and nutty. Crack in egg; cook 2 min, no flipping, until edges are lacy-crisp, whites set, yolk still wobbles.
3. Stir miso and honey into hot butter 20 sec until glossy, sweet-salty and caramelized. Slide egg onto toast, spoon glaze over, pierce yolk so it floods the well. Eat hot, crackling.
"""


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 600):
        print(f"entry length {len(text)} outside 1-600", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
