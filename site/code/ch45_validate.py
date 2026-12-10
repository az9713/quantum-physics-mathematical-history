"""Author-side structural and desktop/mobile browser checks for Chapter 45."""
from pathlib import Path
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
import hashlib, json, re

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "chapters" / "ch45.html"
OUT = ROOT / "research"
source = PAGE.read_text(encoding="utf-8")
soup = BeautifulSoup(source, "html.parser")
ids = [x["id"] for x in soup.select("[id]")]
assert len(ids) == len(set(ids)), "duplicate HTML ids"
assert source.count(r"\(") == source.count(r"\)")
assert source.count(r"\[") == source.count(r"\]")
for match in re.finditer(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", source, re.S):
    tex = match.group(1) if match.group(1) is not None else match.group(2)
    depth = 0
    for char in tex:
        depth += (char == "{") - (char == "}")
        assert depth >= 0, "unbalanced TeX braces"
    assert depth == 0, "malformed TeX"
broken = []
for node in soup.select("a[href],img[src],script[src],link[href]"):
    url = node.get("href", node.get("src", ""))
    if not url or url.startswith(("https://", "http://", "mailto:")):
        continue
    path, _, anchor = url.partition("#")
    target = (PAGE.parent / path).resolve() if path else PAGE
    if not target.exists(): broken.append(url); continue
    if anchor and target.suffix == ".html":
        other = BeautifulSoup(target.read_text(encoding="utf-8"), "html.parser")
        if not other.find(id=anchor): broken.append(url)
assert not broken, broken
for href in [a.get("href", "") for a in soup.select("a[href]") if a.get("href", "").startswith("#")]:
    assert href[1:] in ids, href
report = {"sha256": hashlib.sha256(PAGE.read_bytes()).hexdigest(),
          "structure": {"ids": len(ids), "local_links": "all resolved",
                        "math_delimiters_and_braces": "balanced",
                        "solution_blocks": len(soup.select("details.solution"))},
          "browser": {}}
with sync_playwright() as p:
    candidates = [Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
                  Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe")]
    opts = {"headless": True}
    chrome = next((x for x in candidates if x.exists()), None)
    if chrome: opts["executable_path"] = str(chrome)
    browser = p.chromium.launch(**opts)
    for label, width in (("desktop", 1440), ("mobile", 390)):
        page = browser.new_page(viewport={"width": width, "height": 1000})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(PAGE.as_uri(), wait_until="load")
        page.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise")
        page.evaluate("async () => { await MathJax.startup.promise; await document.fonts.ready; }")
        stats = page.evaluate("""() => ({
          math: document.querySelectorAll('mjx-container').length,
          mathErrors: document.querySelectorAll('mjx-merror,[data-mjx-error]').length,
          imagesMissing: [...document.images].filter(i => !i.complete || !i.naturalWidth).length,
          documentWidth: document.documentElement.scrollWidth,
          viewport: innerWidth,
          equations: [...document.querySelectorAll('mjx-container[display="true"]')].length,
          solutions: document.querySelectorAll('details.solution').length,
          rawMathTextNodes: (() => { const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT), a=[]; let n; while(n=w.nextNode()){if(/\\[()[\]]/.test(n.nodeValue)) a.push(n.nodeValue.slice(0,120));} return a; })(),
          wideMath: [...document.querySelectorAll('mjx-container')].filter(e => e.scrollWidth > e.clientWidth+2 && e.clientWidth>0).map(e => ({width:e.scrollWidth,client:e.clientWidth,overflow:getComputedStyle(e).overflowX}))
        })""")
        stats["pageErrors"] = errors
        assert stats["math"] > 100 and stats["mathErrors"] == 0 and not stats["rawMathTextNodes"], stats
        assert stats["imagesMissing"] == 0 and stats["documentWidth"] <= width + 1, stats
        assert not errors, errors
        if label == "desktop":
            page.locator("figure > svg").screenshot(path=str(OUT / "ch45-cpt-figure.png"))
            clipped = page.evaluate("""() => {
              const svg=document.querySelector('figure > svg'), v=svg.viewBox.baseVal;
              return [...svg.querySelectorAll('text')].map(e=>{const b=e.getBBox();return {text:e.textContent,x:b.x,y:b.y,w:b.width,h:b.height}}).filter(b=>b.x<0||b.y<0||b.x+b.w>v.width||b.y+b.h>v.height);
            }""")
            assert not clipped, clipped
            stats["svgTextOutsideViewBox"] = clipped
        page.screenshot(path=str(OUT / f"ch45-{label}.png"), full_page=False)
        states = page.evaluate("""() => [...document.querySelectorAll('details.solution')].map((d,i)=>{d.open=i%2===0;return d.open})""")
        page.emulate_media(media="print")
        page.evaluate("dispatchEvent(new Event('beforeprint'))")
        stats["printSolutionBlocks"] = page.locator("details.solution[open]").count()
        stats["printHiddenParagraphs"] = page.evaluate("""() => [...document.querySelectorAll('details.solution p')].filter(e=>getComputedStyle(e).display==='none'||e.getClientRects().length===0).length""")
        assert stats["printSolutionBlocks"] == stats["solutions"]
        assert stats["printHiddenParagraphs"] == 0, stats
        page.evaluate("dispatchEvent(new Event('afterprint'))")
        stats["solutionStatesRestored"] = page.evaluate("""() => [...document.querySelectorAll('details.solution')].map(d=>d.open)""") == states
        assert stats["solutionStatesRestored"], stats
        report["browser"][label] = stats
        page.close()
    browser.close()
(OUT / "ch45-validation.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps(report, indent=2))


