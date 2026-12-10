from playwright.sync_api import sync_playwright
from pathlib import Path
import hashlib,json,fitz
n='b12-double-bubble';p=Path('book/bridges/b12-double-bubble.html').resolve();q=Path('book/reviews');out={'hash':hashlib.sha256(p.read_bytes()).hexdigest()};err=[]
with sync_playwright() as w:
 b=w.chromium.launch();page=b.new_page();page.on('pageerror',lambda e:err.append(str(e)));page.goto(p.as_uri());page.evaluate('MathJax.startup.promise');page.evaluate('document.fonts.ready');page.evaluate('document.querySelectorAll("details").forEach(e=>e.open=true)')
 for width in (1440,390):
  page.set_viewport_size({'width':width,'height':900});out[str(width)]=page.evaluate('''()=>({overflow:document.documentElement.scrollWidth-innerWidth,math:document.querySelectorAll('mjx-container').length,mathErrors:document.querySelectorAll('mjx-merror,[data-mml-node="merror"],svg [fill="red"],svg [stroke="red"]').length,broken:[...document.images].filter(e=>!e.naturalWidth).map(e=>e.src),displays:[...document.querySelectorAll('mjx-container[display="true"]')].filter(e=>e.scrollWidth>e.clientWidth+1).length})''');page.screenshot(path=str(q/f'math-ch{n}-terra-{width}.png'))
  for i,f in enumerate(page.locator('figure').all()):f.screenshot(path=str(q/f'math-ch{n}-terra-figure-{i+1}-{width}.png'))
 page.set_viewport_size({'width':1440,'height':900});page.emulate_media(media='print');pdf=page.pdf(format='A4',margin={'top':'12mm','bottom':'12mm','left':'10mm','right':'10mm'},print_background=True);(q/f'math-ch{n}-terra-print.pdf').write_bytes(pdf);doc=fitz.open(stream=pdf,filetype='pdf');out['print']={'pages':len(doc),'offpage':sum(1 for p in doc for x in p.get_text('blocks') if x[0]<-1 or x[2]>p.rect.width+1)}
 for i in sorted({0,len(doc)//2,len(doc)-1}):doc[i].get_pixmap(matrix=fitz.Matrix(1.1,1.1),alpha=False).save(str(q/f'math-ch{n}-terra-print-{i+1}.png'))
 b.close()
out['pageErrors']=err;(q/f'math-ch{n}-terra-browser.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))

