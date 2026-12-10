"""Generate the exact vector-symmetry diagram used in Chapter 49."""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "book" / "figures" / "ch49-parity.svg"
OUT_MOBILE = ROOT / "book" / "figures" / "ch49-parity-mobile.svg"
RESULT = ROOT / "book" / "research" / "ch49-figure-results.json"

J = (0, 0, 1)
P = (3, 0, 2)
J_PARITY = J
P_PARITY = tuple(-x for x in P)
dot_initial = sum(a * b for a, b in zip(J, P))
dot_parity = sum(a * b for a, b in zip(J_PARITY, P_PARITY))
norm_j = math.sqrt(sum(x * x for x in J))
norm_p = math.sqrt(sum(x * x for x in P))
cos_initial = dot_initial / (norm_j * norm_p)
cos_parity = dot_parity / (norm_j * norm_p)
assert dot_parity == -dot_initial
assert math.isclose(cos_parity, -cos_initial, rel_tol=0.0, abs_tol=1e-15)
projection_scale = 38
projected_p = (projection_scale * P[0], -projection_scale * P[2])
projected_parity_p = tuple(-x for x in projected_p)
assert projected_p == (114, -76) and projected_parity_p == (-114, 76)

svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 340" role="img" aria-labelledby="title desc">
<title id="title">Parity reverses momentum but preserves axial spin</title>
<desc id="desc">Two schematic three-dimensional projections compare a polarized decay and its parity transform. The spin arrow stays upward; the momentum arrow reverses, so their dot product changes sign.</desc>
<defs><marker id="arrow-blue" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="#66c2ff"/></marker><marker id="arrow-gold" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="#ffd166"/></marker><marker id="arrow-gray" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#8896a8"/></marker></defs>
<rect x="0" y="0" width="760" height="340" rx="18" fill="#111923"/>
<text x="190" y="35" text-anchor="middle" fill="#f2f5f8" font-family="system-ui,sans-serif" font-size="19" font-weight="700">Prepared decay</text>
<text x="570" y="35" text-anchor="middle" fill="#f2f5f8" font-family="system-ui,sans-serif" font-size="19" font-weight="700">Parity image</text>
<line x1="380" y1="55" x2="380" y2="315" stroke="#334152" stroke-width="1.5"/>
<g fill="none" stroke-linecap="round" stroke-width="5">
<line x1="190" y1="220" x2="190" y2="78" stroke="#66c2ff" marker-end="url(#arrow-blue)"/>
<line x1="190" y1="220" x2="304" y2="144" stroke="#ffd166" marker-end="url(#arrow-gold)"/>
<line x1="570" y1="220" x2="570" y2="78" stroke="#66c2ff" marker-end="url(#arrow-blue)"/>
<line x1="570" y1="220" x2="456" y2="296" stroke="#ffd166" marker-end="url(#arrow-gold)"/>
</g>
<g fill="#8896a8" stroke="#8896a8" stroke-width="1.5">
<circle cx="190" cy="220" r="4"/><circle cx="570" cy="220" r="4"/>
<path d="M202 217 A48 48 0 0 0 225 187" fill="none" marker-end="url(#arrow-gray)"/>
<path d="M582 217 A48 48 0 0 1 559 253" fill="none" marker-end="url(#arrow-gray)"/>
</g>
<g font-family="system-ui,sans-serif" font-size="18" font-weight="600">
<text x="201" y="77" fill="#66c2ff">J (axial)</text><text x="297" y="139" fill="#ffd166">p (polar)</text>
<text x="581" y="77" fill="#66c2ff">J (unchanged)</text><text x="415" y="309" fill="#ffd166">−p</text>
<text x="190" y="265" text-anchor="middle" fill="#dce4ec">J · p &gt; 0</text><text x="570" y="265" text-anchor="middle" fill="#dce4ec">J · (−p) &lt; 0</text>
</g>
<text x="380" y="326" text-anchor="middle" fill="#aebaca" font-family="system-ui,sans-serif" font-size="12">Two-dimensional projection of vectors J=(0,0,1), p=(3,0,2); lengths are schematic.</text>
</svg>'''

mobile_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 680" role="img" aria-labelledby="title desc">
<title id="title">Parity reverses momentum but preserves axial spin</title>
<desc id="desc">A vertically stacked mobile diagram compares a polarized decay with its parity image. Spin is axial and stays upward; momentum is polar and reverses, so J dot p changes sign.</desc>
<defs><marker id="arrow-blue" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="#66c2ff"/></marker><marker id="arrow-gold" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="#ffd166"/></marker></defs>
<rect x="0" y="0" width="500" height="680" rx="18" fill="#111923"/>
<text x="250" y="40" text-anchor="middle" fill="#f2f5f8" font-family="system-ui,sans-serif" font-size="20" font-weight="700">Prepared decay</text>
<line x1="250" y1="215" x2="250" y2="73" stroke="#66c2ff" stroke-width="5" marker-end="url(#arrow-blue)"/>
<line x1="250" y1="215" x2="364" y2="139" stroke="#ffd166" stroke-width="5" marker-end="url(#arrow-gold)"/>
<circle cx="250" cy="215" r="5" fill="#8896a8"/>
<text x="250" y="67" text-anchor="middle" fill="#66c2ff" font-family="system-ui,sans-serif" font-size="18" font-weight="600">J (axial)</text>
<text x="365" y="132" fill="#ffd166" font-family="system-ui,sans-serif" font-size="18" font-weight="600">p (polar)</text>
<text x="250" y="270" text-anchor="middle" fill="#dce4ec" font-family="system-ui,sans-serif" font-size="18">J · p &gt; 0</text>
<line x1="30" y1="322" x2="470" y2="322" stroke="#334152" stroke-width="2"/>
<text x="250" y="365" text-anchor="middle" fill="#f2f5f8" font-family="system-ui,sans-serif" font-size="20" font-weight="700">Parity image</text>
<line x1="250" y1="545" x2="250" y2="403" stroke="#66c2ff" stroke-width="5" marker-end="url(#arrow-blue)"/>
<line x1="250" y1="545" x2="136" y2="621" stroke="#ffd166" stroke-width="5" marker-end="url(#arrow-gold)"/>
<circle cx="250" cy="545" r="5" fill="#8896a8"/>
<text x="250" y="397" text-anchor="middle" fill="#66c2ff" font-family="system-ui,sans-serif" font-size="18" font-weight="600">J unchanged</text>
<text x="80" y="638" fill="#ffd166" font-family="system-ui,sans-serif" font-size="18" font-weight="600">−p</text>
<text x="250" y="665" text-anchor="middle" fill="#dce4ec" font-family="system-ui,sans-serif" font-size="18">J · (−p) &lt; 0</text>
</svg>'''

OUT.write_text(svg, encoding="utf-8")
OUT_MOBILE.write_text(mobile_svg, encoding="utf-8")
digest = hashlib.sha256(OUT.read_bytes()).hexdigest()
mobile_digest = hashlib.sha256(OUT_MOBILE.read_bytes()).hexdigest()
report = {
    "purpose": "Show the parity transformation of an axial spin direction and a polar momentum.",
    "inputs": {"J": J, "p": P, "parity_J": J_PARITY, "parity_p": P_PARITY},
    "exact_dot_products": {"J_dot_p": dot_initial, "P_J_dot_P_p": dot_parity},
    "normalized_cosines": {"initial": cos_initial, "parity_image": cos_parity},
    "projection_pixels": {"scale_px_per_coordinate_unit": projection_scale, "p_x_z_projection": projected_p, "parity_p_projection": projected_parity_p},
    "precision": "Python binary64 for square roots; exact integer vectors and dot products.",
    "tolerance": 1e-15,
    "assertions": "parity leaves J unchanged and negates p; dot products are exact negatives.",
    "svg": str(OUT.relative_to(ROOT)).replace("\\", "/"),
    "svg_sha256": digest,
    "mobile_svg": str(OUT_MOBILE.relative_to(ROOT)).replace("\\", "/"),
    "mobile_svg_sha256": mobile_digest,
    "mobile_projection_assertion": "The stacked SVG uses the exact projected offsets (114,-76) and (-114,76) verified above.",
    "environment": "Python 3, standard library only",
}
RESULT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps(report, indent=2))
