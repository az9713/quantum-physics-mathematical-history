from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlsplit,unquote
import hashlib,json
root=Path('book').resolve();f=root/'chapters/ch39.html'; sha=hashlib.sha256(f.read_bytes()).hexdigest(); report={'sha256':sha,'views':[]}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
 for w in [1440,390]:
  pg=b.new_page(viewport={'width':w,'height':900});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(f.as_uri());pg.evaluate('MathJax.startup.promise');data=pg.evaluate('''async()=>{await Promise.all([...document.images].map(async i=>{i.loading='eager';try{await i.decode()}catch(e){}}));return {overflow:document.documentElement.scrollWidth-innerWidth,badImages:[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src),merror:document.querySelectorAll('mjx-merror,[data-mml-node="merror"]').length,rawMath:[...document.querySelectorAll('main p')].filter(i=>i.textContent.includes('\\\\(')).length,formulas:document.querySelectorAll('mjx-container').length}}''');data.update(width=w,pageerrors=errs);report['views'].append(data)
  if w==1440:
   report['links']=pg.evaluate('''()=>[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')).filter(h=>!/^https?:|^mailto:/.test(h))''')
   report['print']=pg.evaluate('''()=>{const d=[...document.querySelectorAll('details.solution')];d.forEach((x,i)=>x.open=i%2===0);const before=d.map(x=>x.open);window.dispatchEvent(new Event('beforeprint'));const during=d.map(x=>x.open);window.dispatchEvent(new Event('afterprint'));return {before,during,after:d.map(x=>x.open)}}''')
  pg.close()
 b.close()
from bs4 import BeautifulSoup
bad=[]
for h in report.pop('links'):
 u=urlsplit(h);target=(f.parent/unquote(u.path)).resolve() if u.path else f
 if not target.exists(): bad.append({'href':h,'reason':'missing file'});continue
 if u.fragment and target.suffix.lower() in ('.html','.htm'):
  s=BeautifulSoup(target.read_text(encoding='utf8'),'html.parser')
  if s.find(id=unquote(u.fragment)) is None:bad.append({'href':h,'reason':'missing anchor'})
report['bad_local_links']=bad;report['end_sha256']=hashlib.sha256(f.read_bytes()).hexdigest()
print(json.dumps(report,indent=2))

