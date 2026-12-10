"""Generate exact SU(3) weight/charge data and a three-panel C57 diagram."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Each row is a classified hadron weight, written as (name, I3, Y).
GROUPS = {
    "Meson octet": [
        ("K+", .5, 1), ("K0", -.5, 1), ("pi+", 1, 0), ("pi0", 0, 0),
        ("pi-", -1, 0), ("eta8", 0, 0), ("Kbar0", .5, -1),
        ("K-", -.5, -1),
    ],
    "Baryon octet": [
        ("p", .5, 1), ("n", -.5, 1), ("Sigma+", 1, 0),
        ("Sigma0", 0, 0), ("Sigma-", -1, 0), ("Lambda", 0, 0),
        ("Xi0", .5, -1), ("Xi-", -.5, -1),
    ],
    "Baryon decuplet": [
        ("Delta++", 1.5, 1), ("Delta+", .5, 1), ("Delta0", -.5, 1),
        ("Delta-", -1.5, 1), ("Sigma*+", 1, 0), ("Sigma*0", 0, 0),
        ("Sigma*-", -1, 0), ("Xi*0", .5, -1), ("Xi*-", -.5, -1),
        ("Omega-", 0, -2),
    ],
}

EXPECTED = {"Meson octet": 8, "Baryon octet": 8, "Baryon decuplet": 10}
rows = []
for group, states in GROUPS.items():
    assert len(states) == EXPECTED[group]
    for name, i3, y in states:
        q = i3 + y / 2
        assert abs(2 * q - round(2 * q)) < 1e-12
        rows.append((group, name, i3, y, q))

csv_path = ROOT / "ch57-weight-data.csv"
with csv_path.open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["multiplet", "state", "I3", "Y", "Q_over_e"])
    writer.writerows(rows)

W, H = 1000, 1120
panels = [("Meson octet", 70, 105, -1.5, 1.5, -1.5, 1.5),
          ("Baryon octet", 70, 445, -1.5, 1.5, -1.5, 1.5),
          ("Baryon decuplet", 70, 785, -2, 2, -2.5, 1.5)]
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         '<rect width="100%" height="100%" fill="#101820"/>',
         '<style>text{font-family:Arial,sans-serif;fill:#f5f1e8}.axis{stroke:#90a4b3;stroke-width:1}.grid{stroke:#334754;stroke-width:1}.point{fill:#ffcc66;stroke:#101820;stroke-width:2}.state{font-size:17px}.title{font-size:22px;font-weight:bold}.small{font-size:14px;fill:#c7d5df}</style>']
for group, left, top, xmin, xmax, ymin, ymax in panels:
    x0, y0 = left + 90, top + 25
    plotw, ploth = 650, 245
    sx = lambda x: x0 + (x - xmin) / (xmax - xmin) * plotw
    sy = lambda y: y0 + (ymax - y) / (ymax - ymin) * ploth
    parts.append(f'<text class="title" x="{left+15}" y="{top}">{group}</text>')
    for yi in range(int(ymin), int(ymax)+1):
        parts.append(f'<line class="grid" x1="{x0}" y1="{sy(yi):.1f}" x2="{x0+plotw}" y2="{sy(yi):.1f}"/>')
        parts.append(f'<text class="small" x="{x0-35}" y="{sy(yi)+5:.1f}">{yi}</text>')
    for xi in [-1.5,-1,-.5,0,.5,1,1.5]:
        if xmin <= xi <= xmax:
            parts.append(f'<line class="grid" x1="{sx(xi):.1f}" y1="{y0}" x2="{sx(xi):.1f}" y2="{y0+ploth}"/>')
            parts.append(f'<text class="small" x="{sx(xi)-9:.1f}" y="{y0+ploth+22}">{xi:g}</text>')
    parts.append(f'<line class="axis" x1="{x0}" y1="{y0+ploth}" x2="{x0+plotw}" y2="{y0+ploth}"/>')
    parts.append(f'<line class="axis" x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0+ploth}"/>')
    parts.append(f'<text class="small" x="{x0+plotw/2-10}" y="{y0+ploth+44}">I3</text>')
    parts.append(f'<text class="small" x="{left+26}" y="{y0+ploth/2}" transform="rotate(-90 {left+26},{y0+ploth/2})">Y</text>')
    for name,i3,y,q in ((r[1],r[2],r[3],r[4]) for r in rows if r[0] == group):
        x,yc=sx(i3),sy(y)
        label=name
        dx,dy=9,-10
        if name == "pi0": dx,dy=9,-11
        if name == "eta8": dx,dy=9,19
        if name == "Sigma0": dx,dy=12,-10
        if name == "Lambda": dx,dy=12,19
        parts.append(f'<circle class="point" cx="{x:.1f}" cy="{yc:.1f}" r="6"/>')
        parts.append(f'<text class="state" x="{x+dx:.1f}" y="{yc+dy:.1f}">{label}</text>')
parts.append('</svg>')
svg_path = ROOT / "ch57-weight-diagrams.svg"
svg_path.write_text("\n".join(parts), encoding="utf-8")

checks = {
    "multiplet_dimensions": {name: len(states) for name, states in GROUPS.items()},
    "charge_is_half_integer": True,
    "octet_weights_share_origin_count": sum(1 for r in rows if r[0] == "Baryon octet" and r[3] == 0),
    "decuplet_row_counts_by_Y": {str(y): sum(1 for r in rows if r[0] == "Baryon decuplet" and r[3] == y) for y in [1,0,-1,-2]},
    "omega_equal_spacing_prediction_MeV": 1535 + (1535 - 1385),
    "observed_candidate_MeV": 1686,
    "quoted_uncertainty_MeV": 12,
    "candidate_minus_prediction_MeV": 1686 - (1535 + (1535 - 1385)),
}
assert checks["omega_equal_spacing_prediction_MeV"] == 1685
assert checks["decuplet_row_counts_by_Y"] == {"1": 4, "0": 3, "-1": 2, "-2": 1}
manifest = {
    "chapter": "C57", "script": "ch57_compute.py", "generator": "Python standard library",
    "inputs": {"multiplet_weights": "explicit rows in the script and CSV", "charge_rule": "Q/e=I3+Y/2"},
    "outputs": ["ch57-weight-data.csv", "ch57-weight-diagrams.svg"],
    "checks": checks,
    "sha256": {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in ["ch57-weight-data.csv", "ch57-weight-diagrams.svg"]},
}
(ROOT / "ch57-figure-manifest.json").write_text(json.dumps(manifest, indent=2)+"\n", encoding="utf-8")
print(json.dumps(manifest, indent=2))
