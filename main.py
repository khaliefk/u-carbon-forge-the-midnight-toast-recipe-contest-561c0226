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

1. Toast sourdough 3 min until deep golden, crunchy. Press center with a spoon into a shallow well.
2. Heat butter on medium 90 sec until foam subsides, amber and nutty. Crack in egg; cook 2 min, no flipping, till edges lacy-crisp, whites set, yolk wobbles.
3. Slide egg onto toast, yolk intact in well. Stir miso and honey into hot butter in pan 20 sec till glossy, sweet-salty, caramelized. Spoon glaze over, pierce yolk to flood the well. Eat hot, crackling.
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
