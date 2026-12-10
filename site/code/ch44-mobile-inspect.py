from playwright.sync_api import sync_playwright
from pathlib import Path
root=Path('book').resolve()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True);page=b.new_page(viewport={'width':390,'height':1000});page.goto((root/'chapters/ch44.html').as_uri());page.evaluate('() => MathJax.startup.promise');f=page.locator('figure').first;print(f.evaluate('(x)=>({scrollWidth:x.scrollWidth,clientWidth:x.clientWidth,child:x.querySelector("img").getBoundingClientRect().width})'));f.evaluate('(x)=>x.scrollLeft=x.scrollWidth');f.screenshot(path=str(root/'research/ch44-figure-390-right.png'));b.close()
