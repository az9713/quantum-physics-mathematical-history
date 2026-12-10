from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,json,fitz
p=Path('book/lives/yang.html').resolve();h=hashlib.sha256(p.read_bytes()).hexdigest();d={'start_hash':h,'views':[]}
with sync_playwright() as w:
 b=w.chromium.launch(headless=True,executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',args=['--allow-file-access-from-files'])
 for width in (1440,390):
  pg=b.new_page(viewport={'width':width,'height':900});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('requestfailed',lambda r:errs.append(r.url));pg.goto(p.as_uri(),wait_until='load');v=pg.evaluate('''()=>({width:innerWidth,documentWidth:document.documentElement.scrollWidth,missingAnchors:[...document.querySelectorAll('a[href^="#"]')].map(a=>a.hash.slice(1)).filter(x=>x&&!document.getElementById(x)),links:[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')).filter(x=>!x.startsWith('http')&&!x.startsWith('#')&&!x.startsWith('mailto:'))})''');v['errors']=errs;d['views'].append(v);pg.screenshot(path=f'book/reviews/life-yang-terra-{width}.png',full_page=True);pg.close()
 pg=b.new_page(viewport={'width':1440,'height':900});pg.goto(p.as_uri(),wait_until='load');pg.pdf(path='book/reviews/life-yang-terra-print.pdf',format='A4',print_background=True);b.close()
f=fitz.open('book/reviews/life-yang-terra-print.pdf');d['print']={'pages':len(f),'blank':[i+1 for i,q in enumerate(f) if not q.get_text().strip()],'outside':[i+1 for i,q in enumerate(f) if any(t[0]<0 or t[2]>q.rect.width or t[1]<0 or t[3]>q.rect.height for t in q.get_text('blocks') if t[4].strip())]};d['end_hash']=hashlib.sha256(p.read_bytes()).hexdigest();Path('book/reviews/life-yang-terra-browser.json').write_text(json.dumps(d,indent=2),encoding='utf8');print(json.dumps(d))
