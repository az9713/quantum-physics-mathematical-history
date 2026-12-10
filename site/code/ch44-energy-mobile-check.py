from playwright.sync_api import sync_playwright
from pathlib import Path
root=Path('book').resolve()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True);page=b.new_page(viewport={'width':390,'height':1000});page.goto((root/'chapters/ch44.html').as_uri(),wait_until='load');page.evaluate('() => MathJax.startup.promise');f=page.locator('figure').nth(1);print(f.evaluate('(x)=>({scrollWidth:x.scrollWidth,clientWidth:x.clientWidth,child:x.querySelector("img").getBoundingClientRect().width})'));f.screenshot(path=str(root/'research/ch44-energy-resolution-390-left.png'));f.evaluate('(x)=>x.scrollLeft=x.scrollWidth');f.screenshot(path=str(root/'research/ch44-energy-resolution-390-right.png'));b.close()
