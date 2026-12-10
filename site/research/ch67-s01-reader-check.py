from pathlib import Path
from urllib.parse import unquote
import hashlib, json
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[2]
CH=ROOT/'book/chapters/ch67-s01.html'
R=ROOT/'book/research'
PDF=R/'ch67-s01-print.pdf'
errors=[]; failed=[]
with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    page=b.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1)
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('requestfailed',lambda r:failed.append({'url':r.url,'failure':r.failure}))
    page.goto(CH.as_uri(),wait_until='load')
    page.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise')
    page.evaluate('MathJax.startup.promise')
    page.wait_for_timeout(400)
    page.screenshot(path=str(R/'ch67-s01-reader-1440.png'),full_page=True)
    desktop=page.evaluate('''()=>({viewport:innerWidth,documentWidth:document.documentElement.scrollWidth,
      formulas:document.querySelectorAll('mjx-container').length,
      mathErrors:document.querySelectorAll('mjx-merror').length,
      brokenAnchors:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash),
      rawMath:/\\\\\\(|\\\\\\[/.test(document.body.innerText),
      svgCount:document.querySelectorAll('svg').length,
      details:[...document.querySelectorAll('details')].map(d=>d.open),
      figureOverflow:[...document.querySelectorAll('figure')].map(f=>({width:f.clientWidth,scroll:f.scrollWidth}))})''')
    page.locator('figure').screenshot(path=str(R/'ch67-s01-figure-1440.png'))
    page.set_viewport_size({'width':390,'height':844})
    page.wait_for_timeout(200)
    page.screenshot(path=str(R/'ch67-s01-reader-390.png'),full_page=True)
    page.locator('figure').screenshot(path=str(R/'ch67-s01-figure-390.png'))
    mobile=page.evaluate('''()=>({viewport:innerWidth,documentWidth:document.documentElement.scrollWidth,
      formulas:document.querySelectorAll('mjx-container').length,
      mathErrors:document.querySelectorAll('mjx-merror').length,
      svgWidth:document.querySelector('figure svg')?.getBoundingClientRect().width,
      figureWidth:document.querySelector('figure')?.getBoundingClientRect().width})''')
    page.set_viewport_size({'width':1440,'height':1000})
    states=page.evaluate('''()=>{const ds=[...document.querySelectorAll('details')];ds.forEach((d,i)=>d.open=i%2===0);
      const initial=ds.map(d=>d.open);window.dispatchEvent(new Event('beforeprint'));
      return {initial,allOpen:ds.every(d=>d.open),count:ds.length}}''')
    page.emulate_media(media='print')
    page.pdf(path=str(PDF),format='A4',print_background=True)
    page.evaluate("window.dispatchEvent(new Event('afterprint'))")
    restored=page.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)")
    b.close()
# Browser local-link check after navigation, computed without network.
from pathlib import Path
from urllib.parse import unquote as P
targets=[]
from bs4 import BeautifulSoup
soup=BeautifulSoup(CH.read_text(encoding='utf-8'),'html.parser')
for a in soup.select('a[href]'):
    href=a.get('href','')
    if href.startswith(('http:','https:','#','mailto:')): continue
    path=(CH.parent/unquote(href.split('#')[0])).resolve()
    targets.append({'href':href,'exists':path.exists()})
RESULT={'chapter_sha256':hashlib.sha256(CH.read_bytes()).hexdigest(),'desktop':desktop,'mobile':mobile,
        'page_errors':errors,'failed_requests':failed,'local_links':targets,'all_local_links_exist':all(x['exists'] for x in targets),
        'beforeprint':states,'restored_states':restored,'pdf':str(PDF),
        'screenshots':['ch67-s01-reader-1440.png','ch67-s01-reader-390.png']}
(R/'ch67-s01-browser-results.json').write_text(json.dumps(RESULT,indent=2)+'\n',encoding='utf-8')
print(json.dumps(RESULT,indent=2))



