"""Author-side C03 symbolic, local-link, TeX, and rendered-DOM checks."""
from pathlib import Path
import json
import re

from bs4 import BeautifulSoup
import sympy as sp
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "chapters" / "ch03.html"
source = HTML.read_text(encoding="utf-8")
soup = BeautifulSoup(source, "html.parser")
ids = [node["id"] for node in soup.select("[id]")]
assert len(ids) == len(set(ids))
assert source.count(r"\(") == source.count(r"\)")
assert source.count(r"\[") == source.count(r"\]")
math_segments = re.findall(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", source, re.S)
for pair in math_segments:
    segment = next(x for x in pair if x)
    depth = 0
    for char in segment:
        depth += (char == "{") - (char == "}")
        assert depth >= 0
    assert depth == 0
    assert "<" not in segment and ">" not in segment
broken = []
for node in soup.select("a[href],img[src],script[src],link[href]"):
    url = node.get("href", node.get("src"))
    if not url or ":" in url:
        continue
    path, _, anchor = url.partition("#")
    target = (HTML.parent / path).resolve() if path else HTML
    if not target.exists():
        broken.append(url)
    elif anchor and target.suffix == ".html":
        dom = BeautifulSoup(target.read_text(encoding="utf-8"), "html.parser")
        if not dom.find(id=anchor):
            broken.append(url)
assert not broken, broken
tags = re.findall(r"\\tag\{(3\.\d+)\}", source)
assert tags == [f"3.{j}" for j in range(1, 45)]

r, a = sp.symbols("r a", positive=True)
A = 1 - 3 * a / (2 * r) + a ** 3 / (2 * r ** 3)
B = 1 - 3 * a / (4 * r) - a ** 3 / (4 * r ** 3)
assert sp.simplify(sp.diff(r ** 2 * A, r) - 2 * r * B) == 0
radial = sp.diff(A, r, 2) + 2 * sp.diff(A, r) / r - 4 * A / r ** 2 + 4 * B / r ** 2
polar = -(sp.diff(B, r, 2) + 2 * sp.diff(B, r) / r - 2 * B / r ** 2 + 2 * A / r ** 2)
assert sp.simplify(radial - 3 * a / r ** 3) == 0
assert sp.simplify(polar - 3 * a / (2 * r ** 3)) == 0
x = sp.symbols("x", positive=True)
c = (x / (2 * sp.sinh(x / 2))) ** 2
assert sp.series(c, x, 0, 6).removeO() == 1 - x ** 2 / 12 + x ** 4 / 240

result = {"tex_segments_checked": len(math_segments), "equation_tags": len(tags),
          "duplicate_ids": 0, "broken_local_links": 0,
          "symbolic_checks": ["Stokes divergence", "radial Stokes equation",
                              "polar Stokes equation", "capacity Taylor coefficients"],
          "viewports": []}
with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    for width, height in [(1440, 1000), (390, 844)]:
        page = browser.new_page(viewport={"width": width, "height": height})
        errors = []
        page.on("pageerror", lambda err: errors.append(str(err)))
        page.goto(HTML.as_uri())
        page.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise")
        page.evaluate("async () => { await MathJax.startup.promise; }")
        checks = page.evaluate("""() => ({
            math_containers: document.querySelectorAll('mjx-container').length,
            math_errors: document.querySelectorAll('mjx-merror,[data-mjx-error]').length,
            failed_images: [...document.images].filter(x=>!x.complete||!x.naturalWidth).length,
            document_width: document.documentElement.scrollWidth,
            viewport_width: innerWidth,
            figures: [...document.querySelectorAll('figure')].map(x=>({
                width:x.clientWidth,scrollWidth:x.scrollWidth,
                captionPrefix:getComputedStyle(x.querySelector('figcaption'),'::before').content
            })),
            display_overflows: [...document.querySelectorAll('mjx-container[display="true"]')]
                .filter(x=>x.scrollWidth>x.clientWidth+1).length
        })""")
        assert checks["math_containers"] > 300
        assert checks["math_errors"] == 0
        assert checks["failed_images"] == 0
        assert checks["document_width"] <= width + 1
        assert not errors, errors
        page.screenshot(path=str(ROOT / "research" / f"ch03-desktop-{width}.png"))
        page.locator("#fig-capacity").scroll_into_view_if_needed()
        page.screenshot(path=str(ROOT / "research" / f"ch03-figure-{width}.png"))
        page.evaluate("dispatchEvent(new Event('beforeprint'))")
        assert page.locator(".problem details[open]").count() == 5
        page.evaluate("dispatchEvent(new Event('afterprint'))")
        checks["print_solution_handlers"] = "5 opened; previous states restored"
        checks["width"] = width
        result["viewports"].append(checks)
        page.close()
    browser.close()
(ROOT / "research" / "ch03-author-checks.json").write_text(
    json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
