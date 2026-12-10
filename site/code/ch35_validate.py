"""C35 author-side structural, MathJax, responsive and print checks."""
import json
from pathlib import Path
import re

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "chapters" / "ch35.html"
OUT = ROOT / "research"
source = PAGE.read_text(encoding="utf-8")
soup = BeautifulSoup(source, "html.parser")
ids = [tag["id"] for tag in soup.select("[id]")]
assert len(ids) == len(set(ids)), "Duplicate IDs"
equations = re.findall(r"\\tag\{([^}]+)\}", source)
assert equations == [f"35.{i}" for i in range(1, 57)], equations
maths = re.findall(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", source, re.S)
assert len(maths) > 250
for pair in [(("\\("), ("\\)")), (("\\["), ("\\]"))]:
    assert source.count(pair[0]) == source.count(pair[1]), pair
for pair in maths:
    content = next(part for part in pair if part)
    assert "<" not in content and ">" not in content, content
    assert content.count("{") == content.count("}"), content
    assert not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", content)
broken = []
for link in soup.select("[href], [src]"):
    target = link.get("href", link.get("src", ""))
    if target.startswith(("http://", "https://")):
        continue
    path, _, anchor = target.partition("#")
    destination = (PAGE.parent / path).resolve() if path else PAGE
    if not destination.exists():
        broken.append(target)
    elif anchor and destination.suffix == ".html":
        other = BeautifulSoup(destination.read_text(encoding="utf-8"), "html.parser")
        if not other.find(id=anchor):
            broken.append(target)
assert not broken, broken
chrome_candidates = [
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
]
chrome = next(p for p in chrome_candidates if p.exists())
result = {"structural": {"unique_ids": len(ids), "numbered_equations": len(equations),
                         "math_segments": len(maths), "broken_local_links": broken},
          "browser": {}, "svg": {}}
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=True, executable_path=str(chrome))
    for label, width in [("desktop", 1440), ("mobile", 390)]:
        page = browser.new_page(viewport={"width": width, "height": 980})
        errors = []
        page.on("pageerror", lambda err: errors.append(str(err)))
        page.goto(PAGE.as_uri(), wait_until="load")
        page.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise")
        page.evaluate("async()=>{await MathJax.startup.promise;await document.fonts.ready;}")
        stats = page.evaluate("""()=>({
            math_containers:document.querySelectorAll('mjx-container').length,
            math_errors:document.querySelectorAll('mjx-merror,[data-mjx-error]').length,
            document_width:document.documentElement.scrollWidth,
            body_width:document.body.scrollWidth,
            viewport:innerWidth,
            missing_images:[...document.images].filter(i=>!i.complete||!i.naturalWidth).length,
            solutions:document.querySelectorAll('details.solution').length,
            open_before:[...document.querySelectorAll('details')].map(d=>d.open),
            figure_prefix:getComputedStyle(document.querySelector('figcaption'),':before').content,
            wide_math:[...document.querySelectorAll('mjx-container')]
              .filter(e=>e.scrollWidth>e.clientWidth+2&&e.clientWidth>0)
              .map(e=>{e.scrollLeft=e.scrollWidth;let ok=e.scrollLeft>0;e.scrollLeft=0;
                return {scrollable:ok,overflow:getComputedStyle(e).overflowX};})
        })""")
        stats["page_errors"] = errors
        assert stats["math_containers"] > 250, stats
        assert stats["math_errors"] == stats["missing_images"] == 0, stats
        assert stats["document_width"] <= width + 1, stats
        assert stats["body_width"] <= width + 1, stats
        assert not errors, errors
        assert all(v["scrollable"] for v in stats["wide_math"]), stats
        page.screenshot(path=str(OUT / f"ch35-{label}-opening.png"))
        if label == "desktop":
            for index, figure in enumerate(page.locator("figure").all(), 1):
                figure.screenshot(path=str(OUT / f"ch35-figure{index}-browser.png"))
            page.locator("#circle-theorem").screenshot(
                path=str(OUT / "ch35-bulk-theorem-browser.png"))
        page.emulate_media(media="print")
        page.evaluate("dispatchEvent(new Event('beforeprint'))")
        stats["print_open"] = page.locator("details[open]").count()
        assert stats["print_open"] == stats["solutions"] == 7
        assert page.locator(".solution").evaluate_all(
            "es=>es.every(e=>getComputedStyle(e).display!=='none')")
        if label == "desktop":
            page.pdf(path=str(OUT / "ch35-print-check.pdf"), format="A4",
                     margin={"top": "16mm", "bottom": "16mm",
                             "left": "16mm", "right": "16mm"},
                     print_background=False)
        page.evaluate("dispatchEvent(new Event('afterprint'))")
        stats["open_after"] = page.locator("details").evaluate_all("es=>es.map(e=>e.open)")
        assert stats["open_after"] == stats["open_before"]
        result["browser"][label] = stats
        page.close()
    for filename in ["ch35-circle.svg", "ch35-density.svg", "ch35-order.svg", "ch35-transfer.svg"]:
        page = browser.new_page(viewport={"width": 1500, "height": 800})
        page.goto((ROOT / "figures" / filename).as_uri(), wait_until="load")
        svg = page.evaluate("""()=>{const s=document.querySelector('svg');
            const v=s.viewBox.baseVal; const all=[...s.querySelectorAll('text')];
            return {viewBox:[v.x,v.y,v.width,v.height],text_count:all.length,
              outside:all.map(e=>{let b=e.getBBox(),m=s.getCTM().inverse().multiply(e.getCTM());
                let ps=[[b.x,b.y],[b.x+b.width,b.y],[b.x,b.y+b.height],
                  [b.x+b.width,b.y+b.height]].map(([x,y])=>new DOMPoint(x,y).matrixTransform(m));
                let xs=ps.map(p=>p.x),ys=ps.map(p=>p.y);
                return {text:e.textContent,x:Math.min(...xs),y:Math.min(...ys),
                  w:Math.max(...xs)-Math.min(...xs),h:Math.max(...ys)-Math.min(...ys)};})
                .filter(b=>b.x<v.x-.5||b.y<v.y-.5||b.x+b.w>v.x+v.width+.5
                  ||b.y+b.h>v.y+v.height+.5)};}""")
        assert not svg["outside"], svg
        assert svg["text_count"] > 5
        page.screenshot(path=str(OUT / filename.replace(".svg", "-browser.png")))
        result["svg"][filename] = svg
        page.close()
    result["print_layout"] = {}
    for width in [794, 673]:
        page = browser.new_page(viewport={"width": 1440, "height": 1000})
        page.goto(PAGE.as_uri(), wait_until="load")
        page.evaluate("async()=>{await MathJax.startup.promise;await document.fonts.ready;}")
        page.emulate_media(media="print")
        page.set_viewport_size({"width": width, "height": 1000})
        page.evaluate("dispatchEvent(new Event('beforeprint'))")
        fit = page.evaluate("""()=>({document_width:document.documentElement.scrollWidth,viewport:innerWidth,
          oversized:[...document.querySelectorAll('mjx-container[display=true]>svg')].map(s=>{
            let r=s.getBoundingClientRect(),p=s.parentElement.getBoundingClientRect(),g=s.querySelector('g');
            let bb=g.getBBox(),m=g.getScreenCTM();
            let ps=[[bb.x,bb.y],[bb.x+bb.width,bb.y],[bb.x,bb.y+bb.height],[bb.x+bb.width,bb.y+bb.height]]
              .map(([x,y])=>new DOMPoint(x,y).matrixTransform(m));
            let xs=ps.map(p=>p.x);return {width:r.width,parent:p.width,left:Math.min(...xs)-p.left,
              right:Math.max(...xs)-p.left};})
            .filter(x=>x.width>x.parent+1||x.left< -2||x.right>x.parent+2)})""")
        assert fit["document_width"] <= width+1 and not fit["oversized"], fit
        result["print_layout"][str(width)] = fit
        page.close()
    browser.close()
import fitz
pdf = fitz.open(OUT / "ch35-print-check.pdf")
pdf_text = "\n".join(p.get_text() for p in pdf)
assert "Problem 35.7" in pdf_text
assert "Problem 35.1" in pdf_text
result["print_pdf"] = {"pages": len(pdf), "first_and_last_problem_present": True}
pdf[0].get_pixmap(matrix=fitz.Matrix(1, 1)).save(str(OUT / "ch35-print-first.png"))
last_problem_page = next(p for p in pdf if "Problem 35.7" in p.get_text())
last_problem_page.get_pixmap(matrix=fitz.Matrix(1, 1)).save(
    str(OUT / "ch35-print-last-problem.png"))
(OUT / "ch35-validation.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps({"structural": result["structural"],
                  "browser": {k: {"math_containers": v["math_containers"],
                                   "math_errors": v["math_errors"],
                                   "document_width": v["document_width"],
                                   "viewport": v["viewport"],
                                   "missing_images": v["missing_images"],
                                   "print_open": v["print_open"],
                                   "restored": v["open_before"] == v["open_after"],
                                   "wide_math_scrollable": all(
                                       x["scrollable"] for x in v["wide_math"])}
                              for k, v in result["browser"].items()},
                  "svg": result["svg"], "print_pdf": result["print_pdf"]}, indent=2))
