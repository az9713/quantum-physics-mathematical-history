"""Author-side structural, local-link and rendered-presentation checks for C12."""
from pathlib import Path
import hashlib
import json
import re
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
HTML=ROOT/'chapters/ch12.html'
source=HTML.read_text(encoding='utf-8')
soup=BeautifulSoup(source,'html.parser')
ids=[x['id'] for x in soup.select('[id]')]
assert len(ids)==len(set(ids))
assert len(re.findall(r'(?<!\\)\\\(',source))==len(re.findall(r'(?<!\\)\\\)',source))
assert len(re.findall(r'(?<!\\)\\\[',source))==len(re.findall(r'(?<!\\)\\\]',source))
segments=re.findall(r'(?<!\\)\\\((.*?)(?<!\\)\\\)|(?<!\\)\\\[(.*?)(?<!\\)\\\]',source,re.S)
for pair in segments:
    s=next(x for x in pair if x)
    depth=0
    for c in s:
        depth+=(c=='{')-(c=='}')
        assert depth>=0
    assert depth==0
    assert '<' not in s and '>' not in s
tags=re.findall(r'\\tag\{(12\.\d+)\}',source)
assert tags==[f'12.{n}' for n in range(1,64)]
broken=[]
for node in soup.select('a[href],img[src],script[src],link[href]'):
    url=node.get('href',node.get('src'))
    if not url or ':' in url:continue
    path,_,anchor=url.partition('#')
    dest=(HTML.parent/path).resolve() if path else HTML
    if not dest.exists():broken.append(url)
    elif anchor and dest.suffix=='.html':
        dom=BeautifulSoup(dest.read_text(encoding='utf-8'),'html.parser')
        if not dom.find(id=anchor):broken.append(url)
assert not broken,broken
result={'status':'author checks only; independent review pending',
 'html_sha256':hashlib.sha256(HTML.read_bytes()).hexdigest(),'bytes':HTML.stat().st_size,
 'words':len(soup.get_text(' ',strip=True).split()),'equations':len(tags),'tex_segments':len(segments),
 'propositions':len(soup.select('.prop')),'problems':len(soup.select('.problem')),
 'figures':len(soup.select('figure')),'duplicate_ids':0,'broken_local_links':0,'viewports':[]}
with sync_playwright() as play:
    browser=play.chromium.launch(channel='msedge',headless=True)
    for width,height in [(1440,1000),(390,844)]:
        page=browser.new_page(viewport={'width':width,'height':height})
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(HTML.as_uri())
        page.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise')
        page.evaluate('async()=>{await MathJax.startup.promise;}')
        data=page.evaluate('''()=>({math_containers:document.querySelectorAll('mjx-container').length,
          math_errors:document.querySelectorAll('mjx-merror,[data-mjx-error]').length,
          failed_images:[...document.images].filter(x=>!x.complete||!x.naturalWidth).length,
          document_width:document.documentElement.scrollWidth,viewport:innerWidth,
          figures:[...document.querySelectorAll('figure')].map(x=>({id:x.id,width:x.clientWidth,
            scrollWidth:x.scrollWidth,captionPrefix:getComputedStyle(x.querySelector('figcaption'),'::before').content})),
          display_overflows:[...document.querySelectorAll('mjx-container[display="true"]')].filter(x=>x.scrollWidth>x.clientWidth+1).length})''')
        assert data['math_containers']>700,data
        assert data['math_errors']==0,data
        assert data['failed_images']==0,data
        assert data['document_width']<=width+1,data
        assert not errors,errors
        page.screenshot(path=str(ROOT/'research'/f'ch12-opening-{width}.png'))
        for anchor in ['cutoff-figure','modes-figure','noise-figure','born-jordan-ordering','relative-action','problem-angular']:
            page.locator('#'+anchor).scroll_into_view_if_needed()
            page.screenshot(path=str(ROOT/'research'/f'ch12-{anchor}-{width}.png'))
        page.evaluate("dispatchEvent(new Event('beforeprint'))")
        assert page.locator('.problem details[open]').count()==9
        page.evaluate("dispatchEvent(new Event('afterprint'))")
        assert page.locator('.problem details[open]').count()==0
        data['print_solutions']='9 opened and prior closed states restored'
        result['viewports'].append(data)
        page.close()
    browser.close()
(ROOT/'research/ch12-author-checks.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
