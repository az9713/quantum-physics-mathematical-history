from pathlib import Path
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from urllib.parse import urlsplit
import json,hashlib,fitz
b=Path(__file__).resolve().parents[1]
p=b/'chapters/ch36.html'
r=b/'research'
s=BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser')
data=dict(hash=hashlib.sha256(p.read_bytes()).hexdigest(),links=0,errors=[],words=len(s.get_text(' ',strip=True).split()))
for a in s.select('[href],[src]'):
    u=urlsplit(a.get('href') or a['src'])
    if u.scheme:continue
    f=(p.parent/u.path).resolve() if u.path else p
    data['links']+=1
    if not f.exists() or (u.fragment and f.suffix=='.html' and not BeautifulSoup(f.read_text(encoding='utf-8'),'html.parser').find(id=u.fragment)):data['errors'].append(u.geturl())
with sync_playwright() as driver:
    browser=driver.chromium.launch()
    page=browser.new_page(viewport={'width':1440,'height':980})
    page.on('pageerror',lambda e:data['errors'].append(str(e)))
    page.goto(p.as_uri())
    page.evaluate('MathJax.startup.promise')
    page.evaluate('document.fonts.ready')
    page.evaluate('document.querySelectorAll("details").forEach(d=>d.open=true)')
    for w in (1440,390,794):
        page.set_viewport_size({'width':w,'height':980})
        if w==794:page.emulate_media(media='print')
        page.wait_for_timeout(350)
        data[w]=page.evaluate('''()=>({overflow:document.documentElement.scrollWidth-innerWidth,math:document.querySelectorAll('mjx-container').length,merrors:[...document.querySelectorAll('[data-mml-node="merror"],mjx-merror')].map(x=>x.outerHTML.slice(0,300)),broken:[...document.images].filter(x=>!x.naturalWidth).map(x=>x.src),details:document.querySelectorAll('details[open]').length,wide:[...document.querySelectorAll('mjx-container[display="true"]')].filter(x=>x.scrollWidth>x.clientWidth+3).length})''')
        data[w]['wide_ids']=page.evaluate("""()=>[...document.querySelectorAll('mjx-container[display="true"]')].filter(x=>x.scrollWidth>x.clientWidth+3).map(x=>[x.parentElement.id,x.scrollWidth,x.clientWidth])""")
        if w==1440:
            for i,img in enumerate(page.locator('figure img').all()):
                img.screenshot(path=str(r/f'ch36-actual-{i}.png'))
        if w!=794:page.screenshot(path=str(r/f'ch36-view-{w}.png'))
    state='[...document.querySelectorAll("details")].map(x=>x.open)'
    page.evaluate('document.querySelectorAll("details").forEach((d,i)=>d.open=i%2===0)')
    data['before']=page.evaluate(state)
    page.evaluate('window.addEventListener("beforeprint",()=>window.printOpen=document.querySelectorAll("details[open]").length)')
    pdf=page.pdf(format='A4',margin=dict(top='12mm',bottom='12mm',left='10mm',right='10mm'))
    (r/'ch36-proof.pdf').write_bytes(pdf)
    doc=fitz.open(stream=pdf,filetype='pdf')
    data['pages']=len(doc)
    data['printedSolutions']=sum(p.get_text().splitlines().count("Solution") for p in doc)
    data['outside']=sum(1 for leaf in doc for block in leaf.get_text('blocks') if block[0]<-1 or block[2]>leaf.rect.width+1)
    assert data['outside']==0
    data['printOpen']=page.evaluate('window.printOpen')
    data['after']=page.evaluate(state)
    browser.close()
(r/'ch36-validation.json').write_text(json.dumps(data,indent=2))
print(data['hash'],data[1440]['wide_ids'],data[794]['wide_ids'],data['pages'],data['printedSolutions'],data['errors'])
assert data['before']==data['after'] and data['printOpen']==7 and not data['errors']
for w in (1440,390,794): assert data[w]['overflow']==0 and not data[w]['merrors'] and not data[w]['broken']
assert data['printedSolutions']==7 and all(data[w]['math']==json.loads((r/'ch36-ledger.json').read_text('utf8'))['counts']['math'] for w in (1440,390,794))

