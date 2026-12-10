from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,fitz
b=Path.cwd()/'book'; h=b/'bridges/b06.html'; expected='ba72fa0415c4d3f47409ac97a19ab34a1ad034eeb84ae9882121886ea8211843'
assert hashlib.sha256(h.read_bytes()).hexdigest()==expected
with sync_playwright() as p:
 browser=p.chromium.launch()
 for width in (1440,390):
  page=browser.new_page(viewport={'width':width,'height':850}); errors=[]
  page.on('pageerror',lambda ex:errors.append(str(ex)))
  page.goto(h.as_uri()); page.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise'); page.evaluate('MathJax.startup.promise')
  print(width,page.evaluate('''() => ({body:document.documentElement.scrollWidth, maths:document.querySelectorAll('mjx-container').length, error:document.querySelectorAll('mjx-merror,[data-mjx-error]').length, badimg:[...document.images].filter(i=>!i.naturalWidth).length, scroll:[...document.querySelectorAll('mjx-container[display=true]')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>({focus:e.tabIndex,aria:e.getAttribute('aria-label')}))})'''),errors)
  assert not errors
  if width==1440:
   page.evaluate("document.querySelectorAll('details')[1].open=true")
   page.pdf(path=str(b/'reviews/b06-terra-successor-print.pdf'),prefer_css_page_size=True,print_background=True)
   assert page.locator('details').evaluate_all('(x)=>x.map(e=>e.open)')==[False,True,False]
  page.close()
 browser.close()
assert hashlib.sha256(h.read_bytes()).hexdigest()==expected
pdf=fitz.open(b/'reviews/b06-terra-successor-print.pdf'); text=' '.join(p.get_text() for p in pdf)
for phrase in ['Solution.', 'Kraus operators remain necessary', 'Classical correlation']:
 print(phrase,phrase.lower() in text.lower())
print('pdf pages',len(pdf))

