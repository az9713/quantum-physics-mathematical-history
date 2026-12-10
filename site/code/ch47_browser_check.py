"""Render and inspect the C47 author draft at reader and print sizes."""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright
from urllib.parse import unquote
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[2]
HTML = ROOT / "book" / "chapters" / "ch47.html"
OUT = ROOT / "book" / "research"
CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")


def main():
    result = {"chapter": "C47", "draft": str(HTML), "viewports": []}
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True, executable_path=str(CHROME), args=["--allow-file-access-from-files"]
        )
        for label, width, height in [("1440", 1440, 1000), ("390", 390, 844)]:
            page = browser.new_page(viewport={"width": width, "height": height},
                                    device_scale_factor=1)
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.on("requestfailed", lambda request: errors.append(f"request failed: {request.url}: {request.failure}"))
            page.goto(HTML.as_uri(), wait_until="load")
            page.wait_for_function(
                "window.MathJax && MathJax.startup && MathJax.startup.promise"
            )
            page.evaluate("MathJax.startup.promise")
            page.wait_for_timeout(250)
            metrics = page.evaluate("""() => ({
              title: document.title,
              width: innerWidth,
              docWidth: document.documentElement.scrollWidth,
              bodyWidth: document.body.scrollWidth,
              displayMath: document.querySelectorAll('mjx-container[display="true"]').length,
              typesetContainers: document.querySelectorAll('mjx-container').length,
              unprocessedMathDelimiters: ['(', ')', '[', ']'].reduce((n, d) =>
                n + (document.body.innerText.split(String.fromCharCode(92) + d).length - 1), 0),
              mathMLerrorNodes: document.querySelectorAll('[data-mml-node="merror"]').length,
              redSvgErrorNodes: document.querySelectorAll('mjx-container svg [data-mml-node="merror"]').length,
              mathErrors: document.querySelectorAll('mjx-merror').length,
              brokenImages: [...document.images].filter(x => !x.complete || !x.naturalWidth).map(x => x.src),
              brokenLocalAnchors: [...document.querySelectorAll('a[href^="#"]')]
                .map(a => a.getAttribute('href')).filter(h => !document.getElementById(h.slice(1))),
              localFiles: [...document.querySelectorAll('a[href$=".json"],a[href$=".py"]')].map(a => a.href)
            })""")
            metrics["consoleErrors"] = errors
            def local_path(uri):
                raw = unquote(urlparse(uri).path)
                if len(raw) >= 3 and raw[0] == "/" and raw[2] == ":":
                    raw = raw[1:]
                return Path(raw)
            metrics["missingLocalFiles"] = [u for u in metrics.pop("localFiles") if not local_path(u).exists()]
            page.screenshot(path=str(OUT / f"ch47-opening-{label}.png"), full_page=False)
            for section in ["question", "local-potentials", "quantum-phase", "overlap",
                            "bundle", "angular-momentum", "worked", "sources"]:
                page.locator(f"#{section}").screenshot(
                    path=str(OUT / f"ch47-section-{section}-{label}.png")
                )
            page.locator("#patch-figure").screenshot(
                path=str(OUT / f"ch47-figure-{label}.png")
            )
            result["viewports"].append(metrics)
            page.close()
        page = browser.new_page(viewport={"width": 1100, "height": 900})
        page.goto(HTML.as_uri(), wait_until="load")
        page.emulate_media(media="print")
        page.pdf(path=str(OUT / "ch47-print-check.pdf"), format="A4",
                 print_background=True, prefer_css_page_size=True)
        result["print"] = {"pdf": "book/research/ch47-print-check.pdf",
                           "format": "A4", "print_media": True}
        browser.close()
    (OUT / "ch47-browser-check.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    from hashlib import sha256
    result["checksums"] = {
        "html_sha256": sha256(HTML.read_bytes()).hexdigest(),
        "figure_sha256": sha256((ROOT / "book" / "figures" / "ch47-patches.svg").read_bytes()).hexdigest(),
        "figure_data_sha256": sha256((ROOT / "book" / "research" / "ch47-figure-data.json").read_bytes()).hexdigest(),
    }
    (OUT / "ch47-browser-check.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
