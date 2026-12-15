import os

ENTRY = """SAME FACE: MARA
A verbatim: Mara: L-brow crescent scar, right-part black chin-bob, amber-L/grey-green-R eyes, 7-freckle nose arc, R-lip mole.
LOCK: matte gouache, dry-brush grain, flat shadows; slate/teal/ochre/rust/bone only, no gloss/photo; warm 3200K key left 45°, teal rim right.
A+LOCK+[SCENE:dawn pier]+[POSE:¾ view, gaze to lens]+[WARDROBE:rust oilskin, bone scarf]; swap slots only, face ⅓ frame.
1) Mara: L-brow crescent scar, right-part black chin-bob, amber-L/grey-green-R eyes, 7-freckle nose arc, R-lip mole; dawn pier, oilskin.
2) Mara: L-brow crescent scar, right-part black chin-bob, amber-L/grey-green-R eyes, 7-freckle nose arc, R-lip mole; teal cabin, scarf.
3) Mara: L-brow crescent scar, right-part black chin-bob, amber-L/grey-green-R eyes, 7-freckle nose arc, R-lip mole; dusk market, shawl.
CHECK fail=rerun, 1 slot: 1 scar/eyes/7 freckles/mole exact? flip=drift. 2 grain+flat, gloss=fail. 3 warm-left/teal-rim-right? reversed=mismatch. 4 five hues only? new=creep."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
