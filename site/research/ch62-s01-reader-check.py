from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,json,fitz
p=Path('book/chapters/ch62-s01.html').resolve(); start=hashlib.sha256(p.read_bytes()).hexdigest(); out={'html_hash_start':start,'views':[]}
with sync_playwright() as w:
 b=w.chromium.launch(headless=True,executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',args=['--allow-file-access-from-files'])
 for width in (1440,390):
  pg=b.new_page(viewport={'width':width,'height':900}); errors=[]
  pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('requestfailed',lambda r:errors.append(r.url))
  pg.goto(p.as_uri(),wait_until='load',timeout=60000);pg.evaluate('MathJax.startup.promise');pg.evaluate("Promise.all([...document.images].map(i=>{i.loading='eager';return i.decode().catch(()=>{})}))")
  z=pg.evaluate('''() => ({width:innerWidth,documentWidth:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,mathErrors:document.querySelectorAll('[data-mml-node=merror],mjx-merror').length,brokenImages:[...document.images].filter(x=>!x.naturalWidth).length,details:document.querySelectorAll('details').length,overflowElements:[...document.querySelectorAll('body *')].map(e=>({tag:e.tagName,id:e.id,cls:String(e.className).slice(0,60),w:Math.round(e.getBoundingClientRect().width),text:(e.innerText||'').slice(0,35)})).filter(e=>e.w>innerWidth+1).slice(0,12),brokenAnchors:Array.from(document.querySelectorAll('a[href^="#"]')).map(a=>a.getAttribute('href').slice(1)).filter(id=>id&&!document.getElementById(id))})''')
  z['errors']=errors;out['views'].append(z);pg.screenshot(path=f'book/research/ch62-s01-reader-{width}.png',full_page=True);pg.close()
 pg=b.new_page(viewport={'width':1440,'height':900});pg.goto(p.as_uri(),wait_until='load',timeout=60000);pg.evaluate('MathJax.startup.promise')
 pg.evaluate("document.querySelectorAll('details').forEach((d,i)=>d.open=i%2===0)");before=pg.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)")
 pg.evaluate("window.dispatchEvent(new Event('beforeprint'))");during=pg.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)")
 pg.evaluate("window.dispatchEvent(new Event('afterprint'))");after=pg.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)")
 pg.pdf(path='book/research/ch62-s01-print.pdf',format='A4',print_background=True);after_pdf=pg.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)")
 out['print']={'before':before,'during':during,'after':after,'after_pdf':after_pdf,'restored':before==after==after_pdf};b.close()
f=fitz.open('book/research/ch62-s01-print.pdf');txt='\n'.join(x.get_text() for x in f)
f[0].get_pixmap(matrix=fitz.Matrix(1.5,1.5),alpha=False).save('book/research/ch62-s01-print-page-01.png')
f[-1].get_pixmap(matrix=fitz.Matrix(1.5,1.5),alpha=False).save('book/research/ch62-s01-print-page-last.png')
out['print']['pages']=len(f);out['print']['outside']=[i+1 for i,x in enumerate(f) if any(t[0]<0 or t[2]>x.rect.width for t in x.get_text('blocks') if t[4].strip())]
out['print']['blank_pages']=[i+1 for i,x in enumerate(f) if not x.get_text().strip()]
out['print']['solution_labels']={name:(name in txt) for name in ['Recover the scalar-to-fermion screening ratio','Check the fundamental-vector mass trace','Check the UV root condition']}
out['html_hash_end']=hashlib.sha256(p.read_bytes()).hexdigest();Path('book/research/ch62-s01-reader-results.json').write_text(json.dumps(out,indent=2),encoding='utf8');print(json.dumps(out),flush=True)
