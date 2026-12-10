from pathlib import Path
import hashlib, json, re, subprocess
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
html = root / "chapters" / "ch70-s01.html"
raw = html.read_bytes()
text = raw.decode("utf-8")
soup = BeautifulSoup(text, "html.parser")
ids = [el.get("id") for el in soup.select("[id]")]
broken = []
for el in soup.select("[href], [src]"):
    link = el.get("href") or el.get("src") or ""
    if link.startswith(("http:", "https:", "data:")):
        continue
    target, _, fragment = link.partition("#")
    dest = (html.parent / target).resolve() if target else html
    if not dest.exists():
        broken.append(link)
    elif fragment and dest.suffix == ".html":
        other = BeautifulSoup(dest.read_text(encoding="utf-8"), "html.parser")
        if other.find(id=fragment) is None:
            broken.append(link)
assert len(ids) == len(set(ids)), "duplicate IDs"
assert not broken, f"broken local links: {broken}"
assert not any(ord(c) < 32 and c not in "\r\n\t" for c in text), "control bytes"
assert text.count(r"\(") == text.count(r"\)"), "inline delimiter count"
assert text.count(r"\[") == text.count(r"\]"), "display delimiter count"

outpdf = root / "research" / "ch70-s01-print-check.pdf"
result = {
    "sha256": hashlib.sha256(raw).hexdigest(),
    "duplicate_ids": 0,
    "broken_local": broken,
    "viewports": [],
    "print": {},
}
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe", headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
    page_errors = []
    page.on("pageerror", lambda exc: page_errors.append(str(exc)))
    page.goto(html.as_uri(), wait_until="load")
    page.evaluate("() => MathJax.startup.promise")
    for width in (1440, 390):
        page.set_viewport_size({"width": width, "height": 1000})
        page.wait_for_timeout(300)
        state = page.evaluate("""() => ({
          viewport: innerWidth,
          documentWidth: document.documentElement.scrollWidth,
          formulas: document.querySelectorAll('mjx-container').length,
          mathErrors: [...document.querySelectorAll('mjx-merror,[data-mjx-error]')].map(x=>x.textContent),
          images: [...document.images].map(i=>({src:i.getAttribute('src'),loaded:i.complete&&i.naturalWidth>0})),
          rawMath: [...document.querySelectorAll('p,li,summary,figcaption')].filter(e=>/\\\\\\\\(?:alpha|eta|partial|sum|sqrt|frac|mathrm|mathcal|cdot|gamma|delta|epsilon)/.test(e.textContent)).map(e=>e.textContent.slice(0,100))
        })""")
        page.screenshot(path=str(root / "research" / f"ch70-s01-reader-{width}.png"), full_page=True)
        result["viewports"].append(state)
    details = page.locator("details")
    mixed = [i % 2 == 0 for i in range(details.count())]
    for i, opened in enumerate(mixed):
        details.nth(i).evaluate("(el,v)=>el.open=v", opened)
    page.evaluate("window.dispatchEvent(new Event('beforeprint'))")
    before = [details.nth(i).evaluate("(el)=>el.open") for i in range(details.count())]
    page.evaluate("window.dispatchEvent(new Event('afterprint'))")
    restored = [details.nth(i).evaluate("(el)=>el.open") for i in range(details.count())]
    result["print"]["mixed_details_beforeprint_all_open"] = all(before)
    result["print"]["mixed_details_restored"] = restored == mixed
    for i in range(details.count()):
        details.nth(i).evaluate("(el)=>el.open=true")
    page.evaluate("window.dispatchEvent(new Event('beforeprint'))")
    page.pdf(path=str(outpdf), format="A4", print_background=True)
    page.evaluate("window.dispatchEvent(new Event('afterprint'))")
    browser.close()

textpdf = outpdf.with_suffix(".txt")
subprocess.run(["pdftotext", "-layout", str(outpdf), str(textpdf)], check=True)
pdftext = textpdf.read_text(encoding="utf-8", errors="replace")
required = [
    "Starting with (S01.6)",
    "Quotienting by this descendant",
    "rescale away the common nonzero",
    "With 24 species",
    "purely timelike gives norm",
]
result["print"]["pdf_sha256"] = hashlib.sha256(outpdf.read_bytes()).hexdigest()
result["print"]["pdf_bytes"] = outpdf.stat().st_size
result["print"]["required_solution_text"] = {phrase: phrase.casefold() in pdftext.casefold() for phrase in required}
result["print"]["text_pages"] = pdftext.count("\f")
assert not page_errors, page_errors
assert all(v["documentWidth"] == v["viewport"] for v in result["viewports"]), result["viewports"]
assert all(not v["mathErrors"] for v in result["viewports"]), result["viewports"]
assert all(all(im["loaded"] for im in v["images"]) for v in result["viewports"]), result["viewports"]
assert all(result["print"]["required_solution_text"].values()), result["print"]["required_solution_text"]
assert result["print"]["mixed_details_beforeprint_all_open"] and result["print"]["mixed_details_restored"], result["print"]
result["pageErrors"] = page_errors
result["status"] = "PASS"
(root / "research" / "ch70-s01-reader-check.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
