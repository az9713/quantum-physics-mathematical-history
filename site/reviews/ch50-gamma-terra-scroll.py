from playwright.sync_api import sync_playwright
from pathlib import Path
p=Path('book/chapters/ch50.html').resolve()
with sync_playwright() as w:
 b=w.chromium.launch();page=b.new_page(viewport={'width':390,'height':900});page.goto(p.as_uri());page.evaluate('MathJax.startup.promise');f=page.locator('#gamma-cascade + p').count(); figs=page.locator('figure.c50-wide-figure'); fig=figs.first;fig.focus();print('figure',fig.evaluate('(e)=>({tabIndex:e.tabIndex,width:e.clientWidth,scrollWidth:e.scrollWidth,before:e.scrollLeft})'));[fig.press('ArrowRight') for _ in range(10)];page.wait_for_timeout(500);print('after ArrowRight',fig.evaluate('(e)=>e.scrollLeft'));fig.evaluate('(e)=>e.scrollLeft=e.scrollWidth');fig.screenshot(path='book/reviews/ch50-gamma-terra-right.png');print('end',fig.evaluate('(e)=>e.scrollLeft'));b.close()

