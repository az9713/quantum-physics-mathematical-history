from pathlib import Path
from playwright.sync_api import sync_playwright
import json,fitz,hashlib
p=Path('book/chapters/ch36.html').resolve(); out={"sha256":hashlib.sha256(p.read_bytes()).hexdigest()}
with sync_playwright() as pw:
 b=pw.chromium.launch(); page=b.new_page(); errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(p.as_uri()); page.evaluate('MathJax.startup.promise'); page.evaluate('document.fonts.ready')
 page.evaluate('document.querySelectorAll("details").forEach(d=>d.open=true)')
 for w in (1440,390,794):
  page.set_viewport_size({'width':w,'height':900}); page.emulate_media(media='print' if w==794 else 'screen')
  page.wait_for_timeout(250)
  out[str(w)]=page.evaluate('''()=>({overflow:document.documentElement.scrollWidth-innerWidth,math:document.querySelectorAll('mjx-container').length,errors:document.querySelectorAll('mjx-merror,[data-mml-node="merror"],svg [fill="red"],svg [stroke="red"],svg [fill="#ff0000"]').length,broken:[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)})''')
  if w!=794:page.screenshot(path=f'book/reviews/math-ch36-terra-{w}.png')
 page.evaluate('document.querySelectorAll("details").forEach((d,i)=>d.open=i%2===0)')
 before=page.evaluate('[...document.querySelectorAll("details")].map(x=>x.open)')
 pdf=page.pdf(format='A4',margin={'top':'12mm','bottom':'12mm','left':'10mm','right':'10mm'})
 after=page.evaluate('[...document.querySelectorAll("details")].map(x=>x.open)')
 Path('book/reviews/math-ch36-terra-print.pdf').write_bytes(pdf); doc=fitz.open(stream=pdf,filetype='pdf')
 out['print']={'pages':len(doc),'solutions':sum(x.get_text().splitlines().count('Solution') for x in doc),'restored':before==after,'outsideText':sum(1 for x in doc for q in x.get_text('blocks') if q[0]<-1 or q[2]>x.rect.width+1)}
 out['pageErrors']=errors;b.close()
Path('book/reviews/math-ch36-terra-browser.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
