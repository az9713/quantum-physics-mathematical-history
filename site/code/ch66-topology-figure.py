"""Generate the C66 configuration-space and braid schematic from its equations."""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIG = ROOT / "book" / "figures" / "ch66-braid-topology.svg"
DATA = ROOT / "book" / "research" / "ch66-braid-geometry.csv"
MANIFEST = ROOT / "book" / "research" / "ch66-figure-manifest.json"

N = 161
rows = []
for j in range(N):
    t = j / (N - 1)
    phi = math.pi * t
    rows.append({"t": t, "phi_exchange_rad": phi,
                 "particle_1_x": 0.5 * math.cos(phi),
                 "particle_1_y": 0.5 * math.sin(phi),
                 "particle_2_x": -0.5 * math.cos(phi),
                 "particle_2_y": -0.5 * math.sin(phi),
                 "minimum_separation": math.hypot(math.cos(phi), math.sin(phi))})

with DATA.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)

def xy(x: float, y: float, cx: float, cy: float, scale: float) -> tuple[float, float]:
    return cx + scale * x, cy - scale * y

circle_pts = []
for j in range(361):
    a = 2 * math.pi * j / 360
    circle_pts.append(xy(math.cos(a), math.sin(a), 245, 260, 135))
circle_path = "M " + " L ".join(f"{x:.2f},{y:.2f}" for x, y in circle_pts)
exchange_pts = []
for j in range(181):
    a = math.pi * j / 180
    exchange_pts.append(xy(math.cos(a), math.sin(a), 245, 260, 135))
exchange_path = "M " + " L ".join(f"{x:.2f},{y:.2f}" for x, y in exchange_pts)

# A conventional braid diagram is an x-versus-time projection. Without an
# over/under gap it intentionally depicts an unoriented projected exchange.
lanes = [650, 770, 890]
top, bottom = 105, 405
cross = (top + bottom) / 2
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1020 500" role="img" aria-labelledby="title desc">
<title id="title">Exchange topology and a braid crossing</title>
<desc id="desc">Left: a relative vector makes a half-turn, which closes an exchange loop after identifying r with minus r; a full turn is two exchanges. Right: two strands exchange in an x versus time projection. The crossing records a braid, not a collision in two-dimensional space.</desc>
<defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#e0bb75"/></marker></defs>
<rect width="1020" height="500" rx="18" fill="#10151d"/>
<g font-family="system-ui, sans-serif" fill="#edf1f5">
 <text x="44" y="42" font-size="23" font-weight="700">Configuration space</text>
 <text x="566" y="42" font-size="23" font-weight="700">Exchange as a braid</text>
 <text x="44" y=" seventy" font-size="14">relative plane before quotient</text>
</g>
<g stroke="#647083" stroke-width="1.4"><line x1="75" y1="260" x2="415" y2="260"/><line x1="245" y1="90" x2="245" y2="430"/></g>
<circle cx="245" cy="260" r="135" fill="none" stroke="#647083" stroke-dasharray="5 6"/>
<path d="{circle_path}" fill="none" stroke="#6d8fc9" stroke-width="3" stroke-dasharray="8 7"/>
<path d="{exchange_path}" fill="none" stroke="#e0bb75" stroke-width="5" marker-end="url(#arrow)"/>
<circle cx="380" cy="260" r="7" fill="#edf1f5"/><circle cx="110" cy="260" r="7" fill="#d18fdf"/>
<g font-family="system-ui, sans-serif" font-size="14" fill="#edf1f5">
 <text x="351" y="286">r</text><text x="82" y="286">−r = same unordered pair</text>
 <text x="64" y="450">A half-turn closes the exchange loop because r ∼ −r.</text>
 <text x="64" y="472">A full turn is two exchanges (a pure braid).</text>
 <text x="566" y="84">time ↑</text><text x="865" y="478">position lanes →</text>
 <text x="604" y="432">Unoriented projected exchange</text><text x="604" y="455">No crossing sign is specified here.</text>
</g>
<line x1="625" y1="100" x2="625" y2="415" stroke="#647083" stroke-width="1.5"/>
<line x1="625" y1="405" x2="958" y2="405" stroke="#647083" stroke-width="1.5"/>
<path d="M650,405 L770,105" fill="none" stroke="#69c7ba" stroke-width="6" stroke-linecap="round"/>
<path d="M770,405 L650,105" fill="none" stroke="#e0bb75" stroke-width="6" stroke-linecap="round"/>
<path d="M890,405 L890,105" fill="none" stroke="#d18fdf" stroke-width="6" stroke-linecap="round"/>
<circle cx="650" cy="405" r="5" fill="#edf1f5"/><circle cx="770" cy="405" r="5" fill="#edf1f5"/><circle cx="890" cy="405" r="5" fill="#edf1f5"/>
<circle cx="770" cy="105" r="5" fill="#edf1f5"/><circle cx="650" cy="105" r="5" fill="#edf1f5"/><circle cx="890" cy="105" r="5" fill="#edf1f5"/>
<g font-family="system-ui, sans-serif" font-size="13" fill="#edf1f5"><text x="644" y="94">1</text><text x="764" y="94">2</text><text x="884" y="94">3</text><text x="644" y="426">1</text><text x="764" y="426">2</text><text x="884" y="426">3</text></g>
</svg>'''
svg = svg.replace('y=" seventy"', 'y="70"')
FIG.write_text(svg, encoding="utf-8")

# Executed invariants for the sampled half-turn and its double.
separations = [math.hypot(r["particle_1_x"] - r["particle_2_x"],
                          r["particle_1_y"] - r["particle_2_y"]) for r in rows]
angles = [math.atan2(r["particle_1_y"] - r["particle_2_y"],
                     r["particle_1_x"] - r["particle_2_x"]) for r in rows]
unwrapped = [angles[0]]
for a in angles[1:]:
    delta = a - angles[len(unwrapped)-1]
    if delta > math.pi:
        delta -= 2 * math.pi
    elif delta < -math.pi:
        delta += 2 * math.pi
    unwrapped.append(unwrapped[-1] + delta)
double_end = (math.cos(2 * math.pi), math.sin(2 * math.pi))
assert len(rows) == N
assert min(separations) > 0
assert max(abs(d - 1.0) for d in separations) < 1e-12
assert math.isclose(rows[0]["particle_1_x"], 0.5)
assert math.isclose(rows[-1]["particle_1_x"], -0.5)
assert math.isclose(rows[-1]["particle_2_x"], 0.5)
assert math.isclose(unwrapped[-1] - unwrapped[0], math.pi, abs_tol=1e-12)
assert math.isclose(double_end[0], 1.0, abs_tol=1e-12) and math.isclose(double_end[1], 0.0, abs_tol=1e-12)
manifest = {
    "chapter": "C66", "figure": "Figure 66.1", "generator": "book/code/ch66-topology-figure.py",
    "svg": "book/figures/ch66-braid-topology.svg", "data": "book/research/ch66-braid-geometry.csv",
    "construction": "Relative vector r(t)=(cos(pi t),sin(pi t)), 0<=t<=1, so the unordered configuration returns at t=1 with r identified with -r; projected braid has two exchanged lanes and a stationary third.",
    "samples": N, "exchange_angle_rad_from_unwrapped_coordinates": unwrapped[-1] - unwrapped[0],
    "minimum_pair_separation_from_sampled_coordinates": min(separations),
    "double_exchange_endpoint": list(double_end),
    "checks": {"no_collision_from_sampled_coordinates": min(separations) > 0,
               "half_turn_has_exchange_related_endpoints": math.isclose(rows[-1]["particle_1_x"], -rows[0]["particle_1_x"], abs_tol=1e-12),
               "two_half_turns_return_relative_vector": math.isclose(double_end[0], 1.0, abs_tol=1e-12) and math.isclose(double_end[1], 0.0, abs_tol=1e-12)},
    "limitations": "Schematic topology, not measured data; the right panel is explicitly unoriented and specifies no over/under crossing sign."
}
MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"svg": str(FIG), "data": str(DATA), "samples": N, "angle": math.pi,
                  "unwrapped_angle": unwrapped[-1] - unwrapped[0],
                  "separation_min": min(separations), "double_exchange_endpoint": double_end}, indent=2))
