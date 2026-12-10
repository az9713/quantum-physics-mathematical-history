from pathlib import Path
import hashlib,json
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
HTML=ROOT/'history.html'
EXPECTED='bebdaf60dd48cbf9a559b7684eb7fe6e03bea249fec4b871f04705e014c52c48'
start=hashlib.sha256(HTML.read_bytes()).hexdigest();assert start==EXPECTED,start
out=ROOT/'reviews'/'navigation-history-luna'
result={'history_sha256_start':start,'views':[]}
with sync_playwright() as p:
 browser=p.chromium.launch()
 for width in (1440,390):
  page=browser.new_page(viewport={'width':width,'height':900},device_scale_factor=1)
  page_errors=[];request_failures=[];page.on('pageerror',lambda e:page_errors.append(str(e)));page.on('requestfailed',lambda r:request_failures.append(r.url))
  page.goto(HTML.as_uri(),wait_until='load')
  view=page.evaluate('''() => ({viewport:innerWidth,documentWidth:document.documentElement.scrollWidth,bodyWidth:document.body.scrollWidth,portraitColumns:getComputedStyle(document.querySelector('.portrait-list')).columnCount,portraits:document.querySelectorAll('[data-person]').length,brokenImages:[...document.images].filter(x=>!x.naturalWidth).map(x=>x.src),brokenAnchors:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash)})''')
  initial_page_errors=list(page_errors);initial_request_failures=list(request_failures)
  view['pageErrors']=initial_page_errors
  assert view['documentWidth']==width and view['bodyWidth']==width,view
  assert not view['brokenImages'] and not view['brokenAnchors'] and not initial_page_errors and not initial_request_failures,view
  assert view['portraits']==34 and view['portraitColumns']==('1' if width<720 else '3'),view
  page.screenshot(path=str(out.with_name(out.name+f'-{width}.png')),full_page=True)
  # Search filters the portrait list and clearing restores every row.
  box=page.locator('#person-search');box.fill('bohr')
  visible=page.locator('[data-person]:visible').count();status=page.locator('#filter-status').inner_text()
  assert visible==1 and 'matching portraits' in status,(width,visible,status)
  box.fill('no such scientist');zero=page.locator('[data-person]:visible').count();assert zero==0,(width,zero)
  box.fill('');restored=page.locator('[data-person]:visible').count();assert restored==34 and page.locator('#filter-status').inner_text()=='',(width,restored)
  page.get_by_role('link',name='All life portraits').click();assert page.url.endswith('#portraits'),page.url
  page.get_by_role('link',name='Book index').click();assert page.url.endswith('index.html'),page.url
  index_back=page.go_back(wait_until='load');assert index_back is not None and page.url.endswith('history.html#portraits'),page.url
  # Safe historical route and browser back/forward; never open any chapter preview here.
  page.get_by_role('link',name='Planck: family, music and political choices').click()
  assert page.url.endswith('lives/planck.html#household'),page.url
  back=page.go_back(wait_until='load');assert back is not None and page.url.startswith(HTML.as_uri()),page.url
  forward=page.go_forward(wait_until='load');assert forward is not None and page.url.endswith('lives/planck.html#household'),page.url
  page.go_back(wait_until='load')
  page.get_by_role('link',name='Karl Schwarzschild').click();assert page.url.endswith('lives/schwarzschild.html'),page.url
  schwarzschild_title=page.locator('h1').inner_text()
  assert 'Schwarzschild' in schwarzschild_title,schwarzschild_title
  page.go_back(wait_until='load');assert page.url.startswith(HTML.as_uri()) and page.url.endswith('history.html#portraits'),page.url
  result['views'].append({'width':width,**view,'initial_request_failures':initial_request_failures,'search_bohr_visible':visible,'search_zero_visible':zero,'search_clear_restores':restored,'history_to_index_back':'pass','planck_route_back_forward':'pass','schwarzschild_route_back':'pass','schwarzschild_h1':schwarzschild_title,'navigation_page_errors':page_errors,'navigation_request_failures':request_failures})
  page.close()
 browser.close()
end=hashlib.sha256(HTML.read_bytes()).hexdigest();assert end==start
result['history_sha256_end']=end
path=ROOT/'reviews'/'navigation-history-luna-browser.json';path.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2,ensure_ascii=False))
