from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
z = Fraction(1, 2)
W, H = 1000, 640
L, R, T, B = 105, 42, 128, 160
PW, PH = W - L - R, H - T - B
YMIN, YMAX = 0.0, 3.25
assert z * z + 1 + 2 * z == (1 + z) ** 2
assert ((1 + z) / z) * (z / (1 + z)) == 1

def xpix(theta):
    return L + (theta + math.pi) / (2 * math.pi) * PW

def ypix(value):
    return T + (YMAX - value) / (YMAX - YMIN) * PH

def lo(theta):
    zz = float(z)
    rad = zz * zz + 1 + 2 * zz * math.cos(theta)
    return float((1 + z) / z) * (float(1 + z) - math.sqrt(max(0.0, rad)))

def cosine(theta):
    return 1 - math.cos(theta)

samples = []
for i in range(257):
    theta = -math.pi + 2 * math.pi * i / 256
    y_lo, y_cos = lo(theta), cosine(theta)
    samples.append({"theta_rad": theta, "lo_v_over_chi": y_lo, "cosine_v_over_chi": y_cos})
assert abs(samples[128]["lo_v_over_chi"]) < 1e-14
assert abs(samples[128]["cosine_v_over_chi"]) < 1e-14
assert abs(samples[0]["lo_v_over_chi"] - 3.0) < 1e-12
assert abs(samples[0]["cosine_v_over_chi"] - 2.0) < 1e-12

def path(key):
    pts = [(xpix(v["theta_rad"]), ypix(v[key])) for v in samples]
    return "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)

svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">',
    '<title id="title">Two-flavor chiral vacuum potential and cosine model</title>',
    '<desc id="desc">At quark mass ratio one half, the leading-order two-flavor chiral potential and a single-cosine model have equal unit curvature at zero angle but different shapes away from zero.</desc>',
    '<rect width="100%" height="100%" fill="#11161c"/>',
    '<text x="500" y="40" text-anchor="middle" fill="#e8edf3" font-family="system-ui,sans-serif" font-size="24" font-weight="700">Same curvature, different vacuum-energy shape</text>',
    '<line x1="160" y1="82" x2="202" y2="82" stroke="#55c2a3" stroke-width="4"/>',
    '<text x="214" y="88" fill="#dce6ee" font-family="system-ui,sans-serif" font-size="17">LO chiral, mᵤ/m_d = 1/2</text>',
    '<line x1="560" y1="82" x2="602" y2="82" stroke="#e2bd72" stroke-width="4" stroke-dasharray="10 7"/>',
    '<text x="614" y="88" fill="#dce6ee" font-family="system-ui,sans-serif" font-size="17">Single-cosine model</text>',
]
for val in [0, 1, 2, 3]:
    yy = ypix(val)
    svg.append(f'<line x1="{L}" y1="{yy:.2f}" x2="{W-R}" y2="{yy:.2f}" stroke="#354451" stroke-width="1"/>')
    svg.append(f'<text x="{L-14}" y="{yy+6:.2f}" text-anchor="end" fill="#b0bdcb" font-family="system-ui,sans-serif" font-size="16">{val}</text>')
for v, label in [(-math.pi, '−π'), (-math.pi/2, '−π/2'), (0, '0'), (math.pi/2, 'π/2'), (math.pi, 'π')]:
    xx = xpix(v)
    svg.append(f'<line x1="{xx:.2f}" y1="{T}" x2="{xx:.2f}" y2="{H-B}" stroke="#26333e" stroke-width="1"/>')
    svg.append(f'<text x="{xx:.2f}" y="{H-B+27}" text-anchor="middle" fill="#b0bdcb" font-family="system-ui,sans-serif" font-size="16">{label}</text>')
svg += [
    f'<line x1="{L}" y1="{H-B}" x2="{W-R}" y2="{H-B}" stroke="#a9d8ef" stroke-width="2"/>',
    f'<line x1="{L}" y1="{T}" x2="{L}" y2="{H-B}" stroke="#a9d8ef" stroke-width="2"/>',
    f'<path d="{path("lo_v_over_chi")}" fill="none" stroke="#55c2a3" stroke-width="4"/>',
    f'<path d="{path("cosine_v_over_chi")}" fill="none" stroke="#e2bd72" stroke-width="4" stroke-dasharray="10 7"/>',
    f'<text x="{L+PW/2:.1f}" y="{H-B+68}" text-anchor="middle" fill="#e8edf3" font-family="system-ui,sans-serif" font-size="18">effective angle θ</text>',
    f'<text transform="translate(28 {T+PH/2:.1f}) rotate(-90)" text-anchor="middle" fill="#e8edf3" font-family="system-ui,sans-serif" font-size="18">V(θ) / χtop</text>',
    '<text x="500" y="610" text-anchor="middle" fill="#b0bdcb" font-family="system-ui,sans-serif" font-size="15">Dimensionless model curves; both have unit curvature at θ = 0. No fitted data.</text>',
    '</svg>',
]
svg_text = "\n".join(svg) + "\n"
svg_path = HERE / "ch67-vacuum-potential.svg"
svg_path.write_text(svg_text, encoding="utf-8")
data = {
    "figure": "ch67-vacuum-potential.svg",
    "equation_lo": "V/chi=(1+z)/z*((1+z)-sqrt(z^2+1+2z*cos(theta)))",
    "equation_cosine": "V/chi=1-cos(theta)",
    "z_exact": str(z),
    "exact_checks": {
        "radicand_at_zero_equals_square": str(z*z+1+2*z) == str((1+z)**2),
        "dimensionless_small_angle_curvature": "1 for both curves",
        "lo_at_pi": "3",
        "cosine_at_pi": "2"
    },
    "domain": "theta in [-pi,pi]",
    "grid_points": len(samples),
    "sampling": "257 equally spaced binary64 theta samples",
    "axis_units": "theta in radians; vertical value divided by chi_top",
    "data_source": "analytic expressions derived in C67; no measured data",
    "coordinate_arithmetic": "binary64 SVG positions; exact Fraction z=1/2",
    "python_version": __import__("sys").version.split()[0],
    "samples": samples,
    "svg_sha256": hashlib.sha256(svg_path.read_bytes()).hexdigest(),
}
(HERE / "ch67-figure-data.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
(HERE / "ch67-figure-ledger.md").write_text(
    "# C67 figure ledger\n\n"
    "ch67-vacuum-potential.svg is generated by ch67-make-figure.py. The plotted curves are the leading-order two-flavor chiral vacuum energy and the explicit single-cosine model, both shifted to vanish at zero angle and divided by the common chi_top. The illustrative mass ratio is the exact rational z=1/2, not a fit. The script records 257 binary64 samples over [-pi,pi], axes, exact rational identities, endpoint checks, Python version, all plotted coordinates, and the SVG checksum in ch67-figure-data.json. The exact algebraic checks establish unit curvature at the origin; sampled points are a rendering aid, not proof of the formula.\n",
    encoding="utf-8",
)
print(json.dumps({k:v for k,v in data.items() if k!="samples"}, indent=2))
