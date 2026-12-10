"""Browser, responsive-layout, local-link and print checks for de Broglie portrait."""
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
    url = base + "/book/lives/de_broglie.html"
    errors, failed = [], []
    result = {"url": url, "browser": "Playwright Chromium headless", "page_errors": errors,
              "failed_requests": failed}
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("requestfailed", lambda r: failed.append({"url": r.url, "error": r.failure})
                    if r.method != "HEAD" else None)
            response = await page.goto(url, wait_until="networkidle")
            result["http_status"] = response.status if response else None
            result["desktop_1440"] = await page.evaluate("""() => ({
              viewport: innerWidth, document: document.documentElement.scrollWidth,
              body: document.body.scrollWidth, paragraphs: document.querySelectorAll('p[id^=LDB]').length,
              images: document.querySelectorAll('img,picture,source').length,
              title: document.title,
              brokenFragments: [...document.querySelectorAll('a[href^="#"]')]
                .map(a=>a.getAttribute('href').slice(1)).filter(id=>!document.getElementById(id))
            })""")
            result["desktop_no_overflow"] = result["desktop_1440"]["document"] <= 1440
            result["local_link_responses"] = await page.evaluate("""async () => {
              const hrefs=[...new Set([...document.querySelectorAll('a[href^="../"]')].map(a=>a.href))];
              return await Promise.all(hrefs.map(async u=>{
                try {const r=await fetch(u,{method:'HEAD'}); return {url:u,status:r.status,ok:r.ok};}
                catch(e){return {url:u,error:String(e),ok:false};}
              }));
            }""")
            await page.screenshot(path=str(OUT / "life-debroglie-check-desktop-1440.png"), full_page=True)
            await page.locator('nav a[href="#sources"]').click()
            result["sources_navigation_hash"] = await page.evaluate("location.hash")
            await page.set_viewport_size({"width": 390, "height": 844})
            await page.goto(url, wait_until="networkidle")
            result["mobile_390"] = await page.evaluate("""() => {
              const t=document.querySelector('.table-scroll');
              return {viewport:innerWidth,document:document.documentElement.scrollWidth,
                body:document.body.scrollWidth,tableWidth:t?.clientWidth,tableScrollWidth:t?.scrollWidth,
                tableScrollsInternally:!!t && t.scrollWidth>t.clientWidth,
                images:document.querySelectorAll('img,picture,source').length};
            }""")
            result["mobile_no_overflow"] = result["mobile_390"]["document"] <= 390
            await page.screenshot(path=str(OUT / "life-debroglie-check-mobile-390.png"), full_page=True)
            await page.screenshot(path=str(OUT / "life-debroglie-check-mobile-390-viewport.png"), full_page=False)
            await page.locator('.table-scroll').screenshot(path=str(OUT / "life-debroglie-check-mobile-relationships.png"))
            await page.emulate_media(media="print")
            result["print_styles"] = await page.evaluate("""() => {
              const root=getComputedStyle(document.documentElement),body=getComputedStyle(document.body);
              return {rootColorScheme:root.colorScheme,rootBackground:root.backgroundColor,
                bodyBackground:body.backgroundColor,bodyColor:body.color};
            }""")
            await page.pdf(path=str(OUT / "life-debroglie-check-print.pdf"), format="Letter",
                           print_background=True, prefer_css_page_size=True)
            await browser.close()
        doc = fitz.open(OUT / "life-debroglie-check-print.pdf")
        result["print"] = {"format":"Letter","pages":len(doc),"text_chars":sum(len(pg.get_text()) for pg in doc)}
        for index, name in ((0,"life-debroglie-check-print-first.png"),
                            (len(doc)-1,"life-debroglie-check-print-last.png")):
            doc[index].get_pixmap(matrix=fitz.Matrix(1.25,1.25),alpha=False).save(str(OUT/name))
        result["print_last_page_text"] = doc[-1].get_text()[:1500]
        result["print_relationship_table_present"] = any("Victor de Broglie" in pg.get_text() for pg in doc)
        (OUT / "life-debroglie-browser-results.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
        print(json.dumps(result,indent=2))
    finally:
        server.shutdown()


if __name__ == "__main__":
    asyncio.run(main())
