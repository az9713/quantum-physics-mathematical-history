from pathlib import Path
import json
from playwright.sync_api import sync_playwright
B=Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
    browser=pw.chromium.launch();page=browser.new_page(viewport={'width':390,'height':1000})
    page.goto((B/'bibliography.html').as_uri())
    page.evaluate('MathJax.startup.promise')
    rows=page.evaluate('''()=>[...document.querySelectorAll('body *')].map(e=>({tag:e.tagName,id:e.id,cls:e.className?.baseVal??e.className,x:e.getBoundingClientRect().x,right:e.getBoundingClientRect().right,width:e.getBoundingClientRect().width,scroll:e.scrollWidth,text:e.textContent.slice(0,240)})).filter(e=>e.right>391||e.x<0).sort((a,b)=>b.right-a.right).slice(0,35)''')
    print(json.dumps(rows,ensure_ascii=False,indent=2));browser.close()
