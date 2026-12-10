from pathlib import Path
import hashlib,json
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1];HTML=ROOT/'index.html'
EXPECTED='02f71110dfe890a179ed693d0732a8f27c0f3664e605e75b5902fe9d15993f11'
start=hashlib.sha256(HTML.read_bytes()).hexdigest();assert start==EXPECTED,start
out=ROOT/'reviews'/'navigation-index-luna'
result={'index_sha256_start':start,'views':[]}
with sync_playwright() as p:
 b=p.chromium.launch()
 for width in (1440,390):
  page=b.new_page(viewport={'width':width,'height':900},device_scale_factor=1);errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)));page.on('requestfailed',lambda r:errors.append(r.url))
  page.goto(HTML.as_uri(),wait_until='load')
  obs=page.evaluate('''()=>{const h=[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href'));return {viewport:innerWidth,documentWidth:document.documentElement.scrollWidth,bodyWidth:document.body.scrollWidth,brokenImages:[...document.images].filter(x=>!x.naturalWidth).map(x=>x.src),brokenAnchors:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash),mainChapterLinks:new Set(h.filter(x=>/^chapters\\/ch\\d{2}\\.html$/.test(x))).size,supplementLinks:new Set(h.filter(x=>/^chapters\\/ch\\d{2}-s\\d{2}\\.html$/.test(x))).size,historyLink:[...document.querySelectorAll('a[href="history.html"]')].some(a=>a.getClientRects().length>0)}}''')
  obs['pageErrors']=errors
  assert obs['documentWidth']==width and obs['bodyWidth']==width and obs['mainChapterLinks']==72 and obs['supplementLinks']==20 and obs['historyLink'],obs
  assert not obs['brokenImages'] and not obs['brokenAnchors'] and not errors,obs
  page.screenshot(path=str(out.with_name(out.name+f'-{width}.png')),full_page=True)
  page.locator('a[href="history.html"]').first.click();assert page.url.endswith('history.html'),page.url
  assert page.locator('h1').inner_text()=='The people behind quantum physics'
  page.go_back(wait_until='load');assert page.url.startswith(HTML.as_uri()),page.url
  page.locator('a[href="history.html#portraits"]').click();assert page.url.endswith('history.html#portraits'),page.url
  page.go_back(wait_until='load');assert page.url.startswith(HTML.as_uri()),page.url
  page.get_by_role('link',name='Karl Schwarzschild').click();assert page.url.endswith('lives/schwarzschild.html'),page.url
  assert 'Schwarzschild' in page.locator('h1').inner_text()
  page.go_back(wait_until='load');assert page.url.startswith(HTML.as_uri()),page.url
  result['views'].append({**obs,'index_to_history_back':'pass','index_to_portraits_back':'pass','schwarzschild_route_back':'pass'})
  page.close()
 b.close()
end=hashlib.sha256(HTML.read_bytes()).hexdigest();assert end==start;result['index_sha256_end']=end
(ROOT/'reviews'/'navigation-index-luna-browser.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
