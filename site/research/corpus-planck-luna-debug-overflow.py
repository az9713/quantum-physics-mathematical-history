from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path('book/chapters/ch01-s01.html').resolve()
with sync_playwright() as pw:
 b=pw.chromium.launch();page=b.new_page(viewport={'width':390,'height':1000});page.goto(p.as_uri(),wait_until='load');page.evaluate('async()=>{if(window.MathJax?.startup?.promise)await MathJax.startup.promise}')
 print(page.evaluate('''()=>({doc:document.documentElement.scrollWidth,items:[...document.querySelectorAll('body *')].filter(e=>!['svg','g','use','path','rect','line','circle'].includes(e.tagName.toLowerCase())).map(e=>({tag:e.tagName,id:e.id,cl:String(e.className),sw:e.scrollWidth,cw:e.clientWidth,x:Math.round(e.getBoundingClientRect().x),r:Math.round(e.getBoundingClientRect().right),ov:getComputedStyle(e).overflowX,txt:(e.innerText||'').slice(0,80)})).filter(e=>e.r>390||e.x<0).sort((a,b)=>b.r-a.r).slice(0,35)})'''))
 b.close()
