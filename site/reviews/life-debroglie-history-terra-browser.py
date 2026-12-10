from pathlib import Path
from playwright.sync_api import sync_playwright
import fitz,hashlib,json
p=Path('book/lives/de_broglie.html').resolve(); root=Path('book/reviews'); data={'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}; errors=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(); page=b.new_page();page.on('pageerror',lambda e:errors.append(str(e)));page.goto(p.as_uri());page.evaluate('document.fonts.ready')
 for w in [1440,390]:
  page.set_viewport_size({'width':w,'height':900});data[str(w)]=page.evaluate('''()=>({overflow:document.documentElement.scrollWidth-innerWidth,sections:document.querySelectorAll('p[id^="LDB"]').length,images:document.images.length,broken:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash),table:(()=>{let e=document.querySelector('.table-scroll');return {width:e.clientWidth,scroll:e.scrollWidth,overflow:getComputedStyle(e).overflowX}})()})''');page.screenshot(path=str(root/f'life-debroglie-history-terra-{w}.png'))
 page.locator('nav a[href="#sources"]').click();data['sourceNav']=page.evaluate('location.hash');page.set_viewport_size({'width':1440,'height':900});page.emulate_media(media='print');pdf=page.pdf(format='Letter',print_background=True);(root/'life-debroglie-history-terra-print.pdf').write_bytes(pdf);d=fitz.open(stream=pdf,filetype='pdf');data['print']={'pages':len(d),'outside':sum(1 for p in d for x in p.get_text('blocks') if x[0]<-1 or x[2]>p.rect.width+1)}
 for i in {0,len(d)//2,len(d)-1}:d[i].get_pixmap(matrix=fitz.Matrix(1.2,1.2),alpha=False).save(str(root/f'life-debroglie-history-terra-print-{i+1}.png'))
 b.close()
data['pageErrors']=errors;(root/'life-debroglie-history-terra-browser.json').write_text(json.dumps(data,indent=2));print(json.dumps(data,indent=2))
