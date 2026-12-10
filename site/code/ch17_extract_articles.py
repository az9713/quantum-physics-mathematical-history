"""Create explicitly derived article extracts from retained whole-volume masters."""
from pathlib import Path
import json
import hashlib
import fitz

ROOT = Path(__file__).resolve().parents[1]
SPECS = {
    "dirac1926hydrogen": ("rspa110", 577, 595, 561),
    "jordan1926canonicali": ("zphys37", 396, 399, 383),
    "jordan1926canonicalii": ("zphys38", 520, 524, 513),
    "jordan1927i": ("zphys40", 824, 853, 809),
    "jordan1927ii": ("zphys44", 16, 40, 1),
}
records = []
for key, (volume, first, last, printed) in SPECS.items():
    source = ROOT / "sources" / "primary" / f"ch17_{volume}_volume.pdf"
    master = fitz.open(source)
    out = fitz.open()
    out.insert_pdf(master, from_page=first, to_page=last)
    target = source.with_name(f"ch17_{key}_extract.pdf")
    out.save(target)
    (ROOT / "research" / f"ch17-{key}-text.txt").write_text(
        "\n".join(f"\n--- Printed page {printed+i} ---\n" + p.get_text()
                  for i, p in enumerate(out)), encoding="utf-8")
    for index, page in enumerate(out):
        page.get_pixmap(matrix=fitz.Matrix(1.45, 1.45)).save(
            ROOT / "research" / f"ch17-source-{key}-p{printed+index}.png")
    records.append({"id": key, "master": str(source.relative_to(ROOT)),
                    "master_pdf_pages_one_based": [first+1, last+1],
                    "printed_pages": [printed, printed+last-first],
                    "extract": str(target.relative_to(ROOT)),
                    "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
                    "inspection": "rendered; exact viewed pages separately logged"})
(ROOT / "research" / "ch17-article-extracts.json").write_text(
    json.dumps(records, indent=2), encoding="utf-8")
print(json.dumps(records, indent=2))
