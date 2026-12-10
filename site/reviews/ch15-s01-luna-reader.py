from pathlib import Path
import hashlib, json
import fitz
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "chapters" / "ch15-s01.html"
PREFIX = ROOT / "reviews" / "ch15-s01-luna"
EXPECTED = "445be0d551c005cc1698a4fae839488b21a5831dbce0d5474a186743448e35de"
START = hashlib.sha256(HTML.read_bytes()).hexdigest()
assert START == EXPECTED, START
result = {"html_hash_start": START, "views": []}

with sync_playwright() as p:
    browser = p.chromium.launch()
    for width in (1440, 390):
        page = browser.new_page(viewport={"width": width, "height": 900}, device_scale_factor=1)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("requestfailed", lambda r: errors.append(r.url))
        page.goto(HTML.as_uri(), wait_until="load")
        page.evaluate("MathJax.startup.promise")
        view = page.evaluate("""() => ({
          documentWidth:document.documentElement.scrollWidth, viewport:innerWidth,
          math:document.querySelectorAll('mjx-container').length,
          mathErrors:[...document.querySelectorAll('mjx-merror,[data-mml-node=merror]')].map(x=>x.textContent),
          brokenImages:[...document.images].filter(x=>!x.naturalWidth).map(x=>x.src),
          brokenAnchors:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash)
        })""")
        view["pageErrors"] = errors
        result["views"].append(view)
        page.screenshot(path=str(PREFIX.with_name(f"{PREFIX.name}-{width}.png")), full_page=True)
        if width == 1440:
            page.evaluate("document.querySelectorAll('.problem details').forEach((d,i)=>d.open=i%2===1)")
            before = page.locator(".problem details").evaluate_all("es=>es.map(e=>e.open)")
            pdf_path = PREFIX.with_name(PREFIX.name + "-print.pdf")
            page.pdf(path=str(pdf_path), prefer_css_page_size=True, print_background=True)
            after = page.locator(".problem details").evaluate_all("es=>es.map(e=>e.open)")
            result["details_before"] = before
            result["details_after"] = after
        page.close()
    browser.close()

pdf = fitz.open(pdf_path)
page_words = [page.get_text("words") for page in pdf]
all_text = " ".join(" ".join(page.get_text() for page in pdf).split())
solution_passages = [
    "Its norm squared is", "finite-rank truncations", "Formula (15S.13) gives",
]
result["print"] = {
    "pages": len(pdf),
    "wordsPerPage": [len(words) for words in page_words],
    "outsideSheetWords": [i + 1 for i, words in enumerate(page_words)
                          if any(w[0] < 0 or w[1] < 0 or w[2] > pdf[i].rect.width or w[3] > pdf[i].rect.height for w in words)],
    "solutionLabels": [f"Problem {i}." in all_text for i in range(1, 4)],
    "solutionPassages": [s in all_text for s in solution_passages],
    "pdfSha256": hashlib.sha256(pdf_path.read_bytes()).hexdigest(),
}
result["html_hash_end"] = hashlib.sha256(HTML.read_bytes()).hexdigest()
out = PREFIX.with_name(PREFIX.name + "-reader.json")
out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
