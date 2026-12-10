"""Actual C24 browser, local-reference, MathJax and print checks."""
from pathlib import Path
from urllib.parse import unquote,urlparse
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
import json,hashlib,re
B=Path(__file__).resolve().parents[1];C=B/'chapters/ch24.html';R=B/'research'
raw=C.read_text(encoding='utf8')
math_source=re.sub(r'<script.*?</script>','',raw,flags=re.S)
math_blocks=re.findall(r'\\\(.*?\\\)|\\\[.*?\\\]',math_source,re.S)
assert all('<' not in block for block in math_blocks), 'Escape comparison symbols before HTML parsing'
s=BeautifulSoup(raw,'html.parser');broken=[]
for tag in s.select('[href],[src]'):
 ref=tag.get('href',tag.get('src',''));u=urlparse(ref)
 if u.scheme:continue
 target=(C.parent/unquote(u.path)).resolve() if u.path else C
 if not target.exists():broken.append(ref)
 elif u.fragment and target.suffix=='.html':
  other=s if target==C else BeautifulSoup(target.read_text(encoding='utf8'),'html.parser')
  if not other.find(id=u.fragment):broken.append(ref)
ids=[x['id'] for x in s.select('[id]')];dups=sorted({i for i in ids if ids.count(i)>1})
out={'sha256':hashlib.sha256(C.read_bytes()).hexdigest(),'expected_math_blocks':len(math_blocks),'broken_local_links':broken,'duplicate_ids':dups,'viewports':[]}
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',headless=True,args=['--allow-file-access-from-files'])
 for width in [1440,390]:
  page=browser.new_page(viewport={'width':width,'height':1000});errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto(C.as_uri(),wait_until='load');page.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise');page.evaluate('async()=>{await MathJax.startup.promise}')
  state=page.evaluate('''()=>({width:innerWidth,documentWidth:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,mathErrors:[...document.querySelectorAll('mjx-merror,[data-mjx-error]')].map(x=>x.textContent),failedImages:[...document.images].filter(x=>!x.complete||!x.naturalWidth).map(x=>x.src)})''')
  page.screenshot(path=str(R/f'ch24-opening-{width}.png'))
  for anchor in ['finite-dilation','gaussian-environment-limit','complete-flow-theorem','eq24-21','eq24-25','outcome','sources']:
   page.locator('#'+anchor).scroll_into_view_if_needed();page.screenshot(path=str(R/f'ch24-{anchor}-{width}.png'))
  for anchor in ['fig-environment','fig-pointer']:
   loc=page.locator('#'+anchor);loc.screenshot(path=str(R/f'ch24-{anchor}-{width}.png'))
   if width==390:
    loc.evaluate('(el)=>el.scrollLeft=el.scrollWidth');loc.screenshot(path=str(R/f'ch24-{anchor}-{width}-right.png'));loc.evaluate('(el)=>el.scrollLeft=0')
  if width==390:
   table=page.locator('#outcome .table-scroll');table.screenshot(path=str(R/'ch24-table-390-left.png'));table.evaluate('(el)=>el.scrollLeft=el.scrollWidth');table.screenshot(path=str(R/'ch24-table-390-right.png'));table.evaluate('(el)=>el.scrollLeft=0')
  page.locator('details.solution').first.evaluate('(d)=>d.open=true')
  before=page.locator('details.solution').evaluate_all('(els)=>els.map(x=>x.open)')
  page.evaluate("dispatchEvent(new Event('beforeprint'))");during=page.locator('details.solution').evaluate_all('(els)=>els.map(x=>x.open)');page.evaluate("dispatchEvent(new Event('afterprint'))");after=page.locator('details.solution').evaluate_all('(els)=>els.map(x=>x.open)')
  state.update({'pageErrors':errors,'solutions':len(before),'print_all_open':all(during),'original_nonuniform_state_restored':before==after,'original_states':before})
  if width==1440:
   page.emulate_media(media='print');page.pdf(path=str(R/'ch24-print-check.pdf'),format='A4',print_background=True,prefer_css_page_size=True)
  out['viewports'].append(state);page.close()
 browser.close()
(R/'ch24-validation.json').write_text(json.dumps(out,indent=2),encoding='utf8');print(json.dumps(out,indent=2))
assert not broken and not dups
for v in out['viewports']:
 assert v['documentWidth']<=v['width']+1
 assert v['math']==len(math_blocks)
 assert not v['mathErrors'] and not v['failedImages'] and not v['pageErrors']
 assert v['solutions']==6 and v['print_all_open'] and v['original_nonuniform_state_restored']
