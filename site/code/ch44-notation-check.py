from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path('book').resolve()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True);page=b.new_page(viewport={'width':390,'height':900});page.goto((root/'chapters/ch44.html').as_uri(),wait_until='load');page.evaluate('() => MathJax.startup.promise');n=page.locator('#notation').locator('xpath=following-sibling::table[1]');print(n.evaluate('(x)=>({scrollWidth:x.scrollWidth,clientWidth:x.clientWidth,bounds:x.getBoundingClientRect().width})'));n.screenshot(path=str(root/'research/ch44-notation-390.png'));b.close()
