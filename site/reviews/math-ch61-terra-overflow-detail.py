from playwright.sync_api import sync_playwright
from pathlib import Path
import json
with sync_playwright() as p:
 b=p.chromium.launch(); page=b.new_page(viewport={'width':390,'height':900}); page.goto(Path('book/chapters/ch61.html').resolve().as_uri());page.evaluate('MathJax.startup.promise'); print(json.dumps(page.evaluate('''() => [...document.querySelectorAll('mjx-container[display="true"]')].filter(x=>x.scrollWidth>x.clientWidth+1).slice(0,3).map(x=>({w:x.clientWidth,sw:x.scrollWidth,overflow:getComputedStyle(x).overflowX,tab:x.tabIndex,parentOverflow:getComputedStyle(x.parentElement).overflowX,parentTab:x.parentElement.tabIndex,outer:x.outerHTML.slice(0,180)}))'''),indent=2)); b.close()
