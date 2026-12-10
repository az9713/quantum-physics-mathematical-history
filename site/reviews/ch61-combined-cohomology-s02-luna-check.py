"""Independent exact checks for the bounded C61 combined cohomology note.

Reads only the preserved 14-file freeze and its explicitly hashed field-basis
inputs.  It does not regenerate or overwrite author certificates.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
FREEZE = ROOT / "book/research/ch61-combined-terra-freeze-ca40-v2"
freeze = json.loads((FREEZE / "freeze-manifest.json").read_text(encoding="utf-8"))
assert len(freeze["files"]) == 14
frozen_hashes = {}
for entry in freeze["files"]:
    raw = (FREEZE / entry["snapshot"]).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == entry["sha256"], entry["snapshot"]
    frozen_hashes[entry["snapshot"]] = digest

source_map = json.loads((FREEZE / "ch61-antifield-s-map-luna-certificate.json").read_text(encoding="utf-8"))
source_basis = json.loads((FREEZE / "ch61-antifield-basis-luna-certificate.json").read_text(encoding="utf-8"))
connecting = json.loads((FREEZE / "ch61-terra-source-connecting-map-certificate.json").read_text(encoding="utf-8"))
quotient = json.loads((FREEZE / "ch61-terra-source-quotient-preliminary-certificate.json").read_text(encoding="utf-8"))

M = [sp.Matrix(source_map["s_maps_source_component_coordinates"][str(g)]["matrix"]) for g in (-1, 0, 1)]
D = {x["ghost_number"]: sp.Matrix(x["divergence_matrix"])
     for x in source_basis["current_divergence_maps"] if x["current_count"]}
assert [m.rank() for m in M] == [2, 6, 1]
assert [D[g].rank() for g in (0, 1)] == [1, 1]
assert M[1] * M[0] == sp.zeros(7, 6)
assert M[2] * M[1] == sp.zeros(6, 8)
assert M[2] * D[1] == sp.zeros(6, 1)
assert (D[1].row_join(M[1] * D[0])).rank() == D[1].rank()

# Relative source H^0 and H^1: every cocycle's density component is in the
# image of the exact denominator map. Check dimensions and explicit spans.
N0 = sp.Matrix(quotient["gh0_relative_kernel_basis"])
E0 = M[0].row_join(D[0])
assert N0.shape == (9, 3) and N0.rank() == 3
assert E0.rank() == 3
assert E0.row_join(N0[:8, :]).rank() == E0.rank()
Z0 = sp.Matrix(quotient["gh0_primitive_coordinates"])
P0 = E0[:, quotient["gh0_denominator_pivots"]]
assert Z0.shape == (P0.cols, N0.cols) and P0 * Z0 == N0[:8, :]
N1 = sp.Matrix(quotient["gh1_relative_kernel_basis"])
E1 = M[1].row_join(D[1])
assert N1.shape == (7, 6) and N1.rank() == 6
assert E1.rank() == 6
assert E1.row_join(N1).rank() == E1.rank()
Z1 = sp.Matrix(quotient["gh1_primitive_coordinates"])
P1 = E1[:, quotient["gh1_denominator_pivots"]]
assert Z1.shape == (P1.cols, N1.cols) and P1 * Z1 == N1

# The gh=-1 connecting representatives solve the full density-plus-current
# kernel equation. The source current is absent from each kernel vector.
Krel = sp.Matrix(connecting["source_ghost_minus1_relative_kernel_with_current"])
assert Krel.shape == (7, 4) and Krel.rank() == 4
assert Krel[6:, :] == sp.zeros(1, 4)
assert M[0] * Krel[:6, :] + D[0] * Krel[6:, :] == sp.zeros(8, 4)

# Independent reading of the exact field/current reconstruction: the first
# three source-pairing images are current columns only; the fourth has the
# unit kinetic coefficient and the stated scalar-potential terms.
lam = sp.Symbol("lambda")
Ucoords = sp.Matrix([[sp.sympify(str(x).replace("lambda", "lam"), locals={"lam": lam})
                      for x in row]
                     for row in connecting["kinetic_quartic_mass_current_coordinates"]])
assert Ucoords.shape == (15, 4)
assert Ucoords[:3, :3] == sp.zeros(3, 3)
assert Ucoords[:3, 3] == sp.Matrix([1, -lam, lam])
assert sum(x != 0 for x in Ucoords[3:, 3]) > 0  # nonzero divergence part remains
assert connecting["field_plus_divergence_exact_residual_zero"]
assert connecting["relative_field_class_image_rank_over_Q_lambda"] == 1

# All live inputs used by the connecting certificate still match its recorded
# hashes. The frozen scripts themselves are not executed because they write
# adjacent author certificates.
live_input_hashes = {}
for path, expected in connecting["field_input_sha256"].items():
    actual = hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
    assert actual == expected, path
    live_input_hashes[path] = actual

out = {
    "result": "PASS",
    "freeze_manifest_sha256": hashlib.sha256((FREEZE / "freeze-manifest.json").read_bytes()).hexdigest(),
    "frozen_file_count": len(frozen_hashes),
    "source_gamma_ranks": [m.rank() for m in M],
    "source_divergence_ranks": [D[g].rank() for g in (0, 1)],
    "source_relative_H0_kernel_and_image_rank": [N0.rank(), E0.rank()],
    "source_relative_H1_kernel_and_image_rank": [N1.rank(), E1.rank()],
    "connecting_kernel_dimension": Krel.rank(),
    "connecting_current_coordinates_zero": True,
    "connecting_field_relation_coordinates": [str(x) for x in Ucoords[:3, 3]],
    "other_three_connecting_images_are_divergences": True,
    "relative_connecting_image_rank": connecting["relative_field_class_image_rank_over_Q_lambda"],
    "live_connecting_inputs_verified": len(live_input_hashes),
}
target = ROOT / "book/reviews/ch61-combined-cohomology-s02-luna-check-results.json"
target.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
print(json.dumps(out, indent=2))
