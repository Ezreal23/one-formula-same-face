import os

ENTRY = """ONE FORMULA, SAME FACE: paste FACE+STYLE unchanged; edit only {slots}. New person = swap FACE.
FACE Juno31: long oval, square jaw; almond dark-brown eyes one width apart, shallow L-lid fold; straight low brows; slim nose, round tip; thin-upper/full-lower lips; warm-olive pores; 2mm mole under L eye; black centre-part, straight hairline.
STYLE+LIGHT: 85mm editorial photo; teal shadows, amber skin, rust accent; fine grain, unsmoothed; soft key camera-L 45°, cool rim back-R; low contrast, 5200K.
TEMPLATE: [FACE]+[STYLE]+{scene=rainy café}{pose=chin-on-hand}{wardrobe=rust knit}{camera=eye-level MCU}; same ref+seed; neg: new face, filter, extra fingers.
JUNO×3: 1 defaults. 2 {scene=dawn roof}{pose=arms crossed}{wardrobe=trench}{camera=low wide}. 3 {scene=library}{pose=reaching}{wardrobe=cream blouse}{camera=over-shoulder}.
PASS/FAIL—regen on any: eyes/mole≠ref; fingers≠5 separate/hand; drift younger/rounder/other; key≠L/rim≠back-R; palette past teal/amber/rust; waxy skin/grain gone.
"""


def main() -> None:
    assert ENTRY.strip(), "entry must be non-empty"
    assert len(ENTRY) <= 1000, f"entry too long: {len(ENTRY)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
