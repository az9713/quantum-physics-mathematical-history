from pathlib import Path
from playwright.sync_api import sync_playwright
import json,hashlib,fitz
p=Path('book/chapters/ch47.html').resolve();o={'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
with sync_playwright() as pw:
 b=pw.chromium.launch();page=b.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(p.as_uri());page.evaluate('MathJax.startup.promise');page.evaluate('document.fonts.ready');page.evaluate('document.querySelectorAll("details").forEach(x=>x.open=true)')
 for w in [1440,390,718]:
  page.set_viewport_size({'width':w,'height':900});page.emulate_media(media='print' if w==718 else 'screen');page.wait_for_timeout(200)
  o[str(w)]=page.evaluate('''()=>({overflow:document.documentElement.scrollWidth-innerWidth,math:document.querySelectorAll('mjx-container').length,errors:document.querySelectorAll('mjx-merror,[data-mml-node="merror"],svg [fill="red"],svg [stroke="red"],svg [fill="#ff0000"]').length,broken:[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src),glyphOutside:[...document.querySelectorAll('mjx-container svg')].flatMap(m=>[...m.querySelectorAll('use,path,rect,line,polygon')].map(x=>x.getBoundingClientRect()).filter(r=>r.width&&r.height&&(r.left<-.5||r.right>innerWidth+.5))).length})''')
  if w!=718:page.screenshot(path=f'book/reviews/math-ch47-terra-{w}.png');page.locator('#patch-figure').screenshot(path=f'book/reviews/math-ch47-terra-figure-{w}.png')
 page.evaluate('document.querySelectorAll("details").forEach((d,i)=>d.open=i%2===0)');before=page.evaluate('[...document.querySelectorAll("details")].map(d=>d.open)');pdf=page.pdf(format='A4',margin={'top':'12mm','bottom':'12mm','left':'10mm','right':'10mm'});after=page.evaluate('[...document.querySelectorAll("details")].map(d=>d.open)');Path('book/reviews/math-ch47-terra-print.pdf').write_bytes(pdf);doc=fitz.open(stream=pdf,filetype='pdf');o['print']={'pages':len(doc),'restored':before==after,'offpage':sum(1 for x in doc for z in x.get_text('blocks') if z[0]<-1 or z[2]>x.rect.width+1)};o['pageErrors']=errors
 for i in sorted({0,len(doc)//2,len(doc)-1}):doc[i].get_pixmap(matrix=fitz.Matrix(1.1,1.1),alpha=False).save(f'book/reviews/math-ch47-terra-print-{i+1}.png')
 b.close()
Path('book/reviews/math-ch47-terra-browser.json').write_text(json.dumps(o,indent=2));print(json.dumps(o,indent=2))
