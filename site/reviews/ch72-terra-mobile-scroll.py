from playwright.sync_api import sync_playwright
from pathlib import Path
import json
p=Path('book/chapters/ch72.html').resolve()
with sync_playwright() as w:
 b=w.chromium.launch(headless=True,executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',args=['--allow-file-access-from-files']);pg=b.new_page(viewport={'width':390,'height':900});pg.goto(p.as_uri(),wait_until='load');pg.evaluate('MathJax.startup.promise')
 x=pg.evaluate('''()=>[...document.querySelectorAll('mjx-container[display="true"]')].map((m,i)=>{let a=m;while(a&&a.scrollWidth<=a.clientWidth+1)a=a.parentElement;if(!a)return null;const old=a.scrollLeft;a.scrollLeft=10000;const moved=a.scrollLeft;a.scrollLeft=old;return {index:i,tag:a.tagName,cls:a.className,client:a.clientWidth,scroll:a.scrollWidth,moved,overflow:getComputedStyle(a).overflowX}}).filter(Boolean)''');print(json.dumps(x,indent=2));b.close()
