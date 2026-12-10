from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(); page=b.new_page(viewport={'width':1200,'height':900});page.goto(Path('book/chapters/ch51.html').resolve().as_uri());page.locator('figure').screenshot(path='book/research/ch51-figure-render.png');b.close()

