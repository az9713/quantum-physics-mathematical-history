from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as w:
 b=w.chromium.launch();p=b.new_page(viewport={'width':390,'height':900});p.goto(Path('book/bridges/b12-double-bubble.html').resolve().as_uri());p.evaluate('MathJax.startup.promise');
 for i,f in enumerate(p.locator('.figure-scroll').all()):
  f.focus();before=f.evaluate('(e)=>({left:e.scrollLeft,tab:e.tabIndex,width:e.clientWidth,scroll:e.scrollWidth,label:e.getAttribute("aria-label")})');[f.press('ArrowRight') for _ in range(12)];p.wait_for_timeout(300);after=f.evaluate('(e)=>e.scrollLeft');print(i,before,'after',after);f.evaluate('(e)=>e.scrollLeft=e.scrollWidth');f.screenshot(path=f'book/reviews/b12-double-bubble-terra-right-{i}.png')
 b.close()

