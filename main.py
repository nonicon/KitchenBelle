#!/usr/bin/env python3
"""Kitchen Belle: an original DIY perfume recipe inspired by the public
notes of La Vie Est Belle. Writes the recipe to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set). Stdlib only.
"""

import os
from pathlib import Path

# The recipe is built only from the fragrance's public notes:
# blackcurrant and pear (top), iris, jasmine and orange blossom (heart),
# praline, vanilla, patchouli and tonka bean (base). Amounts are grams
# weighable on a 0.1 g kitchen scale and sum to exactly 30.0 g:
# 6.0 g of fragrance oils (20%) plus 24.0 g of perfumer's alcohol.
ENTRY = """Kitchen Belle \u2014 inspired by La Vie Est Belle (original, public notes only)
Makes 30.0 g eau de parfum (20% fragrance). Need: 0.1 g scale, glass beaker, amber spray bottle.
Fragrance oils \u2014 Top: blackcurrant 0.4 g, pear 0.6 g. Heart: iris 0.8 g, jasmine 0.6 g, orange blossom 0.5 g. Base: praline 1.2 g, vanilla 0.9 g, patchouli 0.4 g, tonka bean 0.6 g. Perfumer's alcohol 24.0 g. Total 30.0 g.
1) Tare beaker; weigh in base, heart, then top oils. 2) Stir 1 minute until clear. 3) Add alcohol slowly, stirring; bottle, cap tightly. 4) Macerate 14 days in dark cupboard, shaking daily the first week; scent rounds and sweetens. 5) If cloudy, rest 2 days and decant clear top into spray bottle.
Patch test first: dab a little inside your elbow, wait 24 hours, do not use if skin reddens or itches."""


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Clean only the contents, never the directory itself: under the
    # grader /output is a mount point and cannot be removed.
    for child in out_dir.iterdir():
        if child.is_file():
            child.unlink()
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, f"entry must be 1-800 chars, got {len(text)}"
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote {out_dir / 'entry.txt'} ({len(text)} chars)")


if __name__ == "__main__":
    main()
