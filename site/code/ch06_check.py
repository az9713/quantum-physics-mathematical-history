"""Author-side C06 local links, math delimiters, symbolic identities and DOM."""
from pathlib import Path
import json
import re

from bs4 import BeautifulSoup
import sympy as sp
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "chapters" / "ch06.html"
source = HTML.read_text(encoding="utf-8")
soup = BeautifulSoup(source, "html.parser")
ids = [node["id"] for node in soup.select("[id]")]
assert len(ids) == len(set(ids))
assert len(re.findall(r"(?<!\\)\\\(", source)) == len(re.findall(r"(?<!\\)\\\)", source))
assert len(re.findall(r"(?<!\\)\\\[", source)) == len(re.findall(r"(?<!\\)\\\]", source))
math_segments = re.findall(r"(?<!\\)\\\((.*?)(?<!\\)\\\)|(?<!\\)\\\[(.*?)(?<!\\)\\\]", source, re.S)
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
tags = re.findall(r"\\tag\{(6\.\d+)\}", source)
assert tags == [f"6.{j}" for j in range(1, 52)]

a, b, p, z, hbar, m, kap = sp.symbols("a b p z hbar m kap", positive=True)
energy = p*hbar**2/(2*m*a**2) + kap*(z**2/(2*b) - 2*p*z/sp.sqrt(a*a+b*b))
sring = sp.symbols("S", nonnegative=True)
energy += kap*p*sring/a
u = sp.symbols("u", positive=True)
force = 2*z/(1+u*u)**sp.Rational(3,2) - sring
substitutions = {hbar**2: m*kap*a*force, b: u*a}
haa = sp.diff(energy, a, 2).subs(substitutions) / (p*kap/a**3)
hab = sp.diff(energy, a, b).subs(substitutions) / (p*kap/a**3)
assert sp.factor(haa - (2*z*(1+4*u*u)/(1+u*u)**sp.Rational(5,2)-sring)) == 0
assert sp.factor(hab + 6*z*u/(1+u*u)**sp.Rational(5,2)) == 0
hbb = 6*z/(1+u*u)**sp.Rational(5,2)
assert sp.factor(haa*hbb-hab**2-6*z*force/(1+u*u)**sp.Rational(5,2)) == 0
r, length = sp.symbols("r length", positive=True)
psi = sp.exp(-r/length)
lap = sp.diff(r*r*sp.diff(psi,r),r)/(r*r)
assert sp.simplify(lap/psi - (1/length**2-2/(length*r))) == 0
ell, strength = sp.symbols("ell strength", positive=True)
expo = sp.symbols("s", positive=True)
veff = ell**2/(2*m*r*r)-strength/r**expo
curvature = sp.diff(veff,r,2).subs(ell**2,m*expo*strength*r**(2-expo))
assert sp.simplify(curvature-expo*(2-expo)*strength/r**(expo+2)) == 0

result = {"tex_segments_checked": len(math_segments), "equation_tags": len(tags),
          "duplicate_ids": 0, "broken_local_links": 0,
          "symbolic_checks": ["molecular radius curvature", "molecular mixed curvature",
                              "molecular Hessian determinant", "radial exponential Laplacian",
                              "power-law radial stability"], "viewports": []}
with sync_playwright() as play:
    browser = play.chromium.launch(channel="msedge", headless=True)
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
                id:x.id,width:x.clientWidth,scrollWidth:x.scrollWidth,
                captionPrefix:getComputedStyle(x.querySelector('figcaption'),'::before').content
            })),
            display_overflows: [...document.querySelectorAll('mjx-container[display="true"]')]
                .filter(x=>x.scrollWidth>x.clientWidth+1).length
        })""")
        assert checks["math_containers"] > 400
        assert checks["math_errors"] == 0
        assert checks["failed_images"] == 0
        assert checks["document_width"] <= width + 1
        assert not errors, errors
        page.screenshot(path=str(ROOT / "research" / f"ch06-opening-{width}.png"))
        for anchor in ["fig-document", "fig-levels", "fig-rings", "fig-molecule"]:
            page.locator(f"#{anchor}").scroll_into_view_if_needed()
            page.screenshot(path=str(ROOT / "research" / f"ch06-{anchor}-{width}.png"))
        page.evaluate("dispatchEvent(new Event('beforeprint'))")
        assert page.locator(".problem details[open]").count() == 6
        page.evaluate("dispatchEvent(new Event('afterprint'))")
        assert page.locator(".problem details[open]").count() == 0
        checks["print_solution_handlers"] = "6 opened; previous closed states restored"
        checks["width"] = width
        result["viewports"].append(checks)
        page.close()
    browser.close()
(ROOT / "research" / "ch06-author-checks.json").write_text(
    json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
