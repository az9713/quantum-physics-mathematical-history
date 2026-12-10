"""Check the finite-spin orientation and even alignment moments for Co-60 I=5."""
from __future__ import annotations

import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parent
I = 5
M = list(range(-I, I + 1))


def populations(x: float) -> list[float]:
    weights = [math.exp(x * m - abs(x) * I) for m in M]
    total = sum(weights)
    return [w / total for w in weights]


def moments(x: float) -> dict[str, float]:
    p = populations(x)
    mean_m = sum(w * m for m, w in zip(M, p))
    q2 = sum(w * (3 * m**2 - 30) / 45 for m, w in zip(M, p))
    q4 = sum(w * (35 * m**4 - 875 * m**2 + 2520) / 2520 for m, w in zip(M, p))
    return {"P5": mean_m / I, "q2": q2, "q4": q4}


grid = [-8.0, -4.0, -2.0, -1.0, -0.5, 0.0, 0.5, 1.0, 2.0, 4.0, 8.0]
rows = [{"x": x, **moments(x)} for x in grid]
for x in (0.1, 0.5, 1.0, 2.0, 4.0, 8.0):
    pos = moments(x)
    neg = moments(-x)
    assert math.isclose(pos["P5"], -neg["P5"], rel_tol=0, abs_tol=2e-14)
    assert math.isclose(pos["q2"], neg["q2"], rel_tol=0, abs_tol=2e-14)
    assert math.isclose(pos["q4"], neg["q4"], rel_tol=0, abs_tol=2e-14)
assert abs(moments(0.0)["P5"]) < 1e-15
assert abs(moments(0.0)["q2"]) < 1e-15
assert abs(moments(0.0)["q4"]) < 1e-15
assert math.isclose(moments(30.0)["P5"], 1.0, rel_tol=0, abs_tol=2e-12)
assert math.isclose(moments(-30.0)["P5"], -1.0, rel_tol=0, abs_tol=2e-12)
assert math.isclose(moments(30.0)["q2"], 1.0, rel_tol=0, abs_tol=2e-12)
assert math.isclose(moments(30.0)["q4"], 1.0, rel_tol=0, abs_tol=2e-12)

result = {
    "spin": I,
    "population": "p_m(x)=exp(x*m)/sum_{r=-5}^5 exp(x*r)",
    "q2_definition": "<3m^2-30>/45",
    "q4_definition": "<35m^4-875m^2+2520>/2520",
    "symmetry_checks": "P5 odd; q2 and q4 even",
    "limits": "P5(0)=q2(0)=q4(0)=0; as x tends to plus/minus infinity, P5 tends to plus/minus 1 and q2,q4 to 1",
    "grid": rows,
    "scope": "finite-spin identities only; no gamma transition coefficients or apparatus calibration inferred",
}
(ROOT / "ch50-gamma-calibration-check.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
