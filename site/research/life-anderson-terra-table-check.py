from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(headless=True);p=b.new_page(viewport={'width':390,'height':900});p.goto(Path('book/lives/carl_anderson.html').resolve().as_uri());p.locator('.table-scroll').scroll_into_view_if_needed();print('before',p.locator('.table-scroll').evaluate('(e)=>({left:e.scrollLeft,width:e.clientWidth,full:e.scrollWidth})'));p.locator('.table-scroll').evaluate('(e)=>e.scrollLeft=e.scrollWidth');print('after',p.locator('.table-scroll').evaluate('(e)=>({left:e.scrollLeft,width:e.clientWidth,full:e.scrollWidth})'));p.screenshot(path='book/research/life-anderson-terra-mobile-table.png');b.close()
