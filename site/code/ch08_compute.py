"""Compute C08 figures and finite numerical checks; Python standard library.

Run from any directory. Coordinates are (ct, x, y, z); metric is (+---).
Figures use light-seconds horizontally and light-seconds for ct vertically.
All tests supplement, rather than prove, the analytic identities in the chapter.
"""
from html import escape
import json
import math
from pathlib import Path
import platform
import random

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)
C = 299792458.0
ETA = (1.0, -1.0, -1.0, -1.0)
TOL = 3e-12


def gamma(b):
    return 1.0 / math.sqrt(1.0 - b * b)


def boost(b, axis=1):
    mat = [[float(i == j) for j in range(4)] for i in range(4)]
    mat[0][0] = mat[axis][axis] = gamma(b)
    mat[0][axis] = mat[axis][0] = -gamma(b) * b
    return mat


def mv(mat, vec):
    return [sum(a * b for a, b in zip(row, vec)) for row in mat]


def mm(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(4))
             for j in range(4)] for i in range(4)]


def transpose(mat):
    return list(map(list, zip(*mat)))


def norm(vec):
    return sum(e * v * v for e, v in zip(ETA, vec))


def field(efield, bfield):
    ex, ey, ez = [e / C for e in efield]
    bx, by, bz = bfield
    return [[0, -ex, -ey, -ez], [ex, 0, -bz, by],
            [ey, bz, 0, -bx], [ez, -by, bx, 0]]


class Svg:
    def __init__(self, width, height, title):
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'viewBox="0 0 {width} {height}" role="img">',
            f'<title>{escape(title)}</title>',
            '<rect width="100%" height="100%" fill="#11161c"/>',
            '<style>text{font-family:Georgia,serif;fill:#e8edf3;'
            'font-size:16px}.muted{fill:#b0bdcb}.small{font-size:14px}'
            '.heading{font-size:19px;font-weight:bold}</style>'
        ]

    def line(self, x1, y1, x2, y2, color="#708697", dash="", width=1.4):
        self.parts.append(
            f'<line x1="{x1:.4f}" y1="{y1:.4f}" x2="{x2:.4f}" '
            f'y2="{y2:.4f}" stroke="{color}" stroke-width="{width}" '
            f'stroke-dasharray="{dash}"/>')

    def text(self, x, y, label, cls="", color=None):
        extra = f' style="fill:{color}"' if color else ""
        self.parts.append(f'<text x="{x:.4f}" y="{y:.4f}" '
                          f'class="{cls}"{extra}>{escape(label)}</text>')

    def point(self, x, y, color="#dec48e"):
        self.parts.append(f'<circle cx="{x:.4f}" cy="{y:.4f}" '
                          f'r="4.5" fill="{color}"/>')

    def poly(self, points, color="#dec48e", width=2, dash=""):
        pts = " ".join(f"{x:.4f},{y:.4f}" for x, y in points)
        self.parts.append(f'<polyline points="{pts}" fill="none" '
                          f'stroke="{color}" stroke-width="{width}" '
                          f'stroke-dasharray="{dash}"/>')

    def save(self, path):
        path.write_text("\n".join(self.parts + ["</svg>"]), encoding="utf-8")


def frames_figure():
    svg = Svg(940, 555, "Computed Lorentz coordinate grid, v = 0.6c")
    ox, oy, scale = 283, 406, 95

    def xy(ct, x):
        return ox + scale * x, oy - scale * ct

    def segment(ct1, x1, ct2, x2, color, dash="", width=1.4):
        svg.line(*xy(ct1, x1), *xy(ct2, x2), color, dash, width)

    svg.text(28, 31, "Same events, different coordinate grids", "heading")
    svg.text(28, 56, "Vertical ct and horizontal x: both in light-seconds", "small")
    for tick in range(-2, 4):
        if tick:
            segment(0, tick, 3.25, tick, "#263442", "3 5", 0.7)
            px, py = xy(0, tick)
            svg.text(px - 5, py + 23, str(tick), "small muted")
    for tick in range(1, 4):
        segment(tick, -2.25, tick, 3.2, "#263442", "3 5", 0.7)
        px, py = xy(tick, 0)
        svg.text(px - 23, py + 5, str(tick), "small muted")
    segment(0, -2.35, 0, 3.25, "#d2dae3", width=1.8)
    segment(-1.02, 0, 3.35, 0, "#d2dae3", width=1.8)
    svg.text(*xy(-0.23, 3.15), "x")
    svg.text(*xy(3.3, 0.1), "ct")
    segment(0, 0, 3.15, 3.15, "#9ca9b5", "6 5")
    segment(0, 0, 2.25, -2.25, "#9ca9b5", "6 5")
    segment(-0.9, -0.54, 3.2, 1.92, "#a9d8ef", width=2)
    segment(-0.9, -1.5, 1.89, 3.15, "#a9d8ef", width=2)
    svg.text(*xy(3.13, 1.98), "ct′", color="#a9d8ef")
    svg.text(*xy(1.75, 3.08), "x′", color="#a9d8ef")
    hyperbola = [(math.cosh(t), math.sinh(t))
                 for t in [(-1.4 + 2.8 * i / 320) for i in range(321)]]
    assert max(abs(ct * ct - x * x - 1) for ct, x in hyperbola) < TOL
    svg.poly([xy(ct, x) for ct, x in hyperbola], "#dec48e", 2.0)
    unit_time = mv(boost(-0.6), [1, 0, 0, 0])
    unit_space = mv(boost(-0.6), [0, 1, 0, 0])
    for vec, label, dx, dy in [(unit_time, "ct′ = 1", -63, -33),
                               (unit_space, "x′ = 1", 12, 21)]:
        px, py = xy(vec[0], vec[1])
        svg.point(px, py, "#a9d8ef")
        svg.text(px + dx, py + dy, label, "small", "#a9d8ef")
    for ct, x, label, dx, dy in [(0, 0, "O", -20, 23),
                                (0, 1, "A", 8, -10),
                                (2, 1, "Q", 9, -8)]:
        px, py = xy(ct, x)
        svg.point(px, py)
        svg.text(px + dx, py + dy, label)
    svg.line(624, 79, 624, 513, "#354451")
    lines = [
        ("Parameters", "heading"), ("b = 0.6; γ = 1.25", ""),
        ("S coordinates (ct, x)", "heading"),
        ("A = (0, 1)", ""), ("Q = (2, 1)", ""),
        ("S′ coordinates (ct′, x′)", "heading"),
        ("A = (−0.75, 1.25)", ""), ("Q = (1.75, −0.25)", ""),
        ("Invariant intervals from O", "heading"),
        ("A: −1 square light-second", ""),
        ("Q: +3 square light-seconds", ""),
        ("Gold curve: (ct)² − x² = 1", "small"),
        ("Dashed rays: ct = ±x", "small")
    ]
    for index, (label, cls) in enumerate(lines):
        svg.text(649, 104 + index * 31, label, cls)
    svg.text(28, 534, "Tilted axes use Lorentz-calibrated marks, not Euclidean rulers.", "small muted")
    svg.save(FIG / "ch08-frames.svg")


def clocks_figure():
    svg = Svg(940, 510, "Reunion paths and accumulated proper time")
    svg.text(29, 32, "Fixed reunion events, different elapsed clock times", "heading")
    x0, y0 = 85, 432
    sx, st = 88, 32

    def xy(ct, x):
        return x0 + sx * x, y0 - st * ct

    svg.line(*xy(0, -0.3), *xy(0, 3.9))
    svg.line(*xy(-0.15, 0), *xy(10.7, 0))
    for t in (0, 5, 10):
        px, py = xy(t, 0)
        svg.text(px - 33, py + 5, str(t), "small")
        svg.line(px - 5, py, px + 5, py)
    for x in (1, 2, 3):
        px, py = xy(0, x)
        svg.text(px - 4, py + 25, str(x), "small")
    svg.text(37, 74, "ct (light-seconds)", "small")
    svg.text(189, 484, "x (light-seconds)", "small")
    svg.poly([xy(0, 0), xy(10, 0)], "#a9d8ef", 4)
    svg.poly([xy(0, 0), xy(5, 3), xy(10, 0)], "#dec48e", 3)
    for ct, x, label, dx, dy in [(0, 0, "O", -20, 24),
                                (5, 3, "P = (3, 5)", -28, -17),
                                (10, 0, "R", 13, -5)]:
        px, py = xy(ct, x)
        svg.point(px, py)
        svg.text(px + dx, py + dy, label)
    svg.text(113, 250, "Rest clock: 10 s", "small", "#a9d8ef")
    svg.text(180, 398, "Traveler: 4 s + 4 s", "small", "#dec48e")
    rx, ry, unit = 562, 432, 31

    def tr(t, tau):
        return rx + unit * t, ry - unit * tau

    svg.line(*tr(0, 0), *tr(10.5, 0))
    svg.line(*tr(0, 0), *tr(0, 10.5))
    for t in (0, 5, 10):
        px, py = tr(t, 0)
        svg.text(px - 6, py + 25, str(t), "small")
        px, py = tr(0, t)
        svg.text(px - 29, py + 5, str(t), "small")
    svg.poly([tr(0, 0), tr(10, 10)], "#a9d8ef", 2.6)
    svg.poly([tr(0, 0), tr(10, 8)], "#dec48e", 2.6)
    svg.text(552, 73, "Accumulated proper time τ (s)", "small")
    svg.text(731, 484, "S time t (s)", "small")
    svg.text(*tr(6.5, 10.15), "τ = t", "small", "#a9d8ef")
    svg.text(*tr(6.4, 4.3), "τ = 0.8t", "small", "#dec48e")
    svg.save(FIG / "ch08-clocks.svg")


def checks():
    rng = random.Random(802)
    residuals = {"interval_relative": 0.0, "inverse": 0.0,
                 "metric": 0.0, "composition": 0.0,
                 "velocity_identity": 0.0, "field_formula": 0.0}
    metric = [[ETA[i] * (i == j) for j in range(4)] for i in range(4)]
    for _ in range(600):
        b, d = [rng.uniform(-0.9, 0.9) for _ in range(2)]
        mat = boost(b)
        vec = [rng.uniform(-4, 4) for _ in range(4)]
        transformed = mv(mat, vec)
        error = abs(norm(transformed) - norm(vec)) / max(1, sum(v*v for v in vec))
        residuals["interval_relative"] = max(residuals["interval_relative"], error)
        recovered = mv(boost(-b), transformed)
        residuals["inverse"] = max(residuals["inverse"],
                                   max(abs(a-z) for a, z in zip(vec, recovered)))
        product = mm(transpose(mat), mm(metric, mat))
        residuals["metric"] = max(residuals["metric"],
            max(abs(product[i][j] - metric[i][j])
                for i in range(4) for j in range(4)))
        composed = mm(boost(d), mat)
        direct = boost((b + d) / (1 + b * d))
        residuals["composition"] = max(residuals["composition"],
            max(abs(composed[i][j] - direct[i][j])
                for i in range(4) for j in range(4)))
        u = [rng.uniform(-0.45, 0.45) for _ in range(3)]
        up = [(u[0] - b) / (1 - b*u[0]),
              u[1] / (gamma(b) * (1 - b*u[0])),
              u[2] / (gamma(b) * (1 - b*u[0]))]
        lhs = 1 - sum(z*z for z in up)
        rhs = (1-b*b) * (1-sum(z*z for z in u)) / (1-b*u[0])**2
        residuals["velocity_identity"] = max(residuals["velocity_identity"], abs(lhs-rhs))
        e = [rng.uniform(-2, 2) * C for _ in range(3)]
        magnetic = [rng.uniform(-2, 2) for _ in range(3)]
        ft = mm(mat, mm(field(e, magnetic), transpose(mat)))
        predicted_e = [e[0], gamma(b)*(e[1]-b*C*magnetic[2]),
                       gamma(b)*(e[2]+b*C*magnetic[1])]
        predicted_b = [magnetic[0], gamma(b)*(magnetic[1]+b*e[2]/C),
                       gamma(b)*(magnetic[2]-b*e[1]/C)]
        expected = field(predicted_e, predicted_b)
        residuals["field_formula"] = max(residuals["field_formula"],
            max(abs(ft[i][j] - expected[i][j])
                for i in range(4) for j in range(4)))
    assert all(r < TOL for r in residuals.values()), residuals
    q = 0.01
    kinetic = gamma(0.1)-1
    newton = q/2
    corrected = q/2 + 3*q*q/8
    output = {
        "environment": {"python": platform.python_version(),
                        "implementation": platform.python_implementation(),
                        "arithmetic": "IEEE-754 binary64", "seed": 802},
        "conventions": {"metric": "+---", "coordinates": ["ct", "x", "y", "z"],
                        "passive_boost": "S prime moves +v in S", "c_m_per_s": C},
        "checks": {"sample_count": 600, "b_domain": [-0.9, 0.9],
                   "absolute_tolerance_except_interval": TOL,
                   "residuals": residuals, "scope": "finite author checks, not a proof"},
        "examples": {
            "radar_distance_m": C * 1e-6,
            "b": 0.6, "gamma": gamma(0.6),
            "A_prime_light_seconds": mv(boost(0.6), [0, 1, 0, 0]),
            "Q_prime_light_seconds": mv(boost(0.6), [2, 1, 0, 0]),
            "collinear_b12": (0.6+0.6)/(1+0.6*0.6),
            "rapidity_b06": math.atanh(0.6),
            "triple_boost": {"b": 63/65, "gamma": 65/16},
            "transverse_velocity_prime_over_c": [-0.6, 0.64, 0],
            "transverse_speed_squared_over_c2": 0.6**2 + 0.64**2,
            "reunion": {"S_duration_s": 10, "travel_speed_over_c": 0.6,
                        "turn_x_light_seconds": 3, "rest_proper_s": 10,
                        "traveler_proper_s": 10/gamma(0.6)},
            "low_speed": {"speed_over_c": 0.1, "K_over_mc2": kinetic,
                          "newton_value": newton, "corrected_value": corrected,
                          "newton_abs_relative_error_percent": 100*abs(newton/kinetic-1),
                          "corrected_abs_relative_error_percent": 100*abs(corrected/kinetic-1),
                          "bound_R3_q0_001": 5/16*(1-q)**(-3.5)*q**3},
            "doppler": {"forward_ratio": gamma(0.6)*(1-0.6),
                        "transverse_ratio": gamma(0.6),
                        "transverse_angle_prime_degrees": math.degrees(math.acos(-0.6))},
            "collision": {"composite_mass_over_m": 2.5,
                          "prime_E_over_mc2": 3.125, "prime_px_over_mc": -1.875}
        },
        "figures": {
            "ch08-frames.svg": {"units": "ct,x in light-seconds", "b": 0.6,
                "hyperbola": "ct=cosh(chi), x=sinh(chi), chi in [-1.4,1.4]",
                "samples": 321, "calibration": "unit prime basis vectors inverse boosted"},
            "ch08-clocks.svg": {"units": "ct,x in light-seconds; proper time in seconds",
                "paths_ct_x": {"rest": [[0, 0], [10, 0]],
                               "traveler": [[0, 0], [5, 3], [10, 0]]},
                "model": "prescribed piecewise inertial kinematics, ideal clock"}
        }
    }
    assert abs(norm(mv(boost(0.6), [1, 1, 0, 0]))) < TOL
    assert abs(kinetic-corrected) <= output["examples"]["low_speed"]["bound_R3_q0_001"]
    return output


if __name__ == "__main__":
    result = checks()
    frames_figure()
    clocks_figure()
    (ROOT / "code" / "ch08-results.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result["checks"], indent=2))
    print(json.dumps(result["examples"], indent=2))
