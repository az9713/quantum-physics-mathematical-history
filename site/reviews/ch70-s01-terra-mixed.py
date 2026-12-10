from playwright.sync_api import sync_playwright
from pathlib import Path
import fitz,hashlib
p=Path('book/chapters/ch70-s01.html').resolve(); print('hash',hashlib.sha256(p.read_bytes()).hexdigest())
with sync_playwright() as w:
 b=w.chromium.launch();page=b.new_page(viewport={'width':1440,'height':900});page.goto(p.as_uri());page.evaluate('MathJax.startup.promise');details=page.locator('details'); states=[i%2==0 for i in range(details.count())]
 for i,x in enumerate(states):details.nth(i).evaluate('(e,v)=>e.open=v',x)
 pdf=page.pdf(format='A4',print_background=True);after=[details.nth(i).evaluate('(e)=>e.open') for i in range(details.count())]
 doc=fitz.open(stream=pdf,filetype='pdf');text=' '.join(p.get_text() for p in doc);need=['Starting with','Quotienting by this descendant','rescale away the common nonzero','With 24 species','purely timelike gives norm'];print({'mixed':states,'restored':after,'solutions':[x.lower() in text.lower() for x in need],'pages':len(doc)})
 b.close()
