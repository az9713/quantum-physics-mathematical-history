"""Reproduce the one-electron one-loop threshold figure and its numeric ledger.

Inputs are dimensionless Q/m in [0.1, 30], sampled logarithmically.  The
integral is evaluated by composite Simpson quadrature with 20,000 intervals.
Python 3 standard library only; double precision; no random numbers.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_SVG = ROOT / "figures" / "ch46-threshold.svg"
OUT_JSON = ROOT / "research" / "ch46-threshold-results.json"
N = 20_000
X_MAX = 30.0
X_MIN = 0.1
COUNT = 61


def simpson(f, a: float, b: float, n: int = N) -> float:
    if n % 2:
        raise ValueError("Simpson interval count must be even")
    h = (b - a) / n
    total = f(a) + f(b)
    total += 4.0 * sum(f(a + j * h) for j in range(1, n, 2))
    total += 2.0 * sum(f(a + j * h) for j in range(2, n, 2))
    return total * h / 3.0


def slope_ratio(x: float) -> float:
    # beta/alpha^2 = (4/pi) integral_0^1 s^2 x^2/(1+s x^2) du.
    return (4.0 / math.pi) * simpson(
        lambda u: (u * (1.0 - u)) ** 2 * x * x /
        (1.0 + u * (1.0 - u) * x * x), 0.0, 1.0
    )


def main() -> None:
    xs = [X_MIN * (X_MAX / X_MIN) ** (j / (COUNT - 1)) for j in range(COUNT)]
    ys = [slope_ratio(x) for x in xs]
    left, top, width, height = 74.0, 35.0, 590.0, 286.0
    ymin, ymax = 0.0, 0.225
    pts = []
    for x, y in zip(xs, ys):
        px = left + width * math.log(x / X_MIN) / math.log(X_MAX / X_MIN)
        py = top + height * (ymax - y) / (ymax - ymin)
        pts.append((px, py))
    path = "M " + " L ".join(f"{px:.3f} {py:.3f}" for px, py in pts)
    x_ticks = [(0.1, "0.1"), (0.3, "0.3"), (1.0, "1"), (3.0, "3"), (10.0, "10"), (30.0, "30")]
    tick_svg = "\n".join(
        f'<path d="M {left+width*math.log(x/X_MIN)/math.log(X_MAX/X_MIN):.2f} {top} '
        f'v {height}" stroke="#324050"/><text fill="#dbe6f3" font-size="13" font-family="system-ui,sans-serif" x="{left+width*math.log(x/X_MIN)/math.log(X_MAX/X_MIN)-7:.2f}" '
        f'y="344">{label}</text>' for x, label in x_ticks
    )
    grid_svg = "\n".join(
        f'<path d="M {left} {top+height*j/4:.2f} H {left+width}" stroke="#324050"/>'
        for j in range(5)
    )
    y_ticks = [0.0, 0.05, 0.10, 0.15, 0.20]
    y_tick_svg = "\n".join(
        f'<text fill="#dbe6f3" font-size="13" font-family="system-ui,sans-serif" x="38" y="{top+height*(ymax-y)/(ymax-ymin)+4:.2f}">{y:.2f}</text>'
        for y in y_ticks
    )
    asym = 2.0 / (3.0 * math.pi)
    asym_y = top + height * (ymax - asym) / (ymax - ymin)
    threshold_x = left + width * math.log(1.0 / X_MIN) / math.log(X_MAX / X_MIN)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 390" role="img" aria-labelledby="title desc">
<title id="title">One-electron one-loop threshold slope</title>
<desc id="desc">Numerical evaluation of beta over alpha squared versus Q over electron mass. It rises from zero at low momentum to 2 divided by 3 pi, about 0.212, at high momentum.</desc>
<rect x="{left}" y="{top}" width="{width}" height="{height}" fill="#101722" stroke="#506077"/>
{grid_svg}{tick_svg}{y_tick_svg}
<path d="M {left} {asym_y:.3f} H {left+width}" stroke="#f3b65a" stroke-width="2" stroke-dasharray="7 7"/>
<path d="M {threshold_x:.3f} {top+height-29} V {top+35}" stroke="#90a4bb" stroke-dasharray="4 5"/>
<path d="{path}" fill="none" stroke="#72d9b1" stroke-width="4"/>
<g fill="#dbe6f3" font-size="13" font-family="system-ui,sans-serif">
<text x="330" y="372">Q/m (log scale)</text><text x="18" y="191" transform="rotate(-90 18 191)">beta(alpha)/alpha^2</text>
<text x="500" y="60" fill="#f3b65a">2/(3pi) = {asym:.3f}</text><text x="{threshold_x-54:.3f}" y="304">mass scale: Q = m</text></g></svg>'''
    OUT_SVG.write_text(svg, encoding="utf-8")
    result = {
        "claim": "b(x)=(4/pi) integral_0^1 [u(1-u)]^2 x^2/[1+u(1-u)x^2] du",
        "units": "dimensionless; x=Q/m",
        "method": "composite Simpson quadrature",
        "intervals_per_integral": N,
        "precision": "Python binary64, math.pi",
        "tolerance": "not adaptive; checked against asymptotic limits",
        "environment": "Python 3 standard library",
        "x_samples": COUNT,
        "x_range_logarithmic": [X_MIN, X_MAX],
        "asymptotic_high_energy": asym,
        "actual_values": [
            {"Q_over_m": x, "beta_over_alpha_squared": y}
            for x, y in zip(xs, ys)
        ],
        "limit_checks": {
            "low_x_b_over_x2": slope_ratio(1e-3) / 1e-6,
            "low_x_expected": 2.0 / (15.0 * math.pi),
            "high_x_b_at_1e6": slope_ratio(1e6),
            "high_x_expected": asym,
        },
        "files": [str(OUT_SVG.relative_to(ROOT)), str(OUT_JSON.relative_to(ROOT))],
    }
    OUT_JSON.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result["limit_checks"], indent=2))
    print(f"wrote {OUT_SVG.relative_to(ROOT)} and {OUT_JSON.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
