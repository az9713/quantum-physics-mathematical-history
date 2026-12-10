"""Independent C65 reader/print check for the frozen HTML; output names are reviewer-prefixed."""
from pathlib import Path
import hashlib, json
import fitz
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

B = Path(__file__).resolve().parents[1]
TARGET = B / 'chapters' / 'ch65.html'
PREFIX = 'history-s02-luna-ch65-589ea95d'
data = TARGET.read_bytes()
report = {'html_sha256': hashlib.sha256(data).hexdigest(), 'viewports': [], 'print': {}}

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe', headless=True)
    page = browser.new_page(viewport={'width': 1440, 'height': 1000}, device_scale_factor=1)
    page_errors = []
    page.on('pageerror', lambda exc: page_errors.append(str(exc)))
    page.goto(TARGET.as_uri(), wait_until='load')
    page.evaluate('() => MathJax.startup.promise')

    for width in (1440, 390):
        page.set_viewport_size({'width': width, 'height': 1000})
        page.evaluate('window.scrollTo(0,0)')
        page.screenshot(path=str(B / 'research' / f'{PREFIX}-opening-{width}.png'), full_page=True)
        state = page.evaluate('''() => ({
          viewport: innerWidth,
          document: document.documentElement.scrollWidth,
          main: (() => {const r=document.querySelector('main').getBoundingClientRect();return {left:r.left,right:r.right,width:r.width}})(),
          math: document.querySelectorAll('mjx-container').length,
          mathErrors: [...document.querySelectorAll('mjx-merror,[data-mjx-error],mjx-container [fill=red]')].map(x=>x.textContent),
          images: [...document.images].map(i=>({src:i.getAttribute('src'),loaded:i.complete&&i.naturalWidth>0,naturalWidth:i.naturalWidth})),
          figures: [...document.querySelectorAll('figure')].map(f=>({rect:(()=>{const r=f.getBoundingClientRect();return {left:r.left,right:r.right,width:r.width}})(),image:(()=>{const r=f.querySelector('img').getBoundingClientRect();return {left:r.left,right:r.right,width:r.width,scrollWidth:f.scrollWidth,clientWidth:f.clientWidth}})()}))
        })''')
        state['width'] = width
        report['viewports'].append(state)

        # Capture the actual figure viewport at both horizontal extremes on narrow screens.
        if width == 390:
            for idx, fig in enumerate(page.locator('figure').all(), 1):
                fig.scroll_into_view_if_needed()
                page.screenshot(path=str(B / 'research' / f'{PREFIX}-mobile-figure{idx}-left.png'))
                fig.evaluate('(e)=>e.scrollLeft=e.scrollWidth')
                page.screenshot(path=str(B / 'research' / f'{PREFIX}-mobile-figure{idx}-right.png'))

    # A direct full-height screenshot of the worked solutions provides an on-screen check
    # of which contents/solutions are visible before print styling is applied.
    page.set_viewport_size({'width':1440,'height':1100})
    worked=page.locator('#worked')
    worked.scroll_into_view_if_needed()
    page.screenshot(path=str(B/'research'/f'{PREFIX}-worked-screen.png'),full_page=False)
    report['screen_worked'] = page.locator('#worked').evaluate('''e=>{let a=[];for(let n=e.nextElementSibling;n&&n.tagName!=='H2';n=n.nextElementSibling)a.push(n.innerText);return {heading:e.innerText,problem_and_solution_paragraphs:a}}''')
    page.get_by_text('4. A symmetry test for the soft limit.').scroll_into_view_if_needed()
    page.screenshot(path=str(B/'research'/f'{PREFIX}-worked-last-problem-screen.png'),full_page=False)

    pdfpath=B/'research'/f'{PREFIX}-print.pdf'
    page.emulate_media(media='print')
    page.pdf(path=str(pdfpath),format='A4',print_background=True)
    report['browser']=browser.version
    report['page_errors']=page_errors
    browser.close()

doc=fitz.open(pdfpath)
thumbs=[]
all_text=[]
all_boxes=[]
for i,pdfpage in enumerate(doc):
    pix=pdfpage.get_pixmap(matrix=fitz.Matrix(0.45,0.45),alpha=False)
    thumbs.append(pix)
    rect=pdfpage.rect
    words=pdfpage.get_text('words')
    all_text.append(pdfpage.get_text())
    outside=[w for w in words if w[0] < -0.2 or w[1] < -0.2 or w[2] > rect.width+0.2 or w[3] > rect.height+0.2]
    ext=None if not words else [min(w[0] for w in words),min(w[1] for w in words),max(w[2] for w in words),max(w[3] for w in words)]
    edge=None if ext is None else {'left':ext[0],'top':ext[1],'right':rect.width-ext[2],'bottom':rect.height-ext[3]}
    all_boxes.append({'page':i+1,'size_pt':[rect.width,rect.height],'word_count':len(words),'outside_word_boxes':len(outside),
      'bbox_extents_pt':ext,'edge_clearance_pt':edge})

cols=3; rows=(len(thumbs)+cols-1)//cols; gap=20
w=max(x.width for x in thumbs); h=max(x.height for x in thumbs)
canvas=Image.new('RGB',(cols*w+(cols+1)*gap,rows*(h+26)+(rows+1)*gap),'white')
draw=ImageDraw.Draw(canvas)
for i,pix in enumerate(thumbs):
    x=gap+(i%cols)*(w+gap); y=gap+(i//cols)*(h+26+gap)
    image=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    canvas.paste(image,(x,y))
    draw.text((x,y+h+4),f'Page {i+1}',fill='black')
canvas.save(B/'research'/f'{PREFIX}-print-contact.png')

joined='\n'.join(all_text)
needles=['1. How far from the heavy pole?','2. An allowed coefficient can vanish.','3. Evaluate the threshold coefficients.','4. A symmetry test for the soft limit.',
         'The relative error is','Higher derivative and loop terms need not vanish','The signs follow from the isospin eigenvalues',
         'not a fit, uncertainty estimate or precision prediction','cannot be inferred from this example alone']
report['print']={'pdf_sha256':hashlib.sha256(pdfpath.read_bytes()).hexdigest(),'page_count':len(doc),
  'page_geometry_and_text_bounds':all_boxes,'solution_text_checks':{needle:needle in joined for needle in needles},
  'per_page_text_chars':[len(t) for t in all_text],
  'contains_figure_captions':['Fig. 65.' in t for t in all_text],
  'solution_open_state':'C65 solutions are ordinary paragraphs; their full text is checked in the generated PDF.'}
(B/'research'/f'{PREFIX}-report.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2,ensure_ascii=True))
