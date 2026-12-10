from pathlib import Path
import hashlib, json
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
CASES = {
    "c196": (ROOT / "research" / "b12-author-freeze-c1963893.html", "c196389398394bfa6174705a5bcb0627abb5c024e3473c1cee98586cc220f117"),
    "59314a28": (ROOT / "research" / "b12-author-freeze-59314a28.html", "59314a28e7c8df87dd7238bff0c65d58123d27ce3a635a57362cacd19445094f"),
}

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

results = {}
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe", headless=True)
    for name, (target, expected) in CASES.items():
        actual = sha(target)
        assert actual == expected, (name, actual, expected)
        case = {"sha256": actual, "viewports": {}, "pageErrors": []}
        for width in (1440, 390):
            page = browser.new_page(viewport={"width": width, "height": 900}, device_scale_factor=1)
            page.on("pageerror", lambda error, c=case: c["pageErrors"].append(str(error)))
            page.goto(target.as_uri(), wait_until="load")
            page.evaluate("() => MathJax.startup.promise")
            page.wait_for_timeout(100)
            state = page.evaluate("""() => {
              const all=[...document.querySelectorAll('mjx-container[display="true"]')];
              const wide=all.filter(e=>e.scrollWidth>e.clientWidth+1);
              const note=document.querySelector('.math-scroll-note');
              const first=wide[0];
              return {documentWidth:document.documentElement.scrollWidth, viewport:innerWidth,
                math:document.querySelectorAll('mjx-container').length, display:all.length,
                wide:wide.length, labelled:wide.filter(e=>e.tabIndex===0&&e.getAttribute('role')==='region'&&e.getAttribute('aria-label')).length,
                noteDisplay:note?getComputedStyle(note).display:'absent',
                firstWide:first?{index:all.indexOf(first),tag:first.querySelector('.tag')?.innerText||'',scrollWidth:first.scrollWidth,clientWidth:first.clientWidth,tabIndex:first.tabIndex,role:first.getAttribute('role')}:null,
                overflowX:first?getComputedStyle(first).overflowX:null,
                figureLoaded:[...document.images].map(i=>({src:i.getAttribute('src'),loaded:i.complete&&i.naturalWidth>0}))};
            }""")
            if width == 390 and state["wide"]:
                eq = page.locator('mjx-container[display="true"]').nth(state['firstWide']['index'])
                eq.focus()
                for _ in range(8): eq.press("ArrowRight")
                state["keyboardMoved"] = eq.evaluate("e=>e.scrollLeft>0")
            page.screenshot(path=str(ROOT / "research" / f"history-b12-luna-{name}-{width}.png"), full_page=True)
            case["viewports"][str(width)] = state
            page.close()
        print_page = browser.new_page(viewport={"width": 794, "height": 1123})
        print_page.goto(target.as_uri(), wait_until="load")
        print_page.evaluate("() => MathJax.startup.promise")
        pdf_path = ROOT / "research" / f"history-b12-luna-{name}-print.pdf"
        print_page.pdf(path=str(pdf_path), format="A4", print_background=True)
        print_page.close()
        results[name] = case
    browser.close()

out = ROOT / "research" / "history-b12-luna-successor-reader.json"
out.write_text(json.dumps(results, indent=2), encoding="utf-8")
print(json.dumps(results, indent=2))
