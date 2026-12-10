"""Browser/layout/print checks for the Jordan life page. Own-prefix artifact."""
from __future__ import annotations

import asyncio
import json
import os
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import fitz
from playwright.async_api import async_playwright


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "book" / "research"


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


async def main():
    os.chdir(ROOT)
    server = ThreadingHTTPServer(("127.0.0.1", 0), QuietHandler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"[local-preview]:{server.server_address[1]}"
    url = base + "/book/lives/jordan.html"
    errors = []
    failed_requests = []
    results = {"url": url, "browser": "Playwright Chromium headless", "page_errors": errors,
               "failed_requests": failed_requests}
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("requestfailed", lambda r: failed_requests.append({"url": r.url, "error": r.failure})
                    if r.method != "HEAD" else None)
            response = await page.goto(url, wait_until="networkidle")
            results["http_status"] = response.status if response else None
            results["desktop_1440"] = await page.evaluate("""() => ({
              viewport: innerWidth, document: document.documentElement.scrollWidth,
              body: document.body.scrollWidth, paragraphs: document.querySelectorAll('p[id^=LJ]').length,
              imageElements: document.querySelectorAll('img,picture,source').length,
              title: document.title,
              brokenFragments: [...document.querySelectorAll('a[href^="#"]')]
                .map(a=>a.getAttribute('href').slice(1)).filter(id=>!document.getElementById(id)),
              localTargets: [...document.querySelectorAll('a[href^="../"]')].map(a=>a.getAttribute('href'))
            })""")
            results["desktop_no_horizontal_overflow"] = results["desktop_1440"]["document"] <= 1440
            results["desktop_local_link_responses"] = await page.evaluate("""async () => {
              const hrefs=[...new Set([...document.querySelectorAll('a[href^=\"../\"]')]
                .map(a=>a.href))];
              return await Promise.all(hrefs.map(async url => {
                try { const r=await fetch(url,{method:'HEAD'}); return {url,status:r.status,ok:r.ok}; }
                catch(e) { return {url,error:String(e)}; }
              }));
            }""")
            await page.screenshot(path=str(OUT / "life-jordan-check-desktop-1440.png"), full_page=True)
            await page.locator('nav a[href="#sources"]').click()
            results["sources_nav_hash"] = await page.evaluate("location.hash")

            await page.set_viewport_size({"width": 390, "height": 844})
            await page.goto(url, wait_until="networkidle")
            results["mobile_390"] = await page.evaluate("""() => {
              const t=document.querySelector('.table-scroll');
              return {viewport:innerWidth, document:document.documentElement.scrollWidth,
                body:document.body.scrollWidth, tableScrollerWidth:t?.clientWidth,
                tableScrollWidth:t?.scrollWidth, tableScrollsInternally:!!t && t.scrollWidth>t.clientWidth,
                imageElements:document.querySelectorAll('img,picture,source').length};
            }""")
            results["mobile_no_page_overflow"] = results["mobile_390"]["document"] <= 390
            await page.screenshot(path=str(OUT / "life-jordan-check-mobile-390.png"), full_page=True)
            await page.screenshot(path=str(OUT / "life-jordan-check-mobile-390-viewport.png"), full_page=False)
            await page.locator(".table-scroll").screenshot(path=str(OUT / "life-jordan-check-mobile-relationship.png"))

            await page.emulate_media(media="print")
            results["print_styles"] = await page.evaluate("""() => {
              const root=getComputedStyle(document.documentElement), body=getComputedStyle(document.body);
              return {rootColorScheme:root.colorScheme, rootBackground:root.backgroundColor,
                bodyBackground:body.backgroundColor, bodyColor:body.color};
            }""")
            await page.pdf(path=str(OUT / "life-jordan-check-print.pdf"), format="Letter",
                           print_background=True, prefer_css_page_size=True)
            await browser.close()
        pdf_path = OUT / "life-jordan-check-print.pdf"
        doc = fitz.open(pdf_path)
        results["print"] = {"format": "Letter", "pages": len(doc), "text_chars": sum(len(p.get_text()) for p in doc)}
        for page_no, name in ((0, "life-jordan-check-print-first.png"),
                              (len(doc)-1, "life-jordan-check-print-last.png")):
            pix = doc[page_no].get_pixmap(matrix=fitz.Matrix(1.25, 1.25), alpha=False)
            pix.save(str(OUT / name))
        review_pages = {}
        for page_no, terms, name in (
            (i, ("parents",), "life-jordan-check-print-family-claim.png")
            for i, p in enumerate(doc) if "parents" in p.get_text().lower()
        ):
            review_pages[name] = page_no + 1
            doc[page_no].get_pixmap(matrix=fitz.Matrix(1.25, 1.25), alpha=False).save(str(OUT / name))
        for page_no, terms, name in (
            (i, ("Hoffmann",), "life-jordan-check-print-war-claim.png")
            for i, p in enumerate(doc) if "Hoffmann" in p.get_text().lower()
        ):
            review_pages[name] = page_no + 1
            doc[page_no].get_pixmap(matrix=fitz.Matrix(1.25, 1.25), alpha=False).save(str(OUT / name))
        results["print_review_pages"] = review_pages
        results["print_first_page_text"] = doc[0].get_text()[:350]
        results["print_last_page_text"] = doc[-1].get_text()[-350:]
        (OUT / "life-jordan-browser-results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
        print(json.dumps(results, indent=2))
    finally:
        server.shutdown()
        server.server_close()


asyncio.run(main())
