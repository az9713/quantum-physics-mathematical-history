"""Check the Bose dipole-core actions and draw their turning-point domains."""

from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "ch07-s01-figure-data.json"
SVG = ROOT / "figures" / "ch07-s01-turning-points.svg"

mp.mp.dps = 50


def angular_roots(c1: mp.mpf, c2: mp.mpf, dipole: mp.mpf):
    u = mp.sqrt(1 - c1**2 / c2)
    poly = lambda x: (c2 - dipole * x) * (1 - x**2) - c1**2
    left = mp.findroot(poly, (-u - mp.mpf("0.02"), -u + mp.mpf("0.02")))
    right = mp.findroot(poly, (u - mp.mpf("0.02"), u + mp.mpf("0.02")))
    outer = mp.findroot(poly, (c2 / dipole, c2 / dipole + 1))
    return left, right, outer


def angular_quadrature(c1: mp.mpf, c2: mp.mpf, dipole: mp.mpf):
    left, right, _ = angular_roots(c1, c2, dipole)
    width = right - left
    poly = lambda x: (c2 - dipole * x) * (1 - x**2) - c1**2

    def integrand(u):
        sine, cosine = mp.sin(u), mp.cos(u)
        x = left + width * sine**2
        return mp.sqrt(poly(x)) * 2 * width * sine * cosine / (1 - x**2)

    return mp.quad(integrand, [0, mp.pi / 2])


def angular_elliptic(c1: mp.mpf, c2: mp.mpf, dipole: mp.mpf):
    left, right, outer = angular_roots(c1, c2, dipole)
    width = right - left
    modulus = width / (outer - left)
    scale = 2 / mp.sqrt(dipole * (outer - left))
    first = mp.ellipk(modulus)
    second = mp.ellipe(modulus)
    third_plus = mp.ellippi(width / (1 - left), modulus)
    third_minus = mp.ellippi(-width / (1 + left), modulus)
    f0 = scale * first
    fx = scale * (left * first + width * (first - second) / modulus)
    fp = scale * third_plus / (1 - left)
    fm = scale * third_minus / (1 + left)
    action_half = c2 * f0 - dipole * fx - c1**2 * (fp + fm) / 2
    return action_half


def radial_roots(c2: mp.mpf, energy_twice: mp.mpf):
    disc = 1 - energy_twice * c2
    return (1 - mp.sqrt(disc)) / energy_twice, (1 + mp.sqrt(disc)) / energy_twice


def radial_action(c2: mp.mpf, energy_twice: mp.mpf):
    # Units are normalized to m=e^2=1, so Q=-W r^2+2r-c2.
    lower, upper = radial_roots(c2, energy_twice)
    poly = lambda r: -energy_twice * r**2 + 2 * r - c2
    width = upper - lower

    def integrand(u):
        sine, cosine = mp.sin(u), mp.cos(u)
        r = lower + width * sine**2
        dr = 2 * width * sine * cosine
        return 2 * mp.sqrt(poly(r)) * dr / r

    return mp.quad(integrand, [0, mp.pi / 2])


def svg_figure(rho: float, eta: float, radial_lambda: float,
               angular_roots_float, radial_roots_float) -> str:
    width, height = 960, 460
    panels = [(70, 92, 370, 270), (520, 92, 370, 270)]
    xmin, xmax = -1.0, 1.0
    x_left, x_right = angular_roots_float[:2]
    r_left, r_right = radial_roots_float

    def y_angular(x):
        return (1 - eta * x) * (1 - x * x) - rho * rho

    def y_radial(r):
        return -r * r + 2 * r - radial_lambda

    def polyline(points):
        return " ".join(f"{x:.2f},{y:.2f}" for x, y in points)

    left_panel, right_panel = panels
    lx, ly, pw, ph = left_panel
    rx, ry, _, _ = right_panel
    angular_points = []
    for index in range(401):
        x = xmin + (xmax - xmin) * index / 400
        y = y_angular(x)
        sx = lx + pw * (x + 1) / 2
        sy = ly + ph * (1 - (y + 0.5) / 1.2)
        angular_points.append((sx, sy))
    radial_points = []
    for index in range(401):
        r = 2.0 * index / 400
        y = y_radial(r)
        sx = rx + pw * r / 2
        sy = ry + ph * (1 - (y + 0.5) / 1.2)
        radial_points.append((sx, sy))

    angular_band_x0 = lx + pw * (x_left + 1) / 2
    angular_band_x1 = lx + pw * (x_right + 1) / 2
    radial_band_x0 = rx + pw * r_left / 2
    radial_band_x1 = rx + pw * r_right / 2
    angular_zero_y = ly + ph * (1 - (0 + 0.5) / 1.2)
    radial_zero_y = angular_zero_y
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">Allowed angular and radial intervals in the dipole-core model</title>
<desc id="desc">Dimensionless polar and radial momentum polynomials with their turning points.</desc>
<style>text{{font-family:Georgia,serif;fill:#e9e4d4}}.axis{{stroke:#8995a5;stroke-width:1}}.curve{{fill:none;stroke:#81d4c6;stroke-width:3}}.shade{{fill:#f2a65a;opacity:.19}}.root{{stroke:#f2a65a;stroke-width:1.5;stroke-dasharray:5 4}}.label{{font-size:17px}}.small{{font-size:15px}}.head{{font-size:21px;font-weight:bold}}</style>
<rect width="960" height="460" fill="#101820"/>
<text x="70" y="38" class="head">Angular turning points</text><text x="520" y="38" class="head">Radial turning points</text>
<text x="70" y="62" class="small">P(x)/c2 = (1 − eta x)(1 − x²) − rho²; rho = {rho:.1f}, eta = {eta:.1f}</text>
<text x="520" y="62" class="small">Q(R) = −R² + 2R − lambda; lambda = {radial_lambda:.2f}</text>
<rect x="{angular_band_x0:.2f}" y="{ly}" width="{angular_band_x1-angular_band_x0:.2f}" height="{ph}" class="shade"/>
<rect x="{radial_band_x0:.2f}" y="{ry}" width="{radial_band_x1-radial_band_x0:.2f}" height="{ph}" class="shade"/>
<line x1="{lx}" y1="{angular_zero_y:.2f}" x2="{lx+pw}" y2="{angular_zero_y:.2f}" class="axis"/>
<line x1="{lx}" y1="{ly}" x2="{lx}" y2="{ly+ph}" class="axis"/>
<line x1="{rx}" y1="{radial_zero_y:.2f}" x2="{rx+pw}" y2="{radial_zero_y:.2f}" class="axis"/>
<line x1="{rx}" y1="{ry}" x2="{rx}" y2="{ry+ph}" class="axis"/>
<polyline points="{polyline(angular_points)}" class="curve"/>
<polyline points="{polyline(radial_points)}" class="curve"/>
<line x1="{angular_band_x0:.2f}" y1="{ly}" x2="{angular_band_x0:.2f}" y2="{ly+ph}" class="root"/>
<line x1="{angular_band_x1:.2f}" y1="{ly}" x2="{angular_band_x1:.2f}" y2="{ly+ph}" class="root"/>
<line x1="{radial_band_x0:.2f}" y1="{ry}" x2="{radial_band_x0:.2f}" y2="{ry+ph}" class="root"/>
<line x1="{radial_band_x1:.2f}" y1="{ry}" x2="{radial_band_x1:.2f}" y2="{ry+ph}" class="root"/>
<text x="{lx+pw/2-35:.2f}" y="{ly+ph+27}" class="label">x = cos(theta)</text><text x="{rx+pw/2-27:.2f}" y="{ry+ph+27}" class="label">R = W r/e^2</text>
<text x="{max(lx, angular_band_x0-35):.2f}" y="{ly+ph+50}" class="small">x- = {x_left:.3f}</text><text x="{min(lx+pw-64, angular_band_x1-5):.2f}" y="{ly+ph+50}" class="small">x+ = {x_right:.3f}</text>
<text x="{max(rx, radial_band_x0-26):.2f}" y="{ry+ph+50}" class="small">R- = {r_left:.2f}</text><text x="{min(rx+pw-64, radial_band_x1-5):.2f}" y="{ry+ph+50}" class="small">R+ = {r_right:.2f}</text>
<text x="70" y="450" class="small">Shading marks where the separated squared momentum is positive.</text></svg>'''


def main():
    c2 = mp.mpf(1)
    c1 = mp.mpf("0.6")
    dipole = mp.mpf("0.1")
    energy_twice = mp.mpf("0.36")
    left, right, outer = angular_roots(c1, c2, dipole)
    exact = angular_elliptic(c1, c2, dipole)
    quad = angular_quadrature(c1, c2, dipole)
    rlo, rhi = radial_roots(c2, energy_twice)
    scaled_rlo = 1 - mp.sqrt(1 - energy_twice * c2)
    scaled_rhi = 1 + mp.sqrt(1 - energy_twice * c2)
    radial_numeric = radial_action(c2, energy_twice)
    radial_closed = 2 * mp.pi * (mp.sqrt(1 / energy_twice) - mp.sqrt(c2))

    ccoef = mp.pi / 16 * (3 * c1**2 - c2) / c2**mp.mpf("2.5")
    coulomb = mp.pi * (mp.sqrt(c2) - c1)
    asymptotic = []
    for d in (mp.mpf("0.02"), mp.mpf("0.01"), mp.mpf("0.005")):
        val = angular_quadrature(c1, c2, d)
        remainder = val - coulomb - ccoef * d**2
        asymptotic.append({
            "D": float(d),
            "action_half": float(mp.re(val)),
            "quadratic_remainder": float(mp.re(remainder)),
            "remainder_over_D4": float(mp.re(remainder / d**4)),
        })

    tolerance = mp.mpf("1e-40")
    results = {
        "environment": {"python": "3.x", "mpmath": mp.__version__, "decimal_precision": mp.mp.dps},
        "dimensionless_example": {"c2": float(c2), "c1": float(c1), "D": float(dipole), "W": float(energy_twice)},
        "angular_roots_x_minus_x_plus_x3": [float(left), float(right), float(outer)],
        "angular_action_elliptic": float(mp.re(exact)),
        "angular_action_quadrature": float(mp.re(quad)),
        "angular_exact_difference": float(abs(exact - quad)),
        "radial_turning_points_r_minus_r_plus": [float(rlo), float(rhi)],
        "radial_turning_points_R_minus_R_plus": [float(scaled_rlo), float(scaled_rhi)],
        "radial_action_quadrature": float(mp.re(radial_numeric)),
        "radial_action_closed_form": float(mp.re(radial_closed)),
        "radial_exact_difference": float(abs(radial_numeric - radial_closed)),
        "Coulomb_action_half": float(coulomb),
        "quadratic_coefficient_in_D": float(ccoef),
        "small_D_checks": asymptotic,
        "comparison_tolerance": float(tolerance),
        "checks_passed": bool(abs(exact - quad) < tolerance and abs(radial_numeric - radial_closed) < tolerance),
        "scope": "Deterministic numerical cross-checks of derived quadratures for one dimensionless example; not a proof of the formulas or a spectral measurement.",
    }
    OUT.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    SVG.parent.mkdir(parents=True, exist_ok=True)
    SVG.write_text(svg_figure(float(c1), float(dipole), float(energy_twice),
                              tuple(map(float, (left, right))),
                              tuple(map(float, (scaled_rlo, scaled_rhi)))), encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()



