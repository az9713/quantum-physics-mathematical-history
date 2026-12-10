from pathlib import Path
from playwright.sync_api import sync_playwright
f=Path('book/chapters/ch40.html').resolve()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
 page=b.new_page(viewport={'width':1440,'height':900});page.goto(f.as_uri());page.evaluate('MathJax.startup.promise');page.locator('#fig-ch40-mode-transfer').scroll_into_view_if_needed();page.locator('#fig-ch40-mode-transfer').screenshot(path='book/research/math-ch40-terra-figure.png');b.close()
