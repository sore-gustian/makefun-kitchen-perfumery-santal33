"""Deterministic emitter for a 100 g Santal 33-inspired DIY EdP formula.

Outputs a single-line, buildable kitchen perfumery recipe with exact gram
weights across top, heart, and base notes, a 1:4 Eau de Parfum dilution ratio,
compounding and maceration timings, a patch-test safety note, and a maturing
tip, writing the text plus a trailing newline to MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

ENTRY_TEXT = (
    "Inspired by Frank Voelkl's 2011 Brooklyn Santal 33 (~$31 DIY vs $335 retail), "
    "this 100.0 g EdP (~118 mL) runs 20% strength (1:4 ratio: 20.0 g concentrate "
    "+ 80.0 g 96% perfumer's ethanol; 10/20/70 pyramid). Top 2.0 g: cardamom EO "
    "1.6 g, bergamot FCF 0.4 g. Heart 4.0 g: papyrus/cypriol EO 1.8 g, orris "
    "concrete 10% 1.4 g, violet leaf abs 10% 0.8 g. Base 14.0 g: Australian "
    "sandalwood EO 5.0 g, Virginia cedarwood EO 3.6 g, Ambroxan 10% 3.6 g, "
    "leather 1.8 g (IBQ 1% 1.0 g + labdanum abs 10% 0.8 g); dilutions in DPG. "
    "Check: 2+4+14=20 g oil; 20+80=100 g. Steps: tare amber glass on 0.01 g "
    "scale; blend base, swirl 60 s; add heart, then top; rest sealed 48 h at "
    "20 C. Pour ethanol in two 40.0 g halves, swirl gently. Macerate dark at "
    "15 C for 28 days (invert weekly), chill 48 h at 2 C, cold-filter through "
    "unbleached paper. Safety: patch-test inner elbow 48 h; stop if redness "
    "appears. Twist: day 10 smells dill-sharp; wait till day 26 and cedar flips "
    "it into dry smoke."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
