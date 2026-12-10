"""Independent C70 successor reader and print check; local frozen chapter only."""
from pathlib import Path
import hashlib, json
import fitz
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

B = Path(__file__).resolve().parents[1]
TARGET = B / 'chapters' / 'ch70.html'
PREFIX = 'history-s02-luna-ch70-d88d35ec'
report = {'html_sha256': hashlib.sha256(TARGET.read_bytes()).hexdigest(), 'viewports': [], 'print': {}}

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe', headless=True)
    page = browser.new_page(viewport={'width': 1440, 'height': 1000}, device_scale_factor=1)
    errors = []
    page.on('pageerror', lambda exc: errors.append(str(exc)))
    page.goto(TARGET.as_uri(), wait_until='load')
    page.evaluate('() => MathJax.startup.promise')
    for width in (1440, 390):
        page.set_viewport_size({'width': width, 'height': 1000})
        page.evaluate('window.scrollTo(0,0)')
        state = page.evaluate('''() => ({viewport:innerWidth,document:document.documentElement.scrollWidth,
          math:document.querySelectorAll('mjx-container').length,
          mathErrors:[...document.querySelectorAll('mjx-merror,[data-mjx-error]')].map(e=>e.textContent),
          images:[...document.images].map(i=>({src:i.getAttribute('src'),loaded:i.complete&&i.naturalWidth>0})),
          figure:[...document.querySelectorAll('figure')].map(f=>({client:f.clientWidth,scroll:f.scrollWidth}))})''')
        report['viewports'].append(state)
        page.screenshot(path=str(B/'research'/f'{PREFIX}-opening-{width}.png'), full_page=True)
    page.set_viewport_size({'width':1440,'height':1100})
    page.locator('#worked').scroll_into_view_if_needed()
    report['worked'] = page.locator('#worked').evaluate('''e=>{let a=[];for(let n=e.nextElementSibling;n&&n.tagName!=='H2';n=n.nextElementSibling)a.push(n.innerText);return a}''')
    pdf = B/'research'/f'{PREFIX}-print.pdf'
    page.emulate_media(media='print')
    page.pdf(path=str(pdf), format='A4', print_background=True)
    report['browser'] = browser.version
    report['page_errors'] = errors
    browser.close()

doc = fitz.open(pdf)
thumbs=[]; texts=[]; bounds=[]
for i, pg in enumerate(doc):
    pix=pg.get_pixmap(matrix=fitz.Matrix(.42,.42), alpha=False)
    thumbs.append(pix); texts.append(pg.get_text())
    words=pg.get_text('words'); r=pg.rect
    outside=[w for w in words if w[0]<-.2 or w[1]<-.2 or w[2]>r.width+.2 or w[3]>r.height+.2]
    ext=None if not words else [min(w[0] for w in words),min(w[1] for w in words),max(w[2] for w in words),max(w[3] for w in words)]
    bounds.append({'page':i+1,'size_pt':[r.width,r.height],'outside_word_boxes':len(outside),
      'edge_clearance_pt':None if ext is None else {'left':ext[0],'top':ext[1],'right':r.width-ext[2],'bottom':r.height-ext[3]},
      'text_chars':len(pg.get_text())})
cols=3; rows=(len(thumbs)+cols-1)//cols; gap=20
w=max(pix.width for pix in thumbs); h=max(pix.height for pix in thumbs)
canvas=Image.new('RGB',(cols*w+(cols+1)*gap,rows*(h+26)+(rows+1)*gap),'white'); draw=ImageDraw.Draw(canvas)
for i,pix in enumerate(thumbs):
    x=gap+(i%cols)*(w+gap); y=gap+(i//cols)*(h+26+gap)
    canvas.paste(Image.frombytes('RGB',(pix.width,pix.height),pix.samples),(x,y)); draw.text((x,y+h+4),f'Page {i+1}',fill='black')
canvas.save(B/'research'/f'{PREFIX}-print-contact.png')
joined='\n'.join(texts)
needles=['<strong>Solution.</strong>']
report['print']={'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'page_count':len(doc),
 'page_bounds':bounds,'solution_labels':joined.count('Solution.'),'figure_captions':['classical solution' in t.lower() for t in texts]}
(B/'research'/f'{PREFIX}-report.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2,ensure_ascii=True))
