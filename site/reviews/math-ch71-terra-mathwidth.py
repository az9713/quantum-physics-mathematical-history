from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(); page=b.new_page(viewport={'width':1440,'height':900}); page.goto(Path('book/chapters/ch71.html').resolve().as_uri()); page.evaluate('MathJax.startup.promise'); page.set_viewport_size({'width':390,'height':900}); print(page.evaluate('''()=>[...document.querySelectorAll('.c71-eq')].map(x=>({w:x.clientWidth,s:x.scrollWidth,tab:x.tabIndex,inner:x.firstElementChild?.scrollWidth,innerw:x.firstElementChild?.clientWidth})).filter(x=>x.inner>x.innerw+1).slice(0,3)'''));b.close()
