"""Representative reader checks. Never renders the five refused chapters."""
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from contextlib import nullcontext
from urllib.parse import urljoin
import argparse,json,hashlib,re
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];S=R/'site'
ap=argparse.ArgumentParser();ap.add_argument('--base');args=ap.parse_args()
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
server=None
if args.base:base=args.base.rstrip('/')+'/'
else:
 server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(S)))
 Thread(target=server.serve_forever,daemon=True).start()
 base=f'http://127.0.0.1:{server.server_port}/'
pages=['index.html','contents.html','chapters/ch01.html','chapters/ch61.html','history.html',
 'historical-narrative.html','prologue.html','chapters/ch48.html','chapters/ch49.html','lives/bohr.html','lives/nambu.html',
 'scientist-relationships.html','archive-gallery.html','incomplete-work.html']
blocked={'chapters/ch43.html','chapters/ch44.html','chapters/ch46.html','chapters/ch55.html','chapters/ch60.html'}
assert not set(pages)&blocked
report={'base':'live GitHub Pages' if args.base else 'local public export','pages':[],
 'scope':'Representative permitted readers only; the five refused chapter reader gates remain unverified.'}
(R/'assets').mkdir(exist_ok=True);(R/'release').mkdir(exist_ok=True)
try:
 with sync_playwright() as pw:
  browser=pw.chromium.launch()
  for name in pages:
   for width in (1440,390):
    page=browser.new_page(viewport={'width':width,'height':1000})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    response=page.goto(urljoin(base,name),wait_until='load')
    assert response.status==200,(name,response.status)
    page.evaluate("async()=>{for(const img of document.images)img.loading='eager';if(window.MathJax?.startup?.promise)await MathJax.startup.promise;await document.fonts.ready;await Promise.all([...document.images].map(img=>img.complete?Promise.resolve():new Promise(r=>{img.onload=r;img.onerror=r;setTimeout(r,15000)}))) }")
    row=page.evaluate("""()=>({width:innerWidth,documentWidth:document.documentElement.scrollWidth,
     math:document.querySelectorAll("mjx-container").length,
     mathErrors:[...document.querySelectorAll("mjx-merror,[data-mml-node=merror]")].map(e=>e.textContent),
     failedImages:[...document.images].filter(e=>!e.complete||!e.naturalWidth).map(e=>e.getAttribute("src")),
     overflowingHistoricalImages:[...document.querySelectorAll('.historical-illustration img')].filter(e=>{const a=e.getBoundingClientRect(),b=e.closest('figure').getBoundingClientRect();return a.left<b.left-1||a.right>b.right+1}).map(e=>e.getAttribute('src')),
     alteredFigureCounters:[...document.querySelectorAll('.historical-illustration')].filter(e=>getComputedStyle(e).counterIncrement!=='none').map(e=>e.id)})""")
    row.update(page=name,viewport=width,pageErrors=errors)
    assert row['documentWidth']<=width and not row['mathErrors'] and not row['failedImages'] and not row['overflowingHistoricalImages'] and not row['alteredFigureCounters'] and not errors,row
    if name=='contents.html':
     page.locator('#find').fill('Planck')
     count=page.locator('.entry:not([hidden])').count()
     assert 0<count<72,count
     page.locator('#find').fill('')
    if name=='incomplete-work.html':
     page.locator('#area-filter').select_option('C61')
     assert page.locator('.work-item:not([hidden])').count()==4
     page.locator('#reset').click()
    if name=='index.html' and width==1440:
     page.screenshot(path=str(R/'assets/book-preview.png'))
    report['pages'].append(row)
    print(name,width,'PASS',row['math'],flush=True)
    page.close()
  legacy=browser.new_page()
  legacy.goto(urljoin(base,'illustrated-history.html'))
  legacy.wait_for_url('**/historical-narrative.html')
  assert legacy.locator('.historical-illustration').count()==4
  report['former_gallery_redirect']='PASS: historical-narrative.html'
  legacy.close()
  browser.close()
finally:
 if server:server.shutdown();server.server_close()
report['result']='PASS'
name='live-reader-validation.json' if args.base else 'reader-validation.json'
(R/'release'/name).write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
