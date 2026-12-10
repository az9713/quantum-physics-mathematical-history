from pathlib import Path
from playwright.sync_api import sync_playwright
import json

root = Path(__file__).resolve().parents[2]
html = root / "book/chapters/ch39.html"
chromium = r"[local-home]\AppData\Local\ms-playwright\chromium-1200\chrome-win64\chrome.exe"
out = root / "book/research"
checks = {"file": str(html), "viewports": {}, "console_errors": [], "page_errors": [], "print": {}}

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, executable_path=chromium, args=["--allow-file-access-from-files"])
    for name, (width, height) in {"desktop": (1440, 1000), "mobile": (390, 844)}.items():
        page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
        page.on("console", lambda msg: checks["console_errors"].append(msg.text) if msg.type == "error" else None)
        page.on("pageerror", lambda error: checks["page_errors"].append(str(error)))
        page.goto(html.as_uri(), wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(2500)
        try:
            page.evaluate("MathJax.startup.promise")
        except Exception as error:
            checks.setdefault("mathjax_wait_errors", []).append(str(error))
        page.wait_for_timeout(1000)
        state = page.evaluate("""() => ({width:innerWidth,docWidth:document.documentElement.scrollWidth,bodyWidth:document.body.scrollWidth,height:document.documentElement.scrollHeight,mathJax:!!window.MathJax,mathContainers:document.querySelectorAll('mjx-container').length,mathErrors:document.querySelectorAll('mjx-merror').length,brokenImages:[...document.images].filter(x=>!x.complete||x.naturalWidth===0).map(x=>x.src),mainSections:document.querySelectorAll('main > section').length,solutions:[...document.querySelectorAll('details.solution')].length})""")
        checks["viewports"][name] = state
        page.screenshot(path=str(out / f"ch39-author-{name}.png"), full_page=True)
        if name == "desktop":
            page.emulate_media(media="print")
            print_state = page.evaluate("""() => {const d=[...document.querySelectorAll('details.solution')];d.forEach((x,i)=>x.open=i%2===0);const initial=d.map(x=>x.open);window.dispatchEvent(new Event('beforeprint'));const before=d.map(x=>x.open);window.dispatchEvent(new Event('afterprint'));const after=d.map(x=>x.open);return {initial,before,after,width:document.documentElement.scrollWidth,height:document.documentElement.scrollHeight,printMedia:matchMedia('print').matches}}""")
            pdf = str(out / "ch39-author-print.pdf")
            page.pdf(path=pdf, format="A4", print_background=True, prefer_css_page_size=True)
            checks["print"] = {"state": print_state, "pdf": pdf}
            page.emulate_media(media="screen")
        page.close()
    browser.close()

(out / "ch39-browser-check.json").write_text(json.dumps(checks, indent=2) + "\n", encoding="utf-8")
print(json.dumps(checks, indent=2))
