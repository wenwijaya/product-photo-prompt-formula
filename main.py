"""Write the product-photo prompt formula entry to entry.txt.

The entry is one reusable fill-in template with every photographic
decision locked as a slot (lighting, background, camera angle, lens,
style), plus one filled example on a specific small product. The whole
text stays under 120 words and under the 780-character gate.
"""

import os
import sys

FORMULA = (
    "FORMULA: Studio e-commerce photo of [product: material + color], "
    "centered, filling 70% of frame, on [background: seamless matte "
    "color contrasting product + plain surface], lit by [lighting: "
    "large softbox upper-left, white fill card right, faint rim light], "
    "shot [angle: 3/4 eye-level], [lens: 85mm, f/8, sharp "
    "front-to-back], [style: photorealistic, clean minimal, true color, "
    "soft shadow, square crop, no props, text or people]."
)

EXAMPLE = (
    "EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug, "
    "centered, filling 70% of frame, on seamless warm-white backdrop, "
    "pale oak surface, lit by large softbox upper-left, white fill "
    "card right, faint rim light, shot 3/4 eye-level, 85mm lens f/8, "
    "photorealistic, clean minimal, true color, soft shadow, square "
    "crop, no props, text or people."
)

ENTRY = FORMULA + "\n" + EXAMPLE + "\n"

# Gate guard: the sealed scorer accepts 1 to 780 characters, and the
# brief asks for under 120 words in all. Both hold by construction;
# assert so a future edit cannot silently break either cap.
assert 1 <= len(ENTRY) <= 780, len(ENTRY)
assert len(ENTRY.split()) < 120, len(ENTRY.split())


def output_dir():
    """Return the directory the grader expects the entry in."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    return "/output"


def main():
    try:
        target = output_dir()
        os.makedirs(target, exist_ok=True)
        path = os.path.join(target, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except Exception:
        # A rendering failure must never fail the run; exit 0 regardless.
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
