#!/usr/bin/env python3
"""Exact dimension, multiplicity and mass-pattern checks for C57-S01."""
from __future__ import annotations

from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent


def rank(matrix):
    a = [[F(x) for x in row] for row in matrix]
    if not a:
        return 0
    rows, cols = len(a), len(a[0])
    pivot = 0
    for col in range(cols):
        found = next((r for r in range(pivot, rows) if a[r][col]), None)
        if found is None:
            continue
        a[pivot], a[found] = a[found], a[pivot]
        scale = a[pivot][col]
        a[pivot] = [v / scale for v in a[pivot]]
        for r in range(rows):
            if r != pivot and a[r][col]:
                k = a[r][col]
                a[r] = [x - k * y for x, y in zip(a[r], a[pivot])]
        pivot += 1
        if pivot == rows:
            break
    return pivot


def dot(a, b):
    return sum((F(x) * F(y) for x, y in zip(a, b)), F(0))


def dim_su3(p, q):
    return (p + 1) * (q + 1) * (p + q + 2) // 2


# Product decompositions used in the Wigner-Eckart count.
octet_end = {"1": 1, "8_s": 8, "8_a": 8,
             "10": 10, "10bar": 10, "27": 27}
decuplet_end = {"1": 1, "8": 8, "27": 27, "64": 64}
assert sum(octet_end.values()) == 8 * 8 == 64
assert sum(decuplet_end.values()) == 10 * 10 == 100
assert 1 + 8 + 27 == 36  # Sym^2(8)
assert 8 + 10 + 10 == 28  # Lambda^2(8)
assert dim_su3(1, 1) == 8
assert dim_su3(2, 2) == 27
assert dim_su3(3, 3) == 64
assert dim_su3(3, 0) == dim_su3(0, 3) == 10
assert sum(dim_su3(p, p) for p in range(4)) == 100

# Each octet-spurion coupling is one copy of 8 in End(R).
octet_multiplicity = sum(name.startswith("8") for name in octet_end)
decuplet_multiplicity = sum(name == "8" for name in decuplet_end)
assert octet_multiplicity == 2
assert decuplet_multiplicity == 1

# A symmetric Q tensor has source irreps 1 + 8_s + 27.
em_octet_reduced_count = 1 + octet_multiplicity + 1
em_decuplet_reduced_count = 1 + decuplet_multiplicity + 1
assert em_octet_reduced_count == 4
assert em_decuplet_reduced_count == 3

# Strong, isoscalar, first-order baryon-octet mass pattern.
octet_rows = [
    [1, 1, F(1, 2)],     # N: Y=1, I=1/2
    [1, 0, 0],            # Lambda: Y=0, I=0
    [1, 0, 2],            # Sigma: Y=0, I=1
    [1, -1, F(1, 2)],    # Xi: Y=-1, I=1/2
]
octet_relation = [2, -3, -1, 2]
assert rank(octet_rows) == 3
# The direct D/F action has normalized columns 2(C-1) and Y.
d8_scaled = [int(2 * (row[2] - 1)) for row in octet_rows]
f8_normalized = [row[1] for row in octet_rows]
assert d8_scaled == [-1, -2, 2, -1]
assert f8_normalized == [1, 0, 0, -1]
assert dot(octet_relation, [row[0] for row in octet_rows]) == 0
assert dot(octet_relation, [row[1] for row in octet_rows]) == 0
assert dot(octet_relation, [row[2] for row in octet_rows]) == 0

# Decuplet centroid pattern and the two independent equal-spacing relations.
decuplet_rows = [[1, y] for y in (1, 0, -1, -2)]
decuplet_relations = [[1, -2, 1, 0], [0, 1, -2, 1]]
assert rank(decuplet_rows) == 2
assert rank(decuplet_relations) == 2
for rel in decuplet_relations:
    assert dot(rel, [row[0] for row in decuplet_rows]) == 0
    assert dot(rel, [row[1] for row in decuplet_rows]) == 0

# Conditional symmetric pseudoscalar-octet mass-squared pattern.
meson_rows = [[1, 2], [1, F(1, 2)], [1, 0]]  # pi, K, eta_8
meson_relation = [1, -4, 3]                   # pi - 4 K + 3 eta_8
assert rank(meson_rows) == 2
assert all(dot(meson_relation, [row[j] for row in meson_rows]) == 0
           for j in range(2))

# Isovector X3=diag(1,-1,0) with independent D and F coefficients.
# Values are shifts per unit coefficient: p,n,Sigma+,Sigma-,Xi0,Xi-.
strong_x3_D = [1, -1, 0, 0, -1, 1]
strong_x3_F = [1, -1, 2, -2, 1, -1]
cg = [1, -1, -1, 1, 1, -1]
assert dot(cg, strong_x3_D) == 0
assert dot(cg, strong_x3_F) == 0

# U-spin pairs p~Sigma+, n~Xi0, Sigma-~Xi- imply the same EM identity.
u_spin_basis = [
    [1, 0, 1, 0, 0, 0],  # equal shift on p and Sigma+
    [0, 1, 0, 0, 1, 0],  # equal shift on n and Xi0
    [0, 0, 0, 1, 0, 1],  # equal shift on Sigma- and Xi-
]
assert all(dot(cg, pair) == 0 for pair in u_spin_basis)

# Trace-free tensor kernel dimensions and contraction recursion.
def choose2(n):
    return n * (n + 1) // 2


trace_free_dims = {}
for n in range(4):
    d = choose2(n + 1) ** 2 - choose2(n) ** 2
    assert d == (n + 1) ** 3
    trace_free_dims[str(n)] = d


def rectangle(title, x, y, w, label, detail, highlight=False):
    fill = "#184e63" if highlight else "#202d39"
    stroke = "#61c7d8" if highlight else "#69879b"
    return (f'<rect x="{x}" y="{y}" width="{w}" height="86" rx="8" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
            f'<text x="{x + w/2}" y="{y + 30}" text-anchor="middle" '
            f'class="irrep">{label}</text>'
            f'<text x="{x + w/2}" y="{y + 59}" text-anchor="middle" '
            f'class="count">{detail}</text>')


def panel(x, y, title, subtitle, rects, footer):
    parts = [f'<text x="{x}" y="{y}" class="title">{title}</text>',
             f'<text x="{x}" y="{y+28}" class="sub">{subtitle}</text>']
    cur = x
    for label, detail, width, highlight in rects:
        parts.append(rectangle(title, cur, y + 48, width, label, detail,
                               highlight))
        cur += width + 8
    parts.append(f'<text x="{x}" y="{y+165}" class="foot">{footer}</text>')
    return "\n".join(parts)


def svg(stacked=False):
    if stacked:
        width, height = 700, 520
        left = panel(28, 46, "Octet states", "End(8): dimension 64", [
            ("1", "1 dim", 68, False), ("8s", "1 copy", 92, True),
            ("8a", "1 copy", 92, True), ("10 + 10bar", "20 dims", 174, False),
            ("27", "27 dims", 84, False)],
            "The two octets give two independent reduced matrix elements.")
        right = panel(28, 278, "Decuplet states", "End(10): dimension 100", [
            ("1", "1 dim", 68, False), ("8", "1 copy", 92, True),
            ("27", "27 dims", 92, False), ("64", "64 dims", 92, False)],
            "The single octet gives one reduced matrix element.")
        return width, height, left + "\n" + right
    width, height = 1160, 310
    left = panel(34, 62, "Octet states", "End(8): dimension 64", [
        ("1", "1 dim", 62, False), ("8s", "1 copy", 84, True),
        ("8a", "1 copy", 84, True), ("10 + 10bar", "20 dims", 172, False),
        ("27", "27 dims", 74, False)],
        "Two octets: two independent reduced matrix elements.")
    right = panel(650, 62, "Decuplet states", "End(10): dimension 100", [
        ("1", "1 dim", 62, False), ("8", "1 copy", 84, True),
        ("27", "27 dims", 84, False), ("64", "64 dims", 84, False)],
        "One octet: one reduced matrix element.")
    return width, height, left + "\n" + right


def build_svg(path, stacked=False):
    width, height, body = svg(stacked)
    content = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">Octet-operator multiplicities</title>
<desc id="desc">Decompositions of endomorphism spaces show two octets on the octet and one on the decuplet.</desc>
<style>text{{font-family:Arial,sans-serif;fill:#edf4fa}}.title{{font-size:22px;font-weight:700}}.sub{{font-size:15px;fill:#c7d5df}}.irrep{{font-size:17px;font-weight:700}}.count{{font-size:12px;fill:#d5e0e8}}.foot{{font-size:15px;fill:#b7dbea}}</style>
<rect width="100%" height="100%" rx="12" fill="#101720"/>
{body}
</svg>'''
    path.write_text(content, encoding="utf-8")


build_svg(OUT / "ch57-s01-operator-counts.svg")
build_svg(OUT / "ch57-s01-operator-counts-mobile.svg", stacked=True)
result = {
    "decomposition_dimensions": {
        "End_octet": sum(octet_end.values()),
        "End_decuplet": sum(decuplet_end.values()),
        "trace_free_H00_H11_H22_H33": trace_free_dims,
    },
    "first_order_octet_reduced_elements": {
        "octet": octet_multiplicity,
        "decuplet": decuplet_multiplicity,
        "singlet_diagonal": 0,
        "singlet_octet_mixing": 1,
    },
    "electromagnetic_reduced_element_counts": {
        "octet": em_octet_reduced_count,
        "decuplet": em_decuplet_reduced_count,
        "source_irreps": ["1", "8_s", "27"],
    },
    "mass_pattern_ranks": {
        "baryon_octet": rank(octet_rows),
        "decuplet": rank(decuplet_rows),
        "pseudoscalar_octet_mass_squared": rank(meson_rows),
    },
    "octet_covariant_patterns": {
        "D_X8_scaled_by_sqrt3": d8_scaled,
        "F_X8_scaled_by_sqrt3": f8_normalized,
    },
    "symmetric_exterior_octet_dimensions": {"symmetric": 36, "exterior": 28},
    "relations": {
        "baryon_GMO_coefficients_N_Lambda_Sigma_Xi": octet_relation,
        "decuplet_second_differences": decuplet_relations,
        "meson_mass_squared_coefficients_pi_K_eta8": meson_relation,
        "Coleman_Glashow_combination_coefficients": cg,
    },
    "precision": "exact rational arithmetic",
}
for name in ("ch57-s01-operator-counts.svg", "ch57-s01-operator-counts-mobile.svg"):
    result[name + "_sha256"] = hashlib.sha256((OUT / name).read_bytes()).hexdigest()
(OUT / "ch57-s01-computation.json").write_text(
    json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
