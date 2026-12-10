"""Record actual source/figure masters, dimensions and hashes for C18 handoff."""
import hashlib
import json
from pathlib import Path
import fitz
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
entries = []
for directory, pattern in [("sources/primary", "ch18*.pdf"),
                           ("research", "ch18*.png"),
                           ("figures", "ch18*.svg")]:
    for p in sorted((ROOT/directory).glob(pattern)):
        item = {"path": p.relative_to(ROOT).as_posix(), "bytes": p.stat().st_size,
                "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
        if p.suffix == ".pdf":
            with fitz.open(p) as doc:
                item["pdf_pages"] = len(doc)
        elif p.suffix == ".png":
            with Image.open(p) as img:
                item["pixels"] = list(img.size)
        entries.append(item)
(ROOT/"research/ch18-source-manifest.json").write_text(
    json.dumps({"status": "actual acquired files; inspection status in source ledger",
                "files": entries}, indent=2), encoding="utf8")
chapter = ROOT/"chapters/ch18.html"
plan = ROOT/"research/ch18-plan.json"
data = json.loads(plan.read_text(encoding="utf8"))
data["freeze"] = {"html_sha256": hashlib.sha256(chapter.read_bytes()).hexdigest(),
                  "html_bytes": chapter.stat().st_size,
                  "validation": "research/ch18-validation.json",
                  "source_manifest": "research/ch18-source-manifest.json",
                  "independent_acceptance": False}
plan.write_text(json.dumps(data, indent=2)+"\n", encoding="utf8")
print(json.dumps(data["freeze"], indent=2))
