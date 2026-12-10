"""Author structural/browser checks for the Rutherford life portrait."""
import hashlib
import json
from pathlib import Path

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "lives" / "rutherford.html"
OUTPUT = ROOT / "research" / "life-rutherford-validation.json"
source = PAGE.read_text(encoding="utf-8")
soup = BeautifulSoup(source, "html.parser")
ids = [e["id"] for e in soup.select("[id]")]
assert len(ids) == len(set(ids)), "duplicate IDs"
assert len(soup.select("h1")) == 1
assert not soup.select("img"), "No image was visually checked in this pass"
assert not any(ord(c) < 32 and c not in "\n\r\t" for c in source)
checked = []
for element in soup.select("a[href],link[href],script[src],img[src]"):
    target = element.get("href", element.get("src", ""))
    if target.startswith(("https://", "http://")):
        continue
    relative, _, anchor = target.partition("#")
    destination = (PAGE.parent / relative).resolve() if relative else PAGE
    if destination != OUTPUT:
        assert destination.exists(), str(destination)
    if anchor and destination.suffix == ".html":
        other = BeautifulSoup(destination.read_text(encoding="utf-8"), "html.parser")
        assert other.find(id=anchor), target
    checked.append(target)
result = {"status": "author_checks_passed_independent_history_review_pending",
          "manuscript": str(PAGE), "word_count_including_sources": len(soup.get_text(" ").split()),
          "html_ids": len(ids), "local_targets_resolved": len(checked),
          "references": len(soup.select(".references > li")), "embedded_images": 0,
          "browser": {}, "source_masters": []}
for path in sorted((ROOT / "research").glob("life-rutherford-*.pdf")):
    result["source_masters"].append({"file": path.name, "bytes": path.stat().st_size,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "inspection": "specified text passages only; no facsimile visual collation claimed"})
chrome = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
with sync_playwright() as pw:
    args = {"headless": True}
    if chrome.exists():
        args["executable_path"] = str(chrome)
    browser = pw.chromium.launch(**args)
    for label, width in [("desktop", 1200), ("mobile", 390)]:
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(PAGE.as_uri(), wait_until="load")
        stats = page.evaluate("""() => ({
            viewport:innerWidth, body_width:document.body.scrollWidth,
            title:document.title, headings:document.querySelectorAll('h2').length,
            background:getComputedStyle(document.body).backgroundColor,
            broken_internal:[...document.querySelectorAll('a[href^="#"]')]
                .filter(a=>!document.getElementById(a.getAttribute('href').slice(1))).length
        })""")
        stats["page_errors"] = errors
        assert stats["body_width"] <= width + 1, stats
        assert not errors and stats["broken_internal"] == 0, stats
        result["browser"][label] = stats
        page.close()
    browser.close()
OUTPUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps({k: v for k, v in result.items() if k != "source_masters"}, indent=2))
