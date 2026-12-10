from playwright.sync_api import sync_playwright
from pathlib import Path
import json
with sync_playwright() as p:
    b=p.chromium.launch()
    page=b.new_page(viewport={'width':390,'height':900})
    page.goto(Path('book/chapters/ch01-s01.html').resolve().as_uri())
    page.evaluate('MathJax.startup.promise')
    out=page.evaluate('''() => {let a=[...document.querySelectorAll('mjx-container[display="true"]')].filter(x=>x.scrollWidth>x.clientWidth+1);return {long:a.length,notAccessible:a.filter(x=>getComputedStyle(x).overflowX!="auto"||x.tabIndex<0).length}}''')
    print(json.dumps(out))
    b.close()
