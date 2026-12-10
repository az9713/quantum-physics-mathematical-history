from pathlib import Path
import re,json,hashlib
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]; target=root/'chapters/ch65.html';s=target.read_text(encoding='utf8');soup=BeautifulSoup(s,'html.parser');ids=[x['id'] for x in soup.select('[id]')]
broken=[]
for el in soup.select('[href], [src]'):
 link=el.get('href',el.get('src',''))
 if link.startswith(('http:','https:')):continue
 path,_,anchor=link.partition('#');dest=(target.parent/path).resolve() if path else target
 if not dest.exists() or (anchor and dest.suffix=='.html' and not BeautifulSoup(dest.read_text(encoding='utf8'),'html.parser').find(id=anchor)):broken.append(link)
r={'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'duplicate_ids':len(ids)-len(set(ids)),'broken_local':broken,'viewports':[]}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True);page=b.new_page(viewport={'width':1440,'height':1000});err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto(target.as_uri(),wait_until='load');page.evaluate('() => MathJax.startup.promise.then(() => undefined)')
 for w in [1440,390]:
  page.set_viewport_size({'width':w,'height':1000});r['viewports'].append(page.evaluate('''() => ({width:innerWidth,documentWidth:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,mathErrors:[...document.querySelectorAll('mjx-merror,[data-mjx-error],mjx-container [fill=red]')].map(x=>x.textContent),images:[...document.images].map(i=>({src:i.getAttribute('src'),loaded:i.complete&&i.naturalWidth>0}))})'''));page.screenshot(path=str(root/f'research/ch65-opening-{w}.png'));page.locator('figure').first.screenshot(path=str(root/f'research/ch65-figure-{w}.png'))
 page.pdf(path=str(root/'research/ch65-print-check.pdf'),format='A4');r['browser']=b.version;r['pageErrors']=err;b.close()
(root/'research/ch65-validation.json').write_text(json.dumps(r,indent=2),encoding='utf8');print(json.dumps(r,indent=2))
