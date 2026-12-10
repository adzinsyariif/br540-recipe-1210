#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 home recipe to /output/entry.txt.

The output path is resolved relative to this script's own directory,
never from the process working directory.
"""
import os

ENTRY = """BR540 AT HOME - 30 mL, 15% eau de parfum
Buy from a perfumery supplier: perfumer's alcohol, saffron absolute, jasmine absolute, amberwood (Cedramber), ambergris tincture 3% (or ambrette seed), fir balsam, cedarwood oil, ambroxan 10%, oakmoss absolute (atranol-free), ethyl maltol 10% for the sugar-cane sweetness.
CONCENTRATE - 90 drops = 4.5 mL: saffron 4, jasmine 8, amberwood 16, ambergris 8, fir balsam 10, cedar 12, ambroxan 14, oakmoss 6, ethyl maltol 12.
METHOD: add base first - cedar, oakmoss, ambroxan, fir balsam, ethyl maltol - then heart (amberwood, ambergris), then top (jasmine, saffron). Swirl, add 25.5 mL alcohol: 4.5 + 25.5 = 30 mL, 15% strength.
MACERATE 4 weeks in a cool dark place, shaking gently twice a week. Ready when the alcohol edge is gone and a strip smells round and sweet-woody after 30 minutes.
WEAR: 2 sprays on pulse points. Store upright, cool and dark; use within 12 months. Original inspired-by blend, not the commercial formula."""


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(script_dir, "output", "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
