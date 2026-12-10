import json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path('book/chapters/ch61.html').resolve()
with sync_playwright() as pw:
 b=pw.chromium.launch();page=b.new_page(viewport={'width':390,'height':900})
 page.goto(p.as_uri(),wait_until='load');page.evaluate('MathJax.startup.promise')
 o=page.evaluate(r"""()=>{let t=document.body.innerText, tokens=['\\(','\\)','\\[','\\]'],hits=[];for(let x of tokens){let i=0;while((i=t.indexOf(x,i))>=0){hits.push({token:x,at:i,context:t.slice(Math.max(0,i-80),i+120)});i+=x.length}}return {hits,scroll:document.documentElement.scrollWidth,main:document.querySelector('main').scrollWidth, body:document.body.scrollWidth}}""")
 print(json.dumps(o,indent=2));b.close()
