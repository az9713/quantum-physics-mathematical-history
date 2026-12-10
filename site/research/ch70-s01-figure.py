from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures" / "ch70-s01-quartet.svg"
W, H = 980, 420
rows = [("xₙ = α⁺₋ₙ/n", "c₋ₙ", "+α₀⁺"), ("b₋ₙ", "yₙ = α⁻₋ₙ", "−α₀⁺")]
parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">',
    '<title id="title">Longitudinal and ghost quartet at each positive mode</title>',
    '<desc id="desc">The leading BRST differential maps x sub n to plus alpha zero plus times c minus n, and b minus n to minus alpha zero plus times y sub n. Twenty-four transverse oscillator creators are unchanged and survive.</desc>',
    '<rect width="980" height="420" rx="22" fill="#0b1421"/>',
    '<text x="48" y="54" fill="#f4f7fb" font-family="Arial,sans-serif" font-size="25" font-weight="700">One contractible quartet per mode n &gt; 0</text>',
    '<text x="48" y="86" fill="#a9bdd2" font-family="Arial,sans-serif" font-size="16">Leading differential d₀; α₀⁺ is invertible when p⁺ ≠ 0</text>',
]
for k, (left, right, coef) in enumerate(rows):
    y = 150 + k * 104
    parts.extend([
        f'<rect x="52" y="{y-32}" width="228" height="64" rx="12" fill="#172a40" stroke="#57b8ff" stroke-width="2"/>',
        f'<text x="166" y="{y+8}" text-anchor="middle" fill="#f4f7fb" font-family="Arial,sans-serif" font-size="20">{left}</text>',
        f'<line x1="300" y1="{y}" x2="620" y2="{y}" stroke="#e9b85a" stroke-width="3" marker-end="url(#arrow)"/>',
        f'<text x="460" y="{y-14}" text-anchor="middle" fill="#e9b85a" font-family="Arial,sans-serif" font-size="16">d₀: {coef} ·</text>',
        f'<rect x="642" y="{y-32}" width="228" height="64" rx="12" fill="#172a40" stroke="#6ed7b2" stroke-width="2"/>',
        f'<text x="756" y="{y+8}" text-anchor="middle" fill="#f4f7fb" font-family="Arial,sans-serif" font-size="20">{right}</text>',
    ])
parts.extend([
    '<rect x="52" y="365" width="818" height="34" rx="9" fill="#16352f" stroke="#6ed7b2"/>',
    '<text x="461" y="388" text-anchor="middle" fill="#bcf5df" font-family="Arial,sans-serif" font-size="17">Untouched: 24 transverse creators αⁱ₋ₙ survive in cohomology</text>',
    '<defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="#e9b85a"/></marker></defs></svg>',
])
svg = "\n".join(parts) + "\n"
assert len(rows) == 2 and W == 980 and H == 420
assert all(label in svg for label in ("xₙ = α⁺₋ₙ/n", "c₋ₙ", "b₋ₙ", "yₙ = α⁻₋ₙ", "24 transverse creators"))
OUT.write_text(svg, encoding="utf-8")
record = {
    "output": str(OUT.relative_to(ROOT.parent)),
    "sha256": hashlib.sha256(OUT.read_bytes()).hexdigest(),
    "viewBox": [0, 0, W, H],
    "rows": [{"source": a, "target": b, "coefficient": c} for a, b, c in rows],
    "checks": {"two_quartet_pairs": len(rows) == 2, "source_action_signs": ["+alpha0+", "-alpha0+"], "transverse_families": 24},
}
(ROOT / "research" / "ch70-s01-figure-check.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(record, ensure_ascii=False, indent=2))
