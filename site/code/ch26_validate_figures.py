"""Check saved SVG data vertices against analytic models, independently of plot arrays."""
from pathlib import Path
from xml.etree import ElementTree as ET
import json
import math
import re

ROOT = Path(__file__).resolve().parents[1]
NS = {"s": "http://www.w3.org/2000/svg"}
RESULTS = json.loads((ROOT / "code/ch26-results.json").read_text(encoding="utf-8"))
COLORS = ["#69d4ed", "#f4b469"]
records = []


def vertices(path):
    vals = list(map(float, re.findall(
        r"[-+]?(?:\d*\.\d+|\d+\.?)(?:[eE][-+]?\d+)?", path.get("d", ""))))
    assert len(vals) % 2 == 0
    return list(zip(vals[::2], vals[1::2]))


def axes(name):
    root = ET.parse(ROOT / "figures" / name).getroot()
    return [g for g in root.findall(".//s:g", NS)
            if g.get("id", "").startswith("axes_")]


def bounds(ax):
    pts = vertices(ax.find("s:g/s:path", NS))
    return min(x for x, y in pts), max(x for x, y in pts), \
        min(y for x, y in pts), max(y for x, y in pts)


def data_paths(ax, fill=False):
    out = []
    for g in ax.findall("s:g", NS):
        # Data lines and data bars are direct axes children; legends are nested.
        if not g.get("id", "").startswith("patch_" if fill else "line2d_"):
            continue
        for path in g.findall("s:path", NS):
            for color_id, color in enumerate(COLORS):
                if (("fill: " if fill else "stroke: ") + color) in path.get("style", ""):
                    out.append((color_id, path))
    return out


def inverse(pt, box, xlim, ylim):
    x, y = pt
    left, right, top, bottom = box
    return (xlim[0]+(x-left)/(right-left)*(xlim[1]-xlim[0]),
            ylim[0]+(bottom-y)/(bottom-top)*(ylim[1]-ylim[0]))


for a_id, ax in enumerate(axes("ch26-scales.svg")):
    box = bounds(ax)
    ylim = (-.02, 1.4) if a_id == 0 else (-2, 48)
    seen = [0, 0]
    err = 0.
    count = 0
    for color, path in data_paths(ax):
        n = seen[color]
        seen[color] += 1
        v = RESULTS["scales"][color]
        y = (v["vibrational_gap_eV"]*(n+.5) if a_id == 0 else
             1000*v["rotor_B_eV"]*n*(n+1))
        for px in vertices(path):
            xx, yy = inverse(px, box, (-.4, 1.7), ylim)
            target_x = color + (-.22 if count % 2 == 0 else .22)
            err = max(err, abs(yy-y)/(ylim[1]-ylim[0])*(box[3]-box[2]),
                      abs(xx-target_x)/2.1*(box[1]-box[0]))
            count += 1
    assert seen == ([4, 4] if a_id == 0 else [5, 5])
    assert err < 2e-5
    records.append({"file": "ch26-scales.svg", "axes": a_id+1,
                    "vertices": count, "max_error_pt": err,
                    "units": "eV and mass u" if a_id == 0 else "meV and mass u"})

ax = axes("ch26-franck-condon.svg")[0]
box = bounds(ax)
seen = [0, 0]
err = 0.
for color, path in data_paths(ax, fill=True):
    n = seen[color]
    seen[color] += 1
    pts = [inverse(v, box, (-.65, 12.65), (0, .9)) for v in vertices(path)]
    center = (min(x for x, y in pts)+max(x for x, y in pts))/2
    height = max(y for x, y in pts)-min(y for x, y in pts)
    s = [.2, 2.][color]
    expected = math.exp(-s)*s**n/math.factorial(n)
    err = max(err, abs(height-expected)/.9*(box[3]-box[2]),
              abs(center-(n+(color-.5)*.37))/13.3*(box[1]-box[0]))
assert seen == [13, 13]
assert err < 2e-5
records.append({"file": "ch26-franck-condon.svg", "bars": 26,
                "max_error_pt": err, "units": "normalized probability per index"})

for ai, ax in enumerate(axes("ch26-crossing.svg")):
    box = bounds(ax)
    ylim = (-1.1*math.sqrt(1.04), 1.1*math.sqrt(1.04)) if ai == 0 else (-.2, 10.8)
    err = 0.
    mid_error = 0.
    count = 0
    for color, path in data_paths(ax):
        pts = [inverse(v, box, (-1, 1), ylim) for v in vertices(path)]
        delta = [.2, .05][color]
        sign = 1 if sum(y for x, y in pts) > 0 else -1

        def model(x):
            return sign*math.hypot(x, delta) if ai == 0 else \
                delta/(2*(x*x+delta*delta))

        for xx, yy in pts:
            err = max(err, abs(yy-model(xx))/(ylim[1]-ylim[0])*(box[3]-box[2]))
            count += 1
        for p0, p1 in zip(pts, pts[1:]):
            xm = (p0[0]+p1[0])/2
            ym = (p0[1]+p1[1])/2
            mid_error = max(mid_error, abs(ym-model(xm)) /
                            (ylim[1]-ylim[0])*(box[3]-box[2]))
    assert err < 2e-5
    assert mid_error < .2
    records.append({"file": "ch26-crossing.svg", "axes": ai+1,
                    "vertices": count, "max_vertex_error_pt": err,
                    "max_segment_midpoint_error_pt": mid_error,
                    "units": "eV" if ai == 0 else "inverse angstrom"})

ax = axes("ch26-phase.svg")[0]
box = bounds(ax)
err = 0.
mid_error = 0.
count = 0
for color, path in data_paths(ax):
    pts = [inverse(v, box, (-.03, 2.03), (-1.15, 1.15)) for v in vertices(path)]

    def model(x):
        return -math.sin(math.pi*x/2) if color == 0 else math.cos(math.pi*x/2)

    for xx, yy in pts:
        err = max(err, abs(yy-model(xx))/2.3*(box[3]-box[2]))
        count += 1
    for p0, p1 in zip(pts, pts[1:]):
        xm = (p0[0]+p1[0])/2
        ym = (p0[1]+p1[1])/2
        mid_error = max(mid_error, abs(ym-model(xm))/2.3*(box[3]-box[2]))
assert err < 2e-5
assert mid_error < .2
records.append({"file": "ch26-phase.svg", "vertices": count,
                "max_vertex_error_pt": err,
                "max_segment_midpoint_error_pt": mid_error,
                "units": "dimensionless amplitude against theta/pi"})
out = {"status": "author scientific SVG vertex checks, not independent review",
       "coordinate_rounding_tolerance_pt": 2e-5,
       "linear_segment_midpoint_tolerance_pt": .2, "figures": records}
(ROOT / "research/ch26-scientific-svg-checks.json").write_text(
    json.dumps(out, indent=2)+"\n", encoding="utf-8")
print(json.dumps(out, indent=2))
