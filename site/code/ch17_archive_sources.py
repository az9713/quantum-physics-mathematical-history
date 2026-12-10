"""Acquire public complete original journal scans from Internet Archive.

No restricted/private files are requested. Whole-volume masters are retained;
article extracts preserve original page images and are separately identified.
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib
import json
import requests
import fitz

ROOT = Path(__file__).resolve().parents[1]
JOBS = {
    "rspa110": ("in.ernet.dli.2015.25151",
                "2015.25151.Proceedings-Of-The-Royal-Society-Of-"
                "London-Series-a-Vol-cx.pdf"),
}
for volume, year in [(37, 1926), (38, 1926), (40, 1927), (44, 1927)]:
    item = f"zeitschrift-fuer-physik-a-atoms-and-nuclei_{year}_{volume}"
    JOBS[f"zphys{volume}"] = (item, item + ".pdf")


def acquire(job):
    key, (item, filename) = job
    url = f"https://archive.org/download/{item}/{filename}"
    target = ROOT / "sources" / "primary" / f"ch17_{key}_volume.pdf"
    record = {"id": key, "url": url,
              "catalogue": f"https://archive.org/details/{item}"}
    try:
        r = requests.get(url, timeout=100)
        record["http_status"] = r.status_code
        if r.ok and r.content.startswith(b"%PDF"):
            target.write_bytes(r.content)
            doc = fitz.open(target)
            record.update(path=str(target.relative_to(ROOT)), pages=len(doc),
                          sha256=hashlib.sha256(r.content).hexdigest())
            texts = [p.get_text() for p in doc]
            (ROOT / "research" / f"ch17-{key}-volume-text.txt").write_text(
                "\n".join(f"\n--- PDF page {i+1} ---\n" + t
                          for i, t in enumerate(texts)), encoding="utf-8")
        else:
            record["access"] = "No public PDF; not inspected"
    except Exception as exc:
        record["failure"] = str(exc)
    return record


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=5) as pool:
        records = list(pool.map(acquire, JOBS.items()))
    (ROOT / "research" / "ch17-archive-acquisition.json").write_text(
        json.dumps(records, indent=2), encoding="utf-8")
    print(json.dumps(records, indent=2))
