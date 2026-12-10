"""Generate the C47 patch and transition-winding schematic."""
from pathlib import Path
import json
import math


ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "book" / "research" / "ch47-figure-data.json"
SVG_PATH = ROOT / "book" / "figures" / "ch47-patches.svg"


def main():
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    n = data["transition_winding_n"]
    values = []
    for i in range(361):
        phi = 2 * math.pi * i / 360
        values.append((phi, math.cos(n * phi), math.sin(n * phi)))
    pts = " ".join(f"{455 + 78 * x:.2f},{155 - 78 * y:.2f}" for _, x, y in values)
    arrow_phi = math.radians(318)
    angle = n * arrow_phi
    ax = 455 + 78 * math.cos(angle)
    ay = 155 - 78 * math.sin(angle)
    orientation = 1 if n >= 0 else -1
    tx = orientation * -math.sin(angle)
    ty = orientation * -math.cos(angle)
    nx, ny = -ty, tx
    arrow_length, arrow_half_width = 11.0, 4.5
    bx, by = ax - arrow_length * tx, ay - arrow_length * ty
    corner1 = (bx + arrow_half_width * nx, by + arrow_half_width * ny)
    corner2 = (bx - arrow_half_width * nx, by - arrow_half_width * ny)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 330" role="img" aria-labelledby="title desc">
<title id="title">Overlapping monopole patches and transition winding</title>
<desc id="desc">The left panel marks northern and southern gauge patches on a sphere and their equatorial overlap. The right panel shows the unit complex transition phase winding {n} time around the unit circle.</desc>
<rect width="700" height="330" fill="#10151d" rx="16"/>
<g font-family="system-ui,Segoe UI,sans-serif" fill="#ecf2fa">
<text x="28" y="34" font-size="17" font-weight="700">Local potentials</text>
<text x="377" y="34" font-size="17" font-weight="700">Transition phase on the overlap</text>
<text x="28" y="305" font-size="12" fill="#b7c4d3">North and south patches overlap along the equatorial band.</text>
<text x="377" y="305" font-size="12" fill="#b7c4d3">t(φ)=exp(i n φ), with n=2qg/(ℏc) ∈ ℤ.</text>
</g>
<g transform="translate(145 165)">
<circle r="102" fill="#3b82f6" fill-opacity=".30" stroke="#b7c4d3" stroke-width="2"/>
<path d="M-102 0 A102 102 0 0 1 102 0 L102 0 A102 102 0 0 1 -102 0Z" fill="#f59e0b" fill-opacity=".48"/>
<ellipse rx="102" ry="31" fill="none" stroke="#e5e7eb" stroke-dasharray="5 5" stroke-width="1.6"/>
<ellipse rx="102" ry="31" fill="none" stroke="#e5e7eb" stroke-dasharray="5 5" stroke-width="1.6" transform="scale(1 .3)"/>
<path d="M0-102V102" stroke="#cbd5e1" stroke-width="1.4" stroke-dasharray="4 5"/>
<circle cy="-102" r="5" fill="#f8fafc"/><circle cy="102" r="5" fill="#f8fafc"/>
<text x="9" y="-76" fill="#eaf2ff" font-size="13">N</text>
<text x="9" y="96" fill="#eaf2ff" font-size="13">S</text>
<text x="-89" y="-52" fill="#dbeafe" font-size="13">U<tspan baseline-shift="sub" font-size="9">N</tspan></text>
<text x="50" y="55" fill="#ffedd5" font-size="13">U<tspan baseline-shift="sub" font-size="9">S</tspan></text>
<text x="-20" y="7" fill="#f8fafc" font-size="11">overlap</text>
</g>
<g>
<circle cx="455" cy="155" r="78" fill="none" stroke="#556273" stroke-width="1.3"/>
<line x1="361" y1="155" x2="549" y2="155" stroke="#536171" stroke-width="1"/>
<line x1="455" y1="61" x2="455" y2="249" stroke="#536171" stroke-width="1"/>
<polyline points="{pts}" fill="none" stroke="#66d9c7" stroke-width="3"/>
<circle cx="533" cy="155" r="4" fill="#fbbf24"/>
<polygon points="{ax:.2f},{ay:.2f} {corner1[0]:.2f},{corner1[1]:.2f} {corner2[0]:.2f},{corner2[1]:.2f}" fill="#fbbf24"/>
<text x="539" y="151" fill="#fbbf24" font-family="system-ui,sans-serif" font-size="12">1</text>
<text x="551" y="162" fill="#b7c4d3" font-family="system-ui,sans-serif" font-size="12">Re t</text>
<text x="459" y="55" fill="#b7c4d3" font-family="system-ui,sans-serif" font-size="12">Im t</text>
</g></svg>'''
    SVG_PATH.write_text(svg, encoding="utf-8")
    data["sample_points"] = [
        {"phi_rad": round(phi, 8), "real_t": round(real, 8),
         "imag_t": round(imag, 8)}
        for phi, real, imag in values[::45]
    ]
    radii_error = max(abs(math.hypot(real, imag) - 1.0) for _, real, imag in values)
    endpoint_gap = math.dist(values[0][1:], values[-1][1:])
    data["numeric_checks"] = {
        "sample_count": len(values), "max_unit_circle_radius_error": radii_error,
        "closed_loop_endpoint_gap": endpoint_gap, "tolerance": 1e-12,
        "passed": radii_error <= 1e-12 and endpoint_gap <= 1e-12
    }
    data["environment"] = {"python": __import__("sys").version.split()[0],
                           "runtime": "Python standard library; math double precision"}
    data["generator"] = "book/code/ch47_figure.py"
    DATA_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
