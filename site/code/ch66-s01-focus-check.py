from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch();page=b.new_page(viewport={'width':1440,'height':900});page.goto(Path('book/chapters/ch66-s01.html').resolve().as_uri());page.evaluate('MathJax.startup.promise');page.set_viewport_size({'width':390,'height':900});print(page.evaluate('''()=>[...document.querySelectorAll('mjx-container[display="true"]')].filter(x=>x.scrollWidth>x.clientWidth+1).map(x=>({innerTab:x.tabIndex,outerTab:x.parentElement.tabIndex,innerOverflow:getComputedStyle(x).overflowX,outerOverflow:getComputedStyle(x.parentElement).overflowX}))'''));b.close()
