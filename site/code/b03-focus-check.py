from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch();page=b.new_page(viewport={'width':1440,'height':900});page.goto(Path('book/bridges/b03.html').resolve().as_uri());page.evaluate('MathJax.startup.promise');page.set_viewport_size({'width':390,'height':900});print(page.evaluate('''()=>{let a=[...document.querySelectorAll('mjx-container[display="true"]')].filter(x=>x.scrollWidth>x.clientWidth+1);return {long:a.length,nonfocusable:a.filter(x=>x.tabIndex<0||getComputedStyle(x).overflowX!=='auto').length}}'''));b.close()
