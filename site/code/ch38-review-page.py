from pathlib import Path
from playwright.sync_api import sync_playwright
import json,hashlib
r=Path(__file__).resolve().parents[1];p=r/'chapters/ch38.html'
def digest():return hashlib.sha256(p.read_bytes()).hexdigest()
R=dict(html=digest())
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome',headless=True);R['Chrome']=b.version
 for w in (1440,390):
  pg=b.new_page(viewport=dict(width=w,height=960));pg.goto(p.as_uri())
  pg.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise')
  pg.evaluate('MathJax.startup.promise')
  pg.evaluate('document.querySelectorAll("details").forEach(el=>el.open=true)')
  R[str(w)]=pg.evaluate(r"""()=>({containers:document.querySelectorAll('mjx-container').length,overflow:document.documentElement.scrollWidth-innerWidth,errors:[...document.querySelectorAll('mjx-merror,[data-mjx-error],[data-mml-node=merror],mjx-container [fill=red],mjx-container [stroke=red]')].map(x=>[...x.querySelectorAll('use')].map(u=>String.fromCodePoint(parseInt(u.getAttribute('data-c'),16))).join('')),badImages:[...document.images].filter(i=>!i.naturalWidth).length,sections:document.querySelectorAll('h2').length,solutions:document.querySelectorAll('details').length})""")
  pg.close()
 b.close()
assert digest()==R['html']
print(R);(r/'research'/('ch38-review-page-'+R['html'][:8]+'.json')).write_text(json.dumps(R,indent=2),'utf8')

