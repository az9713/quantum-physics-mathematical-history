from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,fitz,json
b=Path.cwd()/'book';h=b/'lives/mills.html';expected='75abdec30c60c13bf776c69e4d5fd14bb4bc2a929f7308b990485174e993305f';assert hashlib.sha256(h.read_bytes()).hexdigest()==expected
out={'hash':expected,'views':[]}
with sync_playwright() as p:
 browser=p.chromium.launch()
 for w in (1440,390):
  page=browser.new_page(viewport={'width':w,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(h.as_uri());d=page.evaluate('''() => ({width:innerWidth,doc:document.documentElement.scrollWidth,badimg:[...document.images].filter(i=>!i.naturalWidth).length,missing:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash),table:[...document.querySelectorAll('.table-scroll')].map(e=>({focus:e.tabIndex,role:e.getAttribute('role'),label:e.getAttribute('aria-label')}))})''');d['errors']=errors;assert d['doc']==w and not d['badimg'] and not d['missing'] and not errors;out['views'].append(d)
  if w==1440:page.pdf(path=str(b/'reviews/life-mills-terra-final-print.pdf'),prefer_css_page_size=True,print_background=True)
  page.close()
 browser.close()
assert hashlib.sha256(h.read_bytes()).hexdigest()==expected
pdf=fitz.open(b/'reviews/life-mills-terra-final-print.pdf');out['pages']=len(pdf);out['empty']=[i+1 for i,p in enumerate(pdf) if not p.get_text().strip()];out['out_of_bounds']=[i+1 for i,p in enumerate(pdf) if any(not p.rect.contains(fitz.Rect(block[:4])) for block in p.get_text('blocks') if len(block)>6 and block[6]==0)];print(json.dumps(out),flush=True);assert not out['empty'] and not out['out_of_bounds']

