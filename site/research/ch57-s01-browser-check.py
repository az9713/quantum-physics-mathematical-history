from pathlib import Path
import hashlib, json
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]
CH=ROOT/'book/chapters/ch57-s01.html'
R=ROOT/'book/research'
PDF=R/'ch57-s01-print.pdf'
errs=[]; failed=[]
with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    page=b.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1)
    page.on('pageerror',lambda e:errs.append(str(e)))
    page.on('requestfailed',lambda r:failed.append({'url':r.url,'failure':r.failure}))
    page.goto(CH.as_uri(),wait_until='load')
    page.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise')
    page.evaluate('MathJax.startup.promise')
    page.wait_for_function('[...document.images].every(i=>i.complete&&i.naturalWidth>0)')
    page.screenshot(path=str(R/'ch57-s01-reader-1440.png'),full_page=True)
    desktop=page.evaluate('''()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,
      formulas:document.querySelectorAll('mjx-container').length,
      mathErrors:document.querySelectorAll('mjx-merror').length,
      badImages:[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src),
      brokenLocal:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash),
      details:[...document.querySelectorAll('details')].map(d=>d.open),
      rawMath:document.body.innerText.includes('\\\\(')||document.body.innerText.includes('\\\\[')})''')
    page.set_viewport_size({'width':390,'height':844})
    page.wait_for_timeout(100)
    page.screenshot(path=str(R/'ch57-s01-reader-390.png'),full_page=True)
    mobile=page.evaluate('''()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,
      formulas:document.querySelectorAll('mjx-container').length,mathErrors:document.querySelectorAll('mjx-merror').length,
      badImages:[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src),
      figureWidth:document.querySelector('figure')?.getBoundingClientRect().width,
      figureScrollWidth:document.querySelector('figure')?.scrollWidth})''')
    page.set_viewport_size({'width':1440,'height':1000})
    page.wait_for_timeout(100)
    states=page.evaluate('''()=>{let ds=[...document.querySelectorAll('details')];ds.forEach((d,i)=>d.open=i%2===0);
      let initial=ds.map(d=>d.open);window.dispatchEvent(new Event('beforeprint'));
      return {initial,allOpen:ds.every(d=>d.open),count:ds.length}}''')
    page.emulate_media(media='print')
    page.pdf(path=str(PDF),format='A4',print_background=True)
    page.evaluate("window.dispatchEvent(new Event('afterprint'))")
    restored=page.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)")
    b.close()
RESULT={'chapter_sha256':hashlib.sha256(CH.read_bytes()).hexdigest(),'desktop':desktop,'mobile':mobile,
        'page_errors':errs,'failed_requests':failed,'beforeprint':states,'restored_states':restored,
        'pdf':str(PDF),'screenshots':['ch57-s01-reader-1440.png','ch57-s01-reader-390.png']}
(R/'ch57-s01-browser-results.json').write_text(json.dumps(RESULT,indent=2)+'\n',encoding='utf-8')
print(json.dumps(RESULT,indent=2))
