#!/usr/bin/env python3
"""Print a reusable studio product-photo prompt formula and one filled example."""

import os

# Each line is assembled from locked photography clauses: subject/background,
# camera, lighting, then style. Only the bracketed slots change per product.
FORMULA_CLAUSES = (
    "FORMULA (swap brackets only): “[PRODUCT], [COLOUR/MATERIAL], centred "
    "filling 75% frame height on [SURFACE], seamless [BACKDROP] sweep",
    "100mm, f/11, three-quarter view 20° above centre, focus front "
    "edge/label, 4:5 crop",
    "5500K diffused softbox 45° upper-left, three product-heights away, "
    "white bounce right, soft contact shadow, no detail-hiding glare",
    "true-colour catalogue realism, crisp texture, readable at 200px, "
    "no hands/props/text/watermark.”",
)

EXAMPLE_CLAUSES = (
    "EXAMPLE: “Hair claw clip, glossy tortoiseshell resin, centred filling "
    "75% frame height on matte cream stoneware, seamless warm-white sweep",
    "100mm, f/11, three-quarter view 20° above centre, focus front teeth, "
    "4:5 crop",
    "5500K diffused softbox 45° upper-left, three product-heights away, "
    "white bounce right, soft contact shadow, no detail-hiding glare",
    "true-colour catalogue realism, crisp resin texture, readable at "
    "200px, no hands/props/text/watermark.”",
)


def join_clauses(clauses):
    line = ""
    for clause in clauses:
        if line:
            line += "; " + clause
        else:
            line = clause
    return line


def build_entry():
    lines = []
    for clauses in (FORMULA_CLAUSES, EXAMPLE_CLAUSES):
        lines.append(join_clauses(clauses))
    entry = ""
    for line in lines:
        if entry:
            entry += "\n" + line
        else:
            entry = line
    return entry


def write_entry(entry):
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")


def main():
    entry = build_entry()
    write_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()
