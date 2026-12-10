from pathlib import Path
import json
import fitz
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
PDF = ROOT / "book" / "research" / "ch62-print-check.pdf"
OUT = ROOT / "book" / "research" / "ch62-print-check-result.json"

doc = fitz.open(PDF)
pages = [page.get_text() for page in doc]
text = " ".join(" ".join(pages).split())
solution_checks = {
    "P1 projector derivation": "traceless projector" in text,
    "P2 integer flavor window": "one-loop asymptotically-free cases" in text,
    "P3 integrated running": "factor of two in the logarithm" in text,
    "P4 perturbative pole limit": "divergence diagnoses failure" in text,
    "P5 anomalous-dimension integration": "operator mixing, coefficient functions" in text,
    "P6 original pole cancellation": "The gauge parameter cancels." in text,
}
problem_headings = {f"Problem {i}": f"Problem {i}" in text for i in range(1, 7)}
empty_pages = [i + 1 for i, value in enumerate(pages) if len(value.strip()) < 20]
out_of_bounds = sum(
    1
    for page in doc
    for word in page.get_text("words")
    if word[0] < 0 or word[1] < 0 or word[2] > page.rect.width + 0.5 or word[3] > page.rect.height + 0.5
)
red_error_pixels = 0
for page_number, page in enumerate(doc, start=1):
    if page_number == 9:  # The coefficient plot intentionally contains a red fermion curve.
        continue
    pix = page.get_pixmap(matrix=fitz.Matrix(1.2, 1.2), alpha=False)
    image = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
    red_error_pixels += sum(1 for r, g, b in image.getdata() if r > 150 and g < 85 and b < 85)
result = {
    "pdf": str(PDF),
    "pages": len(doc),
    "empty_pages": empty_pages,
    "solution_checks": solution_checks,
    "problem_headings": problem_headings,
    "out_of_bounds_words": out_of_bounds,
    "red_error_pixels_outside_figure_page_9": red_error_pixels,
}
OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
