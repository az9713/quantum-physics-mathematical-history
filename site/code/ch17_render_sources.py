"""Render controlling original pages, without altering source masters."""
from pathlib import Path
import fitz

ROOT = Path(__file__).resolve().parents[1]
SELECTION = {
    "dirac1925": [1, 7, 8, 9, 10],
    "dirac1927": [1, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14,
                  15, 16, 17, 18, 19, 20, 21],
    "jordan1926note": list(range(1, 10)),
}
for name, pages in SELECTION.items():
    doc = fitz.open(ROOT / "sources" / "primary" / f"ch17_{name}.pdf")
    for index in pages:
        doc[index].get_pixmap(matrix=fitz.Matrix(1.4, 1.4)).save(
            ROOT / "research" / f"ch17-source-{name}-pdf{index + 1}.png")
print("Rendered selected original pages; inspection recorded separately.")
