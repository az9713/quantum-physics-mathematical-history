from pathlib import Path
import fitz

root = Path(__file__).resolve().parents[2]
pdf = fitz.open(root / "book/research/ch61-author-print.pdf")
terms = ("Graphwise convergence", "61.35", "61.36", "61.37", "61.38", "61.39", "Conditional renormalization")
hits = {}
for i, page in enumerate(pdf):
    text = page.get_text()
    for term in terms:
        if term in text:
            hits.setdefault(term, []).append(i + 1)
selected = sorted({p for pages in hits.values() for p in pages})
for p in selected:
    pdf[p - 1].get_pixmap(matrix=fitz.Matrix(1.4, 1.4), alpha=False).save(
        root / f"book/research/ch61-b12-print-page-{p}.png"
    )
print({"pages": len(pdf), "hits": hits, "rendered_pages": selected})
