from playwright.sync_api import sync_playwright
from pathlib import Path
import json
with sync_playwright() as p:
 b=p.chromium.launch();page=b.new_page(viewport={'width':718,'height':1000});page.goto(Path('book/chapters/ch01-s01.html').resolve().as_uri());page.evaluate('MathJax.startup.promise');page.emulate_media(media='print');out=page.evaluate('''() => [...document.querySelectorAll('mjx-container[display="true"]')].filter(x=>x.scrollWidth>x.clientWidth+2).map(x=>({width:x.clientWidth,scroll:x.scrollWidth,prior:x.previousElementSibling?.innerText.slice(0,180),svg:x.querySelector('svg')?.getAttribute('viewBox'),tag:x.querySelector('[data-mml-node="mtext"]')?.textContent}))''');print(json.dumps(out,indent=2));b.close()

