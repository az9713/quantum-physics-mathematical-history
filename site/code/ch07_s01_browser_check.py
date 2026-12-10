"""Render the C07-S01 supplement at desktop, mobile, and print sizes."""

from __future__ import annotations

import json
from hashlib import sha256
from pathlib import Path
from urllib.parse import unquote, urlparse

from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parents[2]
HTML = ROOT / "book" / "chapters" / "ch07-s01.html"
RESEARCH = ROOT / "book" / "research"
CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")


def local_path(uri: str) -> Path:
    raw = unquote(urlparse(uri).path)
    if len(raw) >= 3 and raw[0] == "/" and raw[2] == ":":
        raw = raw[1:]
    return Path(raw)


def main() -> None:
    result = {"chapter": "C07-S01", "draft": str(HTML), "viewports": []}
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=True,
            executable_path=str(CHROME),
            args=["--allow-file-access-from-files"],
        )
        for label, width, height in [("1440", 1440, 1000), ("390", 390, 844)]:
            page = browser.new_page(
                viewport={"width": width, "height": height}, device_scale_factor=1
            )
            errors: list[str] = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.on("requestfailed", lambda req: errors.append(
                f"request failed: {req.url}: {req.failure}"
            ))
            page.goto(HTML.as_uri(), wait_until="load")
            page.wait_for_function(
                "window.MathJax && MathJax.startup && MathJax.startup.promise"
            )
            page.evaluate("MathJax.startup.promise")
            page.wait_for_timeout(250)
            metrics = page.evaluate("""() => ({
              title: document.title,
              h1Count: document.querySelectorAll('h1').length,
              mainCount: document.querySelectorAll('main').length,
              headings: [...document.querySelectorAll('h1,h2')].map(e => e.textContent.trim()),
              width: innerWidth,
              docWidth: document.documentElement.scrollWidth,
              bodyWidth: document.body.scrollWidth,
              displayMath: document.querySelectorAll('mjx-container[display="true"]').length,
              typesetContainers: document.querySelectorAll('mjx-container').length,
              rawMathDelimiters: ['(', ')', '[', ']'].reduce((n, d) =>
                n + (document.body.innerText.split(String.fromCharCode(92) + d).length - 1), 0),
              mathMLerrors: document.querySelectorAll('[data-mml-node="merror"]').length,
              svgErrors: document.querySelectorAll('mjx-container svg [data-mml-node="merror"]').length,
              mjxErrors: document.querySelectorAll('mjx-merror').length,
              mathErrorText: [...document.querySelectorAll('[data-mml-node="merror"]')]
                .map(e => e.textContent),
              brokenImages: [...document.images].filter(im => !im.complete || !im.naturalWidth)
                .map(im => im.src),
              brokenFragments: [...document.querySelectorAll('a[href*="#"]')]
                .map(a => new URL(a.href, location.href))
                .filter(u => u.protocol === 'file:' && u.hash &&
                  u.pathname === location.pathname &&
                  !document.getElementById(decodeURIComponent(u.hash.slice(1))))
                .map(u => u.hash),
              localTargets: [...document.querySelectorAll('a[href]')]
                .map(a => a.href).filter(u => new URL(u).protocol === 'file:')
            })""")
            metrics["consoleErrors"] = errors
            metrics["missingLocalFiles"] = [
                uri for uri in metrics.pop("localTargets") if not local_path(uri).exists()
            ]
            page.screenshot(path=str(RESEARCH / f"ch07-s01-reader-{label}.png"),
                            full_page=True)
            page.screenshot(path=str(RESEARCH / f"ch07-s01-viewport-{label}.png"))
            page.locator("figure").screenshot(
                path=str(RESEARCH / f"ch07-s01-figure-{label}.png")
            )
            result["viewports"].append(metrics)
            page.close()

        page = browser.new_page(viewport={"width": 1100, "height": 900})
        page.goto(HTML.as_uri(), wait_until="load")
        page.emulate_media(media="print")
        page.pdf(path=str(RESEARCH / "ch07-s01-print-check.pdf"), format="A4",
                 print_background=True, prefer_css_page_size=True)
        result["print"] = {"path": "book/research/ch07-s01-print-check.pdf",
                           "format": "A4", "print_media": True}
        browser.close()

    result["checksums"] = {
        "html_sha256": sha256(HTML.read_bytes()).hexdigest(),
        "figure_sha256": sha256(
            (ROOT / "book" / "figures" / "ch07-s01-turning-points.svg").read_bytes()
        ).hexdigest(),
        "figure_data_sha256": sha256(
            (RESEARCH / "ch07-s01-figure-data.json").read_bytes()
        ).hexdigest(),
    }
    (RESEARCH / "ch07-s01-browser-check.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
