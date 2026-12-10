"""Freeze C17 author artifacts and observed checks, without acceptance claims."""
from pathlib import Path
import hashlib
import json
import fitz

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


chapter = ROOT / "chapters" / "ch17.html"
validation = json.loads((ROOT / "research" / "ch17-validation.json").read_text())
assert digest(chapter) == validation["sha256"]
source_records = []
for path in sorted((ROOT / "sources" / "primary").glob("ch17_*.pdf")):
    source_records.append({"path": str(path.relative_to(ROOT)),
                           "bytes": path.stat().st_size, "sha256": digest(path),
                           "pages": len(fitz.open(path)),
                           "reading_scope": "See ch17-source-claims.json; acquisition is not inspection"})
(ROOT / "research" / "ch17-source-masters.json").write_text(
    json.dumps({"status": "Research sources, original versus extract versus secondary labeled in source ledger",
                "sources": source_records}, indent=2), encoding="utf-8")
results = json.loads((ROOT / "code" / "ch17-results.json").read_text())
figures = results["figures"]
for name, data in figures.items():
    assert digest(ROOT / "figures" / name) == data["sha256"]
    data["author_visual_inspection"] = {
        "actual_images_viewed": [f"research/ch17-figure-{i}-{width}{suffix}.png"
                                 for i in [1 if "interference" in name else 2]
                                 for width, suffix in [(1440, ""), (390, ""), (390, "-right")]],
        "observed": "Axes, phase curves/log norm curves, legends, caption, mobile local scrolling inspected",
        "scientific_check": "Explicit formula, units, sample grid and numerical checks in ch17_compute.py; no clipping in browser SVG geometry check",
        "independent_review": "See matching-hash ch17-review-response.json and root-owned review report",
    }
(ROOT / "research" / "ch17-figure-manifest.json").write_text(
    json.dumps(figures, indent=2), encoding="utf-8")
plan = json.loads((ROOT / "research" / "ch17-plan.json").read_text())
(ROOT / "research" / "ch17-notation.json").write_text(
    json.dumps(plan["notation"], indent=2), encoding="utf-8")
freeze = {"chapter": "C17", "status": "Frozen; independent mathematical PASS, historical review and root acceptance separate",
          "html_sha256": digest(chapter), "html_bytes": chapter.stat().st_size,
          "equations": 38, "worked_solutions": 6, "figures": 2,
          "print_pdf_pages": len(fitz.open(ROOT / "research" / "ch17-print-check.pdf")),
          "validation": validation,
          "equation_ledger_sha256": digest(ROOT / "research" / "ch17-equation-claims.json"),
          "source_ledger_sha256": digest(ROOT / "research" / "ch17-source-claims.json"),
          "plan_sha256": digest(ROOT / "research" / "ch17-plan.json"),
          "remaining_obligations_sha256": digest(ROOT / "research" / "ch17-remaining-corpus-work.json"),
          "review_status": {"mathematics": plan["review"]["mathematics"],
                            "history": plan["review"]["history"]},
          "limitations": ["No Stone-von Neumann uniqueness theorem asserted",
                          "Selected original-page inspection, not full original corpus collation",
                          "Long Jordan relativistic/second-stage matrix and all spin formulas remain explicit later obligations",
                          "Author analytic/symbolic/numerical/browser checks are not independent acceptance"]}
(ROOT / "research" / "ch17-freeze.json").write_text(
    json.dumps(freeze, indent=2), encoding="utf-8")
print(json.dumps({key: freeze[key] for key in ["status", "html_sha256", "html_bytes", "print_pdf_pages"]}, indent=2))
