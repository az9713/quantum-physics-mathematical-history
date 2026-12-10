#!/usr/bin/env python3
"""Generate an exact one-family Pati–Salam charge table and SVG.

The inputs are representation labels and exact rational generator eigenvalues.
No experimental data are used.  The output checks the charge embedding
Q = T3L + T3R + (B-L)/2 for each component.
"""
from __future__ import annotations

import csv
import json
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "research" / "ch71-fermion-charges.csv"
SVG = ROOT / "figures" / "ch71-fermion-charges.svg"
CHECK = ROOT / "research" / "ch71-computation.json"

COLORS = ["r", "g", "b"]
BL = [Fraction(1, 3)] * 3 + [Fraction(-1, 1)]
UP = [f"u_{c}" for c in COLORS] + [r"\nu"]
DOWN = [f"d_{c}" for c in COLORS] + ["e"]

def frac(x: Fraction) -> str:
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"

rows: list[dict[str, str]] = []
for chirality in ("L", "R"):
    for component, t in (("upper", Fraction(1, 2)), ("lower", Fraction(-1, 2))):
        for i, (field, bminusl) in enumerate(zip(UP if component == "upper" else DOWN, BL)):
            t3l = t if chirality == "L" else Fraction(0)
            t3r = t if chirality == "R" else Fraction(0)
            q = t3l + t3r + bminusl / 2
            rows.append({
                "chirality": chirality,
                "component": component,
                "field": field,
                "B_minus_L": frac(bminusl),
                "T3L": frac(t3l),
                "T3R": frac(t3r),
                "Q": frac(q),
                "SU4_index": str(i),
            })

expected = {
    ("L", "u_r"): "2/3", ("L", "d_r"): "-1/3",
    ("L", r"\nu"): "0", ("L", "e"): "-1",
    ("R", "u_r"): "2/3", ("R", "d_r"): "-1/3",
    ("R", r"\nu"): "0", ("R", "e"): "-1",
}
observed = {(r["chirality"], r["field"]): r["Q"] for r in rows if r["field"] in {"u_r", "d_r", r"\nu", "e"}}
assert observed == expected, (observed, expected)
assert len(rows) == 16

CSV.parent.mkdir(parents=True, exist_ok=True)
SVG.parent.mkdir(parents=True, exist_ok=True)
with CSV.open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)

def svg_text(x: int, y: int, s: str, size: int = 22, weight: str = "400", fill: str = "#e8edf3") -> str:
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}">{s}</text>'

parts = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="590" viewBox="0 0 1080 590" role="img" aria-labelledby="title desc">',
    '<title id="title">One-family Pati–Salam fermion charge embedding</title>',
    '<desc id="desc">Left- and right-handed weak doublets each carry a four-component SU(4) index: three quark colors and one lepton. Every electric charge is calculated from T3L plus T3R plus half B minus L.</desc>',
    '<rect width="1080" height="590" rx="18" fill="#111821"/>',
    svg_text(36, 48, 'One family: SU(4) index × weak doublet', 29, "700"),
    svg_text(36, 82, 'Columns have B−L = (1/3, 1/3, 1/3, −1); each cell shows field and Q.', 18),
]

for panel, (chirality, x0, tname) in enumerate((("L", 36, "T3L"), ("R", 552, "T3R"))):
    parts.append(f'<rect x="{x0}" y="112" width="492" height="420" rx="14" fill="#182331" stroke="#455466"/>')
    parts.append(svg_text(x0 + 22, 151, f'Ψ{chirality}  ~  (4,2,1)' if chirality == "L" else 'ΨR  ~  (4,1,2)', 24, "700", "#f6c85f"))
    for j, label in enumerate(("r", "g", "b", "L")):
        cx = x0 + 128 + j * 88 + 39
        parts.append(f'<text x="{cx}" y="190" text-anchor="middle" font-size="18" font-weight="700" fill="#a9c8e8">{label}</text>')
    for i, (component, tval, fieldlist) in enumerate((("upper", "+1/2", UP), ("lower", "−1/2", DOWN))):
        y = 214 + i * 132
        parts.append(svg_text(x0 + 18, y + 34, f'{tname}={tval}', 17, "400", "#aeb8c5"))
        data = [r for r in rows if r["chirality"] == chirality and r["component"] == component]
        for j, row in enumerate(data):
            xx = x0 + 128 + j * 88
            parts.append(f'<rect x="{xx}" y="{y}" width="78" height="92" rx="9" fill="#25374a"/>')
            name = row["field"].replace("\\nu", "ν")
            qval = row["Q"].replace("-", "−")
            parts.append(svg_text(xx + 10, y + 36, name, 18, "700"))
            parts.append(svg_text(xx + 10, y + 68, f'Q={qval}', 16, "400", "#8fe0c1"))
    parts.append(svg_text(x0 + 20, 500, 'Q = T3L + T3R + (B-L)/2', 17, "400", "#d7dde5"))

parts += [
    svg_text(36, 566, 'Exact rational calculation from the declared generators; no fitted data or scale assumption.', 16, "400", "#aeb8c5"),
    '</svg>',
]
SVG.write_text("\n".join(parts) + "\n", encoding="utf-8")

result = {
    "model": "one family, direct-product Lie algebra su(4)C + su(2)L + su(2)R",
    "charge_rule": "Q=T3L+T3R+(B-L)/2",
    "rows": len(rows),
    "checks": {
        "all_16_component_charges_exact": True,
        "up_quark_charge": observed[("L", "u_r")],
        "down_quark_charge": observed[("L", "d_r")],
        "neutrino_charge": observed[("L", r"\nu")],
        "charged_lepton_charge": observed[("L", "e")],
        "right_charges_match_left": all(
            observed[("R", f)] == observed[("L", f)]
            for f in ("u_r", "d_r", r"\nu", "e")
        ),
    },
    "coupling_matching_example": {
        "assumption": "g4=gL=gR at a common matching scale; canonical kinetic terms",
        "gY_squared_over_g_squared": "3/5",
        "sin_squared_thetaW": "3/8",
        "status": "conditional tree-level consequence, not generic low-energy prediction",
    },
    "files": {"csv": CSV.relative_to(ROOT).as_posix(), "svg": SVG.relative_to(ROOT).as_posix()},
}
CHECK.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2, ensure_ascii=False))
