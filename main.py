import os

ENTRY = """ONE FORMULA, SAME FACE: paste locks verbatim; edit {slots}. New character: swap FACE only.
FACE Mei28: oval square jaw; wide-set almond brown eyes (1-width gap), L lid fold; straight low brows; narrow straight nose, round tip; thin-upper/full-lower lips; olive skin, pores, mole under L eye; black centre-part, straight hairline.
STYLE+LIGHT: 85mm editorial; teal shadow/amber skin, muted-red accent; fine grain, unsmoothed; key soft camera-L45°, cool rim back-R; low contrast, 5200K.
TEMPLATE: [FACE]+[STYLE]+{scene=rainy café}{pose=chin-on-hand}{wardrobe=rust knit}{camera=eye-level MCU}; same seed+ref; neg:new face,filter,extra fingers.
MEI×3: 1=default. 2 {scene=dawn roof}{pose=arms crossed}{wardrobe=trench}{camera=low wide}. 3 {scene=library}{pose=reaching}{wardrobe=cream top}{camera=over-shoulder}. Same mole/spacing/palette/key-L.
CHECK, regen if: eye shape/spacing+mole≠ref; fingers≠5 unmerged/hand; likeness drift; key not L/rim not back-R; palette creep; waxy texture/no grain.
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
