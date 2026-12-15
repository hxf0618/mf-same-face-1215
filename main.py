# Revision: checklist stays pass/fail; "fix the slot, never edit
# the LOCK" is the rule that keeps the face from drifting.
"""One formula, same face: a reusable AI image recipe.

Writes the formula to /output/entry.txt (falls back to ./entry.txt locally).
"""
import os

ENTRY = """ONE FORMULA, SAME FACE — paste the LOCK verbatim; change only [slots].

LOCK: "Maya, 34, oval face, wide-set hazel eyes, straight dark brows, small
bump on nose bridge, full lower lip, mole on left cheek, center-parted black
bob to jaw; matte gouache, ink outlines, palette teal/ochre/cream only, warm
3200K key light upper left, soft rim light right, paper grain."
TEMPLATE: LOCK + "[scene], [pose=standing three-quarter], [wardrobe=ochre
coat], [camera=50mm eye-level], same face, same light, no extra people."

Same Maya, LOCK unchanged:
1. Rainy Lisbon tram stop, umbrella up, glancing back over her shoulder.
2. Night-market stall, laughing, paper cup in hand, steam curling up.
3. Rooftop garden at dawn, kneeling by tomato vines, watering can in hand.

CHECKLIST (any "no" = regenerate): mole left cheek? brows straight, eyes
wide-set, bob at jaw? warm key upper-left, rim right? palette teal/ochre/
cream, gouache grain? hands five fingers? Fix the slot, never edit the LOCK.
"""


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out}")


if __name__ == "__main__":
    main()
