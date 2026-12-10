from playwright.sync_api import sync_playwright
from pathlib import Path
import json
with sync_playwright() as w:
 b=w.chromium.launch(headless=True,executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',args=['--allow-file-access-from-files']);pg=b.new_page();pg.goto(Path('book/chapters/ch62.html').resolve().as_uri());pg.evaluate('MathJax.startup.promise')
 a=pg.evaluate('''()=>[...document.querySelectorAll('mjx-container *')].filter(x=>getComputedStyle(x).color==='rgb(255, 0, 0)').map(x=>({tag:x.tagName,text:x.textContent,html:x.outerHTML.slice(0,200)})).slice(0,20)''');print(json.dumps(a));b.close()
