from playwright.sync_api import sync_playwright
from pathlib import Path
import json,sys,fitz
n=sys.argv[1];p=Path(f'book/chapters/ch{n}.html').resolve()
with sync_playwright() as pw:
 b=pw.chromium.launch();page=b.new_page();page.goto(p.as_uri());page.evaluate('MathJax.startup.promise');page.evaluate('document.querySelectorAll("details").forEach((e,i)=>e.open=i%2===0)');before=page.evaluate('[...document.querySelectorAll("details")].map(e=>e.open)');page.emulate_media(media='print');z=page.pdf(format='A4');after=page.evaluate('[...document.querySelectorAll("details")].map(e=>e.open)');pdf=fitz.open(stream=z,filetype='pdf');text=' '.join(x.get_text() for x in pdf);print(json.dumps({'states':before,'restored':before==after,'solution_count':text.count('Complete solution'),'pdf_pages':len(pdf)}));b.close()

