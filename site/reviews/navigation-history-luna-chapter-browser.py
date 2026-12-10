from pathlib import Path
import hashlib,json
from playwright.sync_api import sync_playwright
BOOK=Path(__file__).resolve().parents[1]
CH=BOOK/'chapters'
MANIFEST=json.loads((BOOK/'research'/'chapter-navigation-manifest.json').read_text(encoding='utf-8'))
rows={r['file']:r for r in MANIFEST['rows']}
samples={'ch01.html':('../index.html','ch02.html'),'ch02.html':('ch01.html','ch03.html'),'ch37.html':('ch36.html','ch38.html'),'ch72.html':('ch71.html','../index.html'),'ch65-s02.html':('ch65-s01.html','ch66.html')}
before={f:hashlib.sha256((CH/f).read_bytes()).hexdigest() for f in samples}
for f,h in before.items():assert h==rows[f]['post_sha256'],(f,'manifest/current mismatch',h)
result={'manifest_sha256':hashlib.sha256((BOOK/'research'/'chapter-navigation-manifest.json').read_bytes()).hexdigest(),'samples':[]}
with sync_playwright() as p:
 browser=p.chromium.launch()
 for fname,(expect_prev,expect_next) in samples.items():
  for width in (1440,390):
   page=browser.new_page(viewport={'width':width,'height':900},device_scale_factor=1)
   errors=[];failures=[]
   page.on('pageerror',lambda e:errors.append(str(e)))
   failure_handler=lambda r:failures.append(r.url)
   page.on('requestfailed',failure_handler)
   local=CH/fname;page.goto(local.as_uri(),wait_until='load')
   if page.evaluate('!!window.MathJax'):page.evaluate('MathJax.startup.promise')
   initial_errors=list(errors);initial_failures=list(failures)
   page.remove_listener('requestfailed',failure_handler)
   assert not initial_errors and not initial_failures,(fname,width,initial_errors,initial_failures)
   obs=page.evaluate('''()=>{const ns=[...document.querySelectorAll('nav.chapter-nav')],top=ns[0],p=top?.querySelector('a[rel=prev]'),n=top?.querySelector('a[rel=next]'),s=top?.querySelector('.chapter-nav-supplements');return {viewport:innerWidth,documentWidth:document.documentElement.scrollWidth,navCount:ns.length,navDisplay:top?getComputedStyle(top).display:null,navClient:top?.clientWidth,navScroll:top?.scrollWidth,prev:p?.getAttribute('href'),next:n?.getAttribute('href'),historyLinks:ns.filter(x=>x.querySelector('a[href="../history.html"]')).length,indexLinks:ns.filter(x=>x.querySelector('a[href="../index.html"]')).length,supplementLinks:s?[...s.querySelectorAll('a')].map(a=>a.getAttribute('href')):[],math:document.querySelectorAll('mjx-container').length,brokenImages:[...document.images].filter(x=>!x.naturalWidth).map(x=>x.src),brokenAnchors:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash)}}''')
   obs['pageErrors']=errors
   assert obs['navCount']==2 and obs['navDisplay']=='flex' and obs['prev']==expect_prev and obs['next']==expect_next, (fname,width,obs)
   assert obs['historyLinks']==2 and obs['indexLinks']==2 and obs['navScroll']<=obs['navClient']+1,(fname,width,obs)
   assert obs['documentWidth']<=width+1 and not obs['brokenImages'] and not obs['brokenAnchors'] and not errors,(fname,width,obs)
   # Keyboard Tab reaches a navigation link with visible focus styling.
   focused=False;tabs=0
   for _ in range(24):
    page.keyboard.press('Tab');tabs+=1
    focused=page.evaluate('''()=>{const e=document.activeElement;return !!e?.closest('nav.chapter-nav') && e.matches('a')}''')
    if focused:break
   assert focused,(fname,width,'Tab did not reach chapter navigation')
   focus=page.evaluate('''()=>({href:document.activeElement.getAttribute('href'),visible:document.activeElement.matches(':focus-visible'),outline:getComputedStyle(document.activeElement).outlineStyle,width:getComputedStyle(document.activeElement).outlineWidth})''')
   assert focus['visible'] and focus['outline']=='solid' and focus['width']!='0px',(fname,width,focus)
   page.keyboard.press('Escape')
   # Test next, history, and browser back/forward using safe targets only.
   page.locator('nav.chapter-nav[aria-label="Chapter navigation, beginning"] a[rel="next"]').click()
   next_url=page.url
   assert next_url.endswith(expect_next.replace('../','')) if expect_next!='../index.html' else next_url.endswith('index.html'),(fname,next_url)
   assert page.go_back(wait_until='load') is not None and page.url==local.as_uri(),(fname,'back',page.url)
   assert page.go_forward(wait_until='load') is not None and page.url==next_url,(fname,'forward',page.url)
   assert page.go_back(wait_until='load') is not None and page.url==local.as_uri(),(fname,'back2',page.url)
   # History route is safe and is opened only as the separate hub, not as a chapter preview.
   page.locator('nav.chapter-nav[aria-label="Chapter navigation, beginning"] a[href="../history.html"]').click()
   assert page.url.endswith('history.html'),(fname,'history link',page.url)
   assert page.locator('h1').inner_text()=='The people behind quantum physics'
   assert page.go_back(wait_until='load') is not None and page.url==local.as_uri(),(fname,'history back',page.url)
   page.locator('nav.chapter-nav[aria-label="Chapter navigation, beginning"] a[rel="prev"]').click()
   prev_url=page.url
   assert prev_url.endswith(expect_prev.replace('../','')) if expect_prev!='../index.html' else prev_url.endswith('index.html'),(fname,'prev link',prev_url)
   assert page.go_back(wait_until='load') is not None and page.url==local.as_uri(),(fname,'previous back',page.url)
   if fname=='ch01.html':
    page.locator('nav.chapter-nav[aria-label="Chapter navigation, beginning"] .chapter-nav-supplements a').first.click()
    assert page.url.endswith('ch01-s01.html'),(fname,'supplement link',page.url)
    assert page.go_back(wait_until='load') is not None and page.url==local.as_uri(),(fname,'supplement back',page.url)
   result['samples'].append({'file':fname,'source_sha256_before':before[fname],'width':width,'nav_count':obs['navCount'],'prev':obs['prev'],'next':obs['next'],'supplement_links':obs['supplementLinks'],'document_width':obs['documentWidth'],'nav_width':obs['navClient'],'math_containers':obs['math'],'keyboard_tabs_to_nav':tabs,'keyboard_visible_focus':focus,'next_back_forward':'pass','previous_link_and_back':'pass','supplement_link_and_back':'pass' if fname=='ch01.html' else 'not applicable','history_link_and_back':'pass','initial_page_errors':initial_errors,'initial_request_failures':initial_failures,'later_page_errors':errors})
   page.close()
 browser.close()
after={f:hashlib.sha256((CH/f).read_bytes()).hexdigest() for f in samples}
assert after==before,{'before':before,'after':after}
result['sample_hashes_unchanged_during_check']=True
result['history_sha256']=hashlib.sha256((BOOK/'history.html').read_bytes()).hexdigest()
(BOOK/'reviews'/'navigation-history-luna-chapter-browser.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2,ensure_ascii=False))
