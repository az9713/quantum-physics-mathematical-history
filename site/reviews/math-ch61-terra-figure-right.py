from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch();page=b.new_page(viewport={'width':390,'height':900});page.goto(Path('book/chapters/ch61.html').resolve().as_uri());page.evaluate('MathJax.startup.promise');sc=page.locator('.c61-plot-scroll');sc.evaluate('(e)=>e.scrollLeft=e.scrollWidth');sc.screenshot(path='book/reviews/math-ch61-terra-figure-right-390.png');print(sc.evaluate('(e)=>JSON.stringify({left:e.scrollLeft,view:e.clientWidth,total:e.scrollWidth,tab:e.tabIndex})'));b.close()
