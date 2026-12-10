"""Exact finite checks supplementing the analytic C70-S02 proofs."""
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import json

BOOK = Path(__file__).resolve().parents[1]
OUT = BOOK / "research" / "ch70-s02-check.json"

# The two coordinate families in the proof, represented exactly.
e8_integer = []
for i, j in combinations(range(8), 2):
    for si, sj in product((-1, 1), repeat=2):
        v = [0] * 8
        v[i], v[j] = si, sj
        e8_integer.append(tuple(Fraction(x) for x in v))
e8_half = []
for signs in product((-1, 1), repeat=8):
    if sum(s < 0 for s in signs) % 2 == 0:
        e8_half.append(tuple(Fraction(s, 2) for s in signs))
e8 = set(e8_integer + e8_half)

d16 = set()
for i, j in combinations(range(16), 2):
    for si, sj in product((-1, 1), repeat=2):
        v = [0] * 16
        v[i], v[j] = si, sj
        d16.add(tuple(Fraction(x) for x in v))

def dot(x, y):
    return sum(a * b for a, b in zip(x, y))

def reflect(alpha, beta):
    # All displayed roots have alpha^2=2.
    k = dot(alpha, beta)
    return tuple(b - k * a for a, b in zip(beta, alpha))

assert len(e8_integer) == 112
assert len(e8_half) == 128
assert len(e8) == 240
assert all(dot(x, x) == 2 for x in e8)
assert all(reflect(a, b) in e8 for a in e8 for b in e8)
assert len(d16) == 480
assert all(dot(x, x) == 2 for x in d16)
assert all(reflect(a, b) in d16 for a in d16 for b in d16)

# D16 discriminant representatives: zero, vector, and two spinor classes.
classes = {
    "zero": tuple(Fraction(0) for _ in range(16)),
    "vector": tuple([Fraction(1)] + [Fraction(0)] * 15),
    "spinor_s": tuple(Fraction(1, 2) for _ in range(16)),
    "spinor_c": tuple([Fraction(1, 2)] * 15 + [Fraction(-1, 2)]),
}
q_mod_2 = {name: str(dot(v, v) % 2) for name, v in classes.items()}
assert q_mod_2 == {"zero": "0", "vector": "1", "spinor_s": "0", "spinor_c": "0"}
assert len(classes) == 4

record = {
    "purpose": "Exact finite cross-checks; analytic completeness proof is in ch70-s02-proof-notes.md.",
    "arithmetic": "fractions.Fraction only",
    "E8_integer_roots": len(e8_integer),
    "E8_half_roots": len(e8_half),
    "E8_total_roots": len(e8),
    "D16_roots": len(d16),
    "D16_discriminant_order": len(classes),
    "D16_q_mod_2": q_mod_2,
    "candidate_rank16_root_totals": {"E8_plus_E8": 2 * len(e8), "D16_plus": len(d16)},
    "weight_one_current_count": {"Cartan": 16, "root": len(d16), "total": 16 + len(d16)},
    "reflection_closure": {"E8": "all 240^2 ordered root pairs", "D16": "all 480^2 ordered root pairs"},
}
assert record["candidate_rank16_root_totals"] == {"E8_plus_E8": 480, "D16_plus": 480}
assert record["weight_one_current_count"]["total"] == 496
OUT.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
print(json.dumps(record, indent=2))
