"""Author-owned documentary inventory and browser/print checks; not historical acceptance."""
from pathlib import Path
from collections import Counter
from urllib.parse import urlsplit,unquote
import hashlib,json,platform
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
import fitz

BOOK=Path(__file__).resolve().parents[1]
OUT=BOOK/'research'
TARGET=BOOK/'lives/pauli.html'
PREFIX='life-pauli-'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def dump(name,obj):
    (OUT/(PREFIX+name+'.json')).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
soup=BeautifulSoup(TARGET.read_text(encoding='utf-8'),'html.parser')
ids=[e['id'] for e in soup.select('[id]')]
assert len(ids)==len(set(ids)),Counter(ids)
sources=[]
for li in soup.select('ol.references>li'):
    sources.append({'id':li['id'],'bibliography_and_exact_access_limit':li.get_text(' ',strip=True),
      'urls':[a['href'] for a in li.select('a[href]')],
      'independent_historical_review':'pending'})
dump('source-ledger',{'inspection_date':'2026-12-09','sources':sources,
 'scope':'Access limits are contained in each source record. Selected sources are not a lifetime corpus audit.'})
sourceids={s['id'] for s in sources}
events=[]
for p in soup.select('p[data-evidence]'):
    refs=[a['href'][1:] for a in p.select('a[href^="#s-"]')]
    assert all(r in sourceids for r in refs)
    events.append({'id':p['id'],'anchor':'lives/pauli.html#'+p['id'],
     'claim_or_evidence_assessment':p.get_text(' ',strip=True),'evidence_class':p['data-evidence'],
     'source_ids':refs,'contemporary_vs_retrospective':'Explicit in evidence class, prose and source access records',
     'access_scope':'See exact linked source records; no catalogue or retrospective text upgraded to manuscript inspection',
     'author_check':'bounded source check; not acceptance','independent_historical_review':'pending','acceptance':'not accepted'})
assert len(events)>=41
dump('event-ledger',{'html_sha256':sha(TARGET),'count':len(events),'events':events})
edges=[]
table=soup.find(id='relationships').find_next('table')
for i,row in enumerate(table.select('tbody tr'),1):
    t=[td.get_text(' ',strip=True) for td in row.select('td')]
    edges.append({'id':f'LP-R{i:02d}','subject':t[0],'relationship_type':t[1],
       'evidence_and_limit':t[2],'independent_historical_review':'pending'})
dump('relationship-ledger',{'count':len(edges),'edges':edges,'warning':'Each edge has a type. Coauthorship does not automatically establish friendship.'})
master=OUT/(PREFIX+'exclusion1925.pdf')
im=OUT/(PREFIX+'exclusion1925-p1.png')
pix=fitz.Pixmap(str(im))
dump('image-ledger',{'images':[{'id':'LP-IMG01','file':str(im.relative_to(BOOK)),
 'master':str(master.relative_to(BOOK)),'master_sha256':sha(master),'image_sha256':sha(im),
 'dimensions_px':[pix.width,pix.height],'printed_page':765,
 'source_url':'https://galileo-unbound.blog/wp-content/uploads/2024/12/bf02980631-1.pdf',
 'author':'W. Pauli jr.','publication':'Zeitschrift für Physik 31 (1925), 765–783',
 'document_identity':'Published first page: German title, author/Hamburg, receipt 16 January 1925, opening programme.',
 'alterations':'None; full-page raster rendered from local master, no crop or generated element.',
 'rights_basis':'Published 1925 work, U.S. public domain; worldwide expiry not asserted.',
 'rights_reference':'https://cspd.law.duke.edu/publicdomainday/2026',
 'inspection':'Actual image, caption and short German receipt/English translation checked.',
 'limit':'Receipt is not conception/publication day; original provisional programme is not a complete modern proof.'}],
 'linked_not_embedded':['Private Pauli/Jung correspondence: no reproduction permission inherited',
 '1942 official letter first page and 1945 archival copy: inspected, linked, no new image licence',
 '1930 neutrino letter: typed-copy packet and translations inspected; no autograph or image licence claimed',
 'Family photographs and Gamow sketch: no new authenticated reuse basis']})
checked=[]
for a in soup.select('[href],[src]'):
    link=a.get('href',a.get('src'));u=urlsplit(link)
    if u.scheme or u.netloc:continue
    dest=(TARGET.parent/unquote(u.path)).resolve() if u.path else TARGET
    assert dest.exists(),link
    if u.fragment and dest.suffix=='.html':
        assert BeautifulSoup(dest.read_text(encoding='utf-8'),'html.parser').find(id=unquote(u.fragment)),link
    checked.append(link)
report={'html_sha256':sha(TARGET),'words':len(soup.get_text(' ',strip=True).split()),
 'events':len(events),'relationship_edges':len(edges),'source_records':len(sources),
 'local_links_checked':len(checked),'duplicate_ids':[],'python':platform.python_version(),
 'viewports':[],'page_errors':[],'independent_historical_review':'pending'}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
    report['browser_version']=b.version
    page=b.new_page(viewport={'width':1440,'height':1000})
    page.on('pageerror',lambda e:report['page_errors'].append(str(e)))
    page.goto(TARGET.as_uri(),wait_until='load')
    page.evaluate('async()=>{if(window.MathJax?.startup?.promise)await MathJax.startup.promise}')
    for w in [1440,390]:
        page.set_viewport_size({'width':w,'height':1000});page.evaluate('scrollTo(0,0)')
        report['viewports'].append(page.evaluate('''()=>({width:innerWidth,documentWidth:document.documentElement.scrollWidth,
          overflow:document.documentElement.scrollWidth>innerWidth+1,images:[...document.images].map(i=>({loaded:i.complete&&i.naturalWidth>0,w:i.naturalWidth,h:i.naturalHeight})),
          mathJaxPresent:!!window.MathJax,mathErrors:document.querySelectorAll('mjx-merror').length})'''))
        page.screenshot(path=str(OUT/(PREFIX+str(w)+'-opening.png')))
        for name in ['document1925','household','jung','exile','princeton','lastyears','relationships','sources']:
            page.locator('#'+name).scroll_into_view_if_needed()
            page.screenshot(path=str(OUT/(PREFIX+str(w)+'-'+name+'.png')))
        if w==390:
            table=page.locator('.table-scroll');table.scroll_into_view_if_needed()
            table.evaluate('(e)=>e.scrollLeft=e.scrollWidth')
            report['mobile_relationship_table_scroll']=table.evaluate('(e)=>({clientWidth:e.clientWidth,scrollWidth:e.scrollWidth,scrollLeft:e.scrollLeft,tabindex:e.getAttribute("tabindex")})')
            assert report['mobile_relationship_table_scroll']['tabindex']=='0'
            page.screenshot(path=str(OUT/(PREFIX+'390-relationships-right.png')))
    before=page.locator('details').evaluate_all('(es)=>es.map(e=>e.open)')
    page.emulate_media(media='print')
    page.pdf(path=str(OUT/(PREFIX+'print.pdf')),format='A4',print_background=False)
    page.emulate_media(media='screen')
    after=page.locator('details').evaluate_all('(es)=>es.map(e=>e.open)')
    report['print_state_restored']={'before':before,'after':after}
    assert before==after
    b.close()
pdf=fitz.open(OUT/(PREFIX+'print.pdf'));txt='\n'.join(p.get_text() for p in pdf)
report['print_pages']=len(pdf)
report['print_complete']=all(s in txt for s in ['Wolfgang Pauli','These records leave more than','A typed relationship map','Sources and exact access limits'])
assert report['print_complete']
pdf[0].get_pixmap().save(OUT/(PREFIX+'print-opening.png'))
for i,p in enumerate(pdf):
    if 'When Zurich pressed him' in p.get_text():
        p.get_pixmap().save(OUT/(PREFIX+'print-letter1942.png'));report['print_letter1942_page']=i+1;break
pdf[-2].get_pixmap().save(OUT/(PREFIX+'print-final-sources.png'))
pdf[-1].get_pixmap().save(OUT/(PREFIX+'print-lastpage.png'))
assert not report['page_errors']
assert all(not v['overflow'] and not v['mathErrors'] and all(i['loaded'] for i in v['images']) for v in report['viewports'])
dump('validation',report)
print(json.dumps(report,ensure_ascii=True,indent=2))
