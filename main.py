# The Coco Mademoiselle Copycat Perfume Recipe
# An original inspired-by blend built from the fragrance's public
# notes: Sicilian orange and bergamot on top; May rose, jasmine and
# lychee in the heart; patchouli, vetiver, vanilla and white musk
# at the base. Ratios favour the citrus sparkle and the musky
# patchouli dry-down that make the original recognisable, with the
# rose-jasmine heart kept sheer rather than soapy. Drops are counted
# with a standard pipette (about 20 drops per ml), so the oils total
# roughly 6 ml in 24 ml of alcohol: a true eau de parfum strength.
# Maceration is not optional garnish; it is where the citrus stops
# shouting and the patchouli-musk base becomes the recognisable part.
import os

ENTRY = """Coco Mademoiselle-inspired (an original blend, not the formula)
For 30 ml eau de parfum: 24 ml perfumer's alcohol + 6 ml cosmetic-grade fragrance oils.
Top: Sicilian orange 12 drops, bergamot 18 drops.
Heart: May rose 10, jasmine 12, lychee 6.
Base: patchouli 14, vetiver 4, vanilla 8, white musk 16.
1) In a dark glass bottle add base, then heart, then top to the alcohol; swirl, don't shake.
2) Rest 48 hours; test on a blotter. Flat? +2 drops bergamot. Sharp? +2 drops musk.
3) Macerate 2-4 weeks cool and dark, swirling daily the first week.
4) Chill overnight, filter through a coffee filter, bottle. Patch-test before wearing."""

def main():
    # The recipe out, exactly as judged; no trailing explanation.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
