from playwright.sync_api import sync_playwright
from pathlib import Path
import json
f=Path('book/chapters/ch39.html').resolve()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
 pg=b.new_page(viewport={'width':390,'height':900});pg.goto(f.as_uri());pg.evaluate('MathJax.startup.promise')
 print('overflow',json.dumps(pg.evaluate('''()=>[...document.querySelectorAll('body *')].map(e=>({tag:e.tagName,id:e.id,cl:e.className&&e.className.baseVal||e.className,right:e.getBoundingClientRect().right,width:e.getBoundingClientRect().width})).filter(x=>x.right>innerWidth+1).slice(0,8)''')))
 pg.evaluate('''()=>document.querySelectorAll('details.solution').forEach((e,i)=>e.open=(i%2===0))''');pg.emulate_media(media='print')
 print('print',json.dumps(pg.evaluate('''()=>[...document.querySelectorAll('details.solution')].map(d=>({open:d.open,pvisible:!!d.querySelector('p').getClientRects().length,display:getComputedStyle(d.querySelector('p')).display}))''')))
 pg.pdf(path='book/research/math-ch39-terra-candidate-print.pdf',format='A4',print_background=True)
 b.close()

