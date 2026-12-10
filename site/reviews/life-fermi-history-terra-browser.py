from pathlib import Path
from playwright.sync_api import sync_playwright
import fitz,hashlib,json
p=Path('book/lives/fermi.html').resolve();o={'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
with sync_playwright() as pw:
 b=pw.chromium.launch(); page=b.new_page(); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(p.as_uri());page.evaluate('document.fonts.ready')
 for w in (1440,390):
  page.set_viewport_size({'width':w,'height':900});page.wait_for_timeout(200)
  o[str(w)]=page.evaluate('''()=>({overflow:document.documentElement.scrollWidth-innerWidth,broken:[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)})''');page.screenshot(path=f'book/reviews/life-fermi-history-terra-{w}.png')
 pdf=page.pdf(format='A4',margin={'top':'12mm','bottom':'12mm','left':'10mm','right':'10mm'});Path('book/reviews/life-fermi-history-terra-print.pdf').write_bytes(pdf);doc=fitz.open(stream=pdf,filetype='pdf');o['pages']=len(doc);o['offpage_text_blocks']=sum(1 for x in doc for z in x.get_text('blocks') if z[0]<-1 or z[2]>x.rect.width+1);o['page_errors']=errors
 for i in sorted({0,len(doc)//2,len(doc)-1}):doc[i].get_pixmap(matrix=fitz.Matrix(1.1,1.1),alpha=False).save(f'book/reviews/life-fermi-history-terra-print-{i+1}.png')
 b.close()
Path('book/reviews/life-fermi-history-terra-browser.json').write_text(json.dumps(o,indent=2));print(json.dumps(o,indent=2))
