from pathlib import Path
from html.parser import HTMLParser
import hashlib,json
from playwright.sync_api import sync_playwright

p=Path('book/chapters/ch06-s01.html').resolve(); raw=p.read_bytes(); text=raw.decode('utf-8')
class Parser(HTMLParser):
 def __init__(self): super().__init__();self.ids=[];self.links=[]
 def handle_starttag(self,t,a):
  d=dict(a)
  if 'id' in d:self.ids.append(d['id'])
  for k in ('href','src'):
   if k in d:self.links.append(d[k])
h=Parser();h.feed(text)
assert len(h.ids)==len(set(h.ids))
for link in h.links:
 if link.startswith('#'):assert link[1:] in h.ids,link
 elif not link.startswith(('http:','https:','mailto:')):assert (p.parent/link.split('#')[0]).exists(),link
assert text.count(r'\(')==text.count(r'\)') and text.count(r'\[')==text.count(r'\]')
out={'sha256':hashlib.sha256(raw).hexdigest(),'views':{}}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
 for w in (1440,390):
  page=b.new_page(viewport={'width':w,'height':900}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto(p.as_uri(),wait_until='load');page.evaluate('MathJax.startup.promise');page.wait_for_timeout(300)
  page.locator('details').first.evaluate('(d)=>d.open=true')
  solution=page.locator('.problem').first.inner_text()
  assert solution.count('<')==3 and 'Separate positive diagonal' in solution,solution
  assert page.locator('ab').count()==0
  page.locator('details').first.evaluate('(d)=>d.open=false')
  row=page.evaluate('''()=>({width:innerWidth,docWidth:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,mathErrors:document.querySelectorAll('mjx-merror').length,brokenImages:[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src)})''');row['pageErrors']=errors
  page.screenshot(path=f'book/research/ch06-s01-reader-{w}.png',full_page=True);out['views'][str(w)]=row
  assert row['docWidth']<=w and row['math']>0 and not row['mathErrors'] and not errors and not row['brokenImages'],row
  if w==390:
   before=page.evaluate("[...document.querySelectorAll('details')].map((d,i)=>(d.open=i%2===0,d.open))")
   page.emulate_media(media='print');page.evaluate("dispatchEvent(new Event('beforeprint'))")
   during=page.evaluate("[...document.querySelectorAll('details')].map(d=>d.open&&!!d.querySelector('p').getClientRects().length)")
   page.evaluate("dispatchEvent(new Event('afterprint'))");after=page.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)")
   page.pdf(path='book/research/ch06-s01-print.pdf',format='A4',print_background=True)
   end=page.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)");assert before==after==end and all(during)
   out['print']={'before':before,'solutions_visible':during,'after':after,'after_pdf':end}
  page.close()
 b.close()
Path('book/research/ch06-s01-reader-results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
