"""Reproduce the model-independent contrast inversion in the C50 apparatus note."""
from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def contrast_from_ratio(ratio: float) -> float:
    if not math.isfinite(ratio) or ratio <= 0:
        raise ValueError("the coincidence ratio must be finite and positive")
    return (ratio - 1.0) / (ratio + 1.0)


def ratio_from_contrast(contrast: float) -> float:
    if not math.isfinite(contrast) or not -1.0 < contrast < 1.0:
        raise ValueError("a finite positive-rate contrast must lie strictly between -1 and 1")
    return (1.0 + contrast) / (1.0 - contrast)


geometry_prediction = 2.00
measured_central_ratio = 2.04
geometry_contrast = contrast_from_ratio(geometry_prediction)
measured_central_contrast = contrast_from_ratio(measured_central_ratio)
equal_arm_mu = math.sqrt(geometry_contrast)
point_mu_82 = 0.69175839
point_ratio_82 = ratio_from_contrast(point_mu_82**2)

# Two distinct angular marginals with the same first cosine moment. Here
# varphi=2 Delta and the constant two-arm analyzing-power product is 2/5.
g11_first_moment = Fraction(11, 12)
mixture_weight = Fraction(10, 11)
mu_product = Fraction(2, 5)
angular_first_moment = mixture_weight * g11_first_moment
f1_density_floor = Fraction(1, 22)  # in units of 1/pi
f2_density_floor = Fraction(1, 22) - Fraction(1, 44)
constructed_contrast = mu_product * angular_first_moment
constructed_ratio = ratio_from_contrast(float(constructed_contrast))

assert math.isclose(geometry_contrast, 1.0 / 3.0, rel_tol=0, abs_tol=1e-15)
assert math.isclose(ratio_from_contrast(geometry_contrast), geometry_prediction, rel_tol=0, abs_tol=1e-14)
assert math.isclose(equal_arm_mu, 0.5773502691896257, rel_tol=0, abs_tol=1e-15)
assert math.isclose(point_ratio_82, 2.83530929, rel_tol=0, abs_tol=2e-8)
assert f1_density_floor > 0 and f2_density_floor > 0
assert angular_first_moment == Fraction(5, 6)
assert constructed_contrast == Fraction(1, 3)
assert math.isclose(constructed_ratio, 2.0, rel_tol=0, abs_tol=1e-14)

result = {
    "model": "symmetric acceptance: C_parallel=A-B, C_perp=A+B",
    "source_geometry_ratio": geometry_prediction,
    "inferred_B_over_A": geometry_contrast,
    "measured_central_ratio": measured_central_ratio,
    "measured_central_B_over_A": measured_central_contrast,
    "equal_arm_effective_mu_if_factorized": equal_arm_mu,
    "point_model_mu_at_82_deg": point_mu_82,
    "point_model_ideal_ratio_at_82_deg": point_ratio_82,
    "nonidentifiability_example": {
        "variable": "varphi=2 Delta modulo 2 pi",
        "mu1_mu2": str(mu_product),
        "g11": "(1+cos(varphi))^11/(2 pi c11)",
        "c11": str(Fraction(math.comb(22, 11), 2**11)),
        "density_1": "1/(22 pi) + (10/11) g11",
        "density_2": "density_1 + cos(2 varphi)/(44 pi)",
        "strict_positive_density_lower_bounds": ["1/(22 pi)", "1/(44 pi)"],
        "both_mean_cos_varphi": str(angular_first_moment),
        "both_B_over_A": str(constructed_contrast),
        "both_R": constructed_ratio,
    },
    "status": "contrast inversion verified; no finite-geometry fit performed",
}
(ROOT / "ch50-apparatus-check.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
