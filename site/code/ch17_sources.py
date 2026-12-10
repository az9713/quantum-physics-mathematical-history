"""Acquire public C17 source copies; retain failures, hashes and page texts."""
from pathlib import Path
import hashlib
import json
import requests
import fitz

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    "dirac1925": "https://informationphilosopher.com/solutions/scientists/dirac/Fund_QM_1925.pdf",
    "dirac1927": "https://informationphilosopher.com/solutions/scientists/dirac/Interpretation_Transformation.pdf",
    "jordan1927i": "https://link.springer.com/content/pdf/10.1007/BF01390903.pdf",
    "jordan1927ii": "https://link.springer.com/content/pdf/10.1007/BF01391714.pdf",
    "duncan_janssen2013": "https://philsci-archive.pitt.edu/9283/1/JordanvsVonNeumann-rev.pdf",
    "dirac1926theory": "https://ethw-images.s3.us-east-va.perf.cloud.ovh.us/ieee/0/06/P2_Proc._R._Soc._Lond._A-1926-Dirac-661-77.pdf",
    "groenewold1946": "https://www.rug.nl/research/vsi/events/groenewold/groenewold-article.pdf",
}
records = []
for key, url in SOURCES.items():
    target = ROOT / "sources" / "primary" / f"ch17_{key}.pdf"
    record = {"id": key, "url": url}
    try:
        response = requests.get(url, timeout=35)
        record.update(status=response.status_code,
                      content_type=response.headers.get("Content-Type"))
        if response.ok and response.content.startswith(b"%PDF"):
            target.write_bytes(response.content)
            record.update(path=str(target.relative_to(ROOT)),
                          sha256=hashlib.sha256(response.content).hexdigest())
            doc = fitz.open(target)
            record["pdf_pages"] = len(doc)
            (ROOT / "research" / f"ch17-{key}-text.txt").write_text(
                "\n".join(f"\n--- PDF page {i + 1} ---\n" + p.get_text()
                          for i, p in enumerate(doc)), encoding="utf-8")
        else:
            record["access"] = "No public PDF returned; not inspected"
    except Exception as exc:
        record["failure"] = str(exc)
    records.append(record)
print(json.dumps(records, indent=2))
(ROOT / "research" / "ch17-source-acquisition.json").write_text(
    json.dumps(records, indent=2), encoding="utf-8")
