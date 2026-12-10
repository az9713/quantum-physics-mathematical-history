from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
 b=p.chromium.launch();page=b.new_page(viewport={'width':718,'height':1000});page.goto(Path('book/chapters/ch36.html').resolve().as_uri());page.evaluate('MathJax.startup.promise');page.emulate_media(media='print');page.evaluate('document.querySelectorAll("details").forEach(x=>x.open=true)')
 result=page.evaluate('''()=>{let out=[]; for(let m of document.querySelectorAll('mjx-container svg')){let p=[...m.querySelectorAll('use,path,rect,line,polygon')].map(x=>x.getBoundingClientRect()).filter(r=>r.width&&r.height); if(!p.length)continue;let l=Math.min(...p.map(r=>r.left)),r=Math.max(...p.map(r=>r.right));if(l<-.5||r>innerWidth+.5)out.push({id:m.closest('[id]')?.id,left:l,right:r});}return {width:innerWidth,containers:document.querySelectorAll('mjx-container svg').length,outside:out}}''');print(json.dumps(result));b.close()
