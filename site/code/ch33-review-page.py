"""Independent high precision recurrence audit and final manuscript browser observations."""
import mpmath as mp
from pathlib import Path
import json,hashlib
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1];d=root/'research';html=root/'chapters/ch33.html'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
file=d/'ch33-check-results.json'
R={'html':sha(html),'data':sha(file),'mpmath':mp.__version__}
A=json.loads(file.read_text('utf8'))['figures']['profiles']['data']
mp.mp.dps=240
v=list(map(mp.mpf,A['onsite']))
def wave(E):
 a,b=mp.mpf(0),mp.mpf(1);w=[b]
 for c in v:a,b=b,(c-E)*b-a;w.append(b)
 return w
# Recurrence with left zero boundary and an augmented right Dirichlet residual.
E=mp.findroot(lambda x:wave(x)[-1],(A['random_energy']-1e-9,A['random_energy']+1e-9))
w=wave(E);norm2=mp.fsum(x*x for x in w[:-1]);p=[x*x/norm2 for x in w[:-1]]
R.update(energy=str(E)[:52],right_boundary=float(abs(w[-1])/mp.sqrt(norm2)),least_probability=float(min(p)),IPR=float(mp.fsum(y*y for y in p)),log_display_error=max(float(abs(mp.log10(max(x,1e-30))-mp.log10(max(y,1e-30)))) for x,y in zip(p,A['random_probability'])))
assert R['log_display_error']<1e-6 and R['right_boundary']<1e-90
with sync_playwright() as pw:
 B=pw.chromium.launch(channel='chrome',headless=True);R['chrome']=B.version
 for width in (1440,390):
  page=B.new_page(viewport=dict(width=width,height=960))
  page.goto(html.as_uri())
  page.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise')
  page.evaluate('MathJax.startup.promise')
  page.evaluate('document.querySelectorAll("details").forEach(el=>el.open=true)')
  s=page.evaluate("""()=>({math:document.querySelectorAll('mjx-container').length, errors:document.querySelectorAll('mjx-merror,[data-mjx-error]').length,overflow:document.documentElement.scrollWidth-innerWidth,solutions:document.querySelectorAll('details').length, badImages:[...document.images].filter(i=>!i.naturalWidth).length,images:document.images.length,sections:document.querySelectorAll('h2').length,missing:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash)})""")
  R[str(width)]=s
  assert not s['errors'] and not s['overflow'] and not s['badImages'] and s['images']==4,s
  page.close()
 B.close()
assert sha(html)==R['html'] and sha(file)==R['data']
print(R)
(d/('ch33-review-page-'+R['html'][:8]+'.json')).write_text(json.dumps(R,indent=2),'utf8')
