#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 home recipe to entry.txt.

The output directory comes from the MAKEFUN_OUTPUT_DIR environment
variable (default /output) and is never derived from this script's own
directory: the grader runs the program with the repository mounted
read-only, so writing under the script directory would fail. The file
is written as <MAKEFUN_OUTPUT_DIR>/entry.txt and left world-readable.
"""
import os

ENTRY = """BR540 AT HOME - 30 mL, 15% eau de parfum
Buy from a perfumery supplier: perfumer's alcohol, saffron absolute, jasmine absolute, amberwood (Cedramber), ambergris tincture 3% (or ambrette seed), fir balsam, cedarwood oil, ambroxan 10%, oakmoss absolute (atranol-free), ethyl maltol 10% for the sugar-cane sweetness.
CONCENTRATE - 90 drops = 4.5 mL: saffron 4, jasmine 8, amberwood 16, ambergris 8, fir balsam 10, cedar 12, ambroxan 14, oakmoss 6, ethyl maltol 12.
METHOD: add base first - cedar, oakmoss, ambroxan, fir balsam, ethyl maltol - then heart (amberwood, ambergris), then top (jasmine, saffron). Swirl, add 25.5 mL alcohol: 4.5 + 25.5 = 30 mL, 15% strength.
MACERATE 4 weeks in a cool dark place, shaking gently twice a week. Ready when the alcohol edge is gone and a strip smells round and sweet-woody after 30 minutes.
WEAR: 2 sprays on pulse points. Store upright, cool and dark; use within 12 months. Original inspired-by blend, not the commercial formula."""


def main():
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(f"ENTRY length {len(ENTRY)} outside 1-1000 chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
