from __future__ import annotations
import hashlib, json, re
from pathlib import Path
import fitz
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[2]
html=ROOT/'book/chapters/ch61.html'
outdir=ROOT/'book/research'
reviewdir=outdir
report={'sha256':hashlib.sha256(html.read_bytes()).hexdigest(),'viewports':{},'page_errors':[]}
with sync_playwright() as pw:
    browser=pw.chromium.launch()
    page=browser.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1)
    page.on('pageerror',lambda e: report['page_errors'].append(str(e)))
    page.goto(html.as_uri(),wait_until='load')
    page.evaluate('MathJax.startup.promise')
    page.evaluate('document.fonts.ready')
    page.wait_for_timeout(250)
    for width in (1440,390):
        page.set_viewport_size({'width':width,'height':1000})
        page.wait_for_timeout(200)
        js='''()=>({innerWidth,scrollWidth:document.documentElement.scrollWidth,overflow:document.documentElement.scrollWidth-innerWidth,math:document.querySelectorAll('mjx-container').length,mathErrors:document.querySelectorAll('mjx-merror,[data-mml-node="merror"]').length,rawDelimiters:(document.body.innerText.match(/\\\\\\(|\\\\\\)|\\\\\\[|\\\\\\]/g)||[]).length,brokenImages:[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src),badLocalLinks:[...document.querySelectorAll('a[href]')].filter(a=>!/^https?:|^mailto:|^#/.test(a.href)&&!fetchable(a.href)).map(a=>a.getAttribute('href')),duplicateIds:(()=>{let x=[...document.querySelectorAll('[id]')].map(e=>e.id);return [...new Set(x.filter((v,i)=>x.indexOf(v)!==i))]})()});function fetchable(url){try{return new URL(url).protocol!=='file:'||!!new XMLHttpRequest()}catch{return false}}'''
        # Local-file link existence is checked from Python, not fetch (blocked by browser policy).
        report['viewports'][str(width)]=page.evaluate('''()=>({innerWidth,scrollWidth:document.documentElement.scrollWidth,overflow:document.documentElement.scrollWidth-innerWidth,math:document.querySelectorAll('mjx-container').length,mathErrors:document.querySelectorAll('mjx-merror,[data-mml-node="merror"]').length,rawDelimiters:(document.body.innerText.match(/\\\\\\(|\\\\\\)|\\\\\\[|\\\\\\]/g)||[]).length,brokenImages:[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src),duplicateIds:(()=>{let x=[...document.querySelectorAll('[id]')].map(e=>e.id);return [...new Set(x.filter((v,i)=>x.indexOf(v)!==i))]})()})''')
        page.screenshot(path=str(outdir/f'ch61-author-{width}.png'),full_page=True)
    # Ensure print opens all six details and restores the exact prior state.
    page.set_viewport_size({'width':1440,'height':1000})
    page.evaluate('''()=>document.querySelectorAll('details.solution').forEach((e,i)=>e.open=i%2===0)''')
    before=page.evaluate('[...document.querySelectorAll("details.solution")].map(e=>e.open)')
    pdf=page.pdf(format='A4',margin={'top':'12mm','bottom':'12mm','left':'10mm','right':'10mm'},print_background=True)
    pdfpath=outdir/'ch61-author-print.pdf';pdfpath.write_bytes(pdf)
    doc=fitz.open(stream=pdf,filetype='pdf');pt=' '.join(pg.get_text() for pg in doc)
    after=page.evaluate('[...document.querySelectorAll("details.solution")].map(e=>e.open)')
    offpage=sum(1 for pg in doc for block in pg.get_text('blocks') if block[0]<-1 or block[2]>pg.rect.width+1)
    fig_pages=[i for i,pg in enumerate(doc) if 'Figure 61.1' in pg.get_text()]
    for i in sorted(set([0,len(doc)-1]+fig_pages)):
        doc[i].get_pixmap(matrix=fitz.Matrix(1.2,1.2),alpha=False).save(str(outdir/f'ch61-author-print-{i+1}.png'))
    report['print']={'pages':len(doc),'offpage_text_blocks':offpage,'figure_pages':[i+1 for i in fig_pages],'solution_markers':pt.count('Solution.'),'all_solution_problems':all(f'Problem {i}' in pt for i in range(1,7)),'states_before':before,'states_after':after,'restored':before==after,'text_chars':len(pt)}
    page.emulate_media(media='screen')
    browser.close()
# Static existence checks for links, tags, malformed math and controls.
s=html.read_text(encoding='utf-8')
s=re.sub(r'<script\b.*?</script>|<style\b.*?</style>','',s,flags=re.I|re.S)
local=[]
for href in re.findall(r'<a\b[^>]*href=["\']([^"\']+)',s,re.I):
    if href.startswith(('https://','http://','mailto:','#')): continue
    target=(html.parent/href.split('#',1)[0]).resolve()
    if not target.exists(): local.append(href)
inline=re.findall(r'\\\((.*?)\\\)',s,re.S); display=re.findall(r'\\\[(.*?)\\\]',s,re.S)
math=inline+display
report['static']={'control_bytes':[b for b in html.read_bytes() if b<32 and b not in (9,10,13)],'inline_math':len(inline),'display_math':len(display),'raw_unescaped_lt':[m[:100] for m in math if '<' in m and not re.search(r'\\(?:lt|leq|less|langle|ll)\b|&lt;',m)],'eq_tags':re.findall(r'\\tag\{(61\.\d+[a-z]?)\}',s),'local_link_failures':local,'solutions':len(re.findall(r'<details class="solution"',s))}
with sync_playwright() as pw:
    browser=pw.chromium.launch()
    page=browser.new_page(viewport={'width':390,'height':900})
    page.goto(html.as_uri(),wait_until='load');page.evaluate('MathJax.startup.promise')
    report['figure_scroll']=page.evaluate('''()=>{const e=document.querySelector('.c61-plot-scroll');if(!e)return null;const x={clientWidth:e.clientWidth,scrollWidth:e.scrollWidth,tabindex:e.getAttribute('tabindex'),role:e.getAttribute('role'),label:e.getAttribute('aria-label')};e.scrollLeft=e.scrollWidth;x.reachesRight=e.scrollLeft===e.scrollWidth-e.clientWidth;e.scrollLeft=0;return x}''')
    report['equation_scrollers']=page.evaluate('''()=>{const x=[...document.querySelectorAll('mjx-container[display="true"]')].filter(e=>e.scrollWidth>e.clientWidth+1);return {overflowing_count:x.length,unfocusable_count:x.filter(e=>e.tabIndex<0).length,unlabeled_count:x.filter(e=>!e.getAttribute('aria-label')).length,all_have_region_role:x.every(e=>e.getAttribute('role')==='region')}}''')
    page.evaluate('''()=>{const e=[...document.querySelectorAll('mjx-container[display="true"]')].find(e=>e.scrollWidth>e.clientWidth+1);e.scrollLeft=0;e.focus();window.c61EquationScroller=e}''')
    before=page.evaluate('window.c61EquationScroller.scrollLeft')
    page.keyboard.press('ArrowRight')
    after=page.evaluate('window.c61EquationScroller.scrollLeft')
    report['equation_scrollers']['keyboard_arrow_right_advances']=after>before
    browser.close()
report['author_acceptance']=bool(not report['page_errors'] and all(v['overflow']==0 and v['mathErrors']==0 and not v['brokenImages'] and not v['duplicateIds'] for v in report['viewports'].values()) and report['figure_scroll'] and report['figure_scroll']['reachesRight'] and report['equation_scrollers']['unfocusable_count']==0 and report['equation_scrollers']['unlabeled_count']==0 and report['equation_scrollers']['all_have_region_role'] and report['equation_scrollers']['keyboard_arrow_right_advances'] and report['print']['offpage_text_blocks']==0 and report['print']['all_solution_problems'] and report['print']['restored'] and not report['static']['raw_unescaped_lt'] and not report['static']['local_link_failures'])
(outdir/'ch61-browser-check.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
