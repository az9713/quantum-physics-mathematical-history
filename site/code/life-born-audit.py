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
TARGET=BOOK/'lives/born.html'
PREFIX='life-born-'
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
    events.append({'id':p['id'],'anchor':'lives/born.html#'+p['id'],
     'claim_or_evidence_assessment':p.get_text(' ',strip=True),'evidence_class':p['data-evidence'],
     'source_ids':refs,'contemporary_vs_retrospective':'Explicit in evidence class, prose and source access records',
     'access_scope':'See exact linked source records; no catalogue or retrospective text upgraded to manuscript inspection',
     'author_check':'bounded source check; not acceptance','independent_historical_review':'pending','acceptance':'not accepted'})
assert len(events)>=41
dump('event-ledger',{'html_sha256':sha(TARGET),'count':len(events),'events':events})
REL_LEVELS=[['scholarly-genealogy', 'later-family-memory'], ['genealogy', 'contemporary-translated-correspondence', 'later-family-memory', 'publication-record'], ['genealogy', 'translator-title-page', 'later-son-testimony'], ['later-son-testimony'], ['notebook-reproduction', 'original-dissertation-title-reproduction', 'scholarly-history'], ['contemporary-original-papers', 'later-first-person-conference-address'], ['contemporary-edited-translated-letters', 'later-family-memory', 'public-manifesto'], ['appointment-history', 'original-publication-credit', 'later-autobiography'], ['original-bibliographic-trail', 'scholarly-biography', 'later-funding-memory'], ['contemporary-coauthored-paper', 'original-letter-locator-through-modern-historian', 'letter-excerpt-through-institution'], ['contemporary-papers', 'contemporary-book', 'later-memories'], ['contemporary-publication', 'uninspected-review-locator'], ['contemporary-original-acknowledgement', 'publication-record', 'retrospective-Nobel-account'], ['contemporary-coauthored-paper', 'institutional-doctoral-history'], ['publication-record', 'institutional-doctoral-history'], ['family-memory', 'employment-history'], ['indexed-original-first-page', 'scholarly-field-history'], ['institutional-history-quoting-records', 'later-memoir'], ['original-publisher-abstracts', 'publication-record'], ['original-book-catalogue', 'later-first-person-address', 'independent-doctorate-record'], ['original-joint-preface', 'later-Wolf-via-Knight-recollection'], ['archive-catalogue', 'later-family-memory', 'contemporary-public-manifesto']]
edges=[]
table=soup.find(id='relationships').find_next('table')
for i,row in enumerate(table.select('tbody tr'),1):
    t=[td.get_text(' ',strip=True) for td in row.select('td')]
    edges.append({'id':f'LB-R{i:02d}','subject':t[0],'relationship_type':t[1],
       'evidence_and_limit':t[2],'source_ids':[a['href'][1:] for a in row.select('a[href^="#s-"]')],
       'evidence_levels':REL_LEVELS[i-1],'access_limits':'Exact inspection scope in linked source records; narrative retains mediation and missing private records',
       'independent_historical_review':'pending'})
dump('relationship-ledger',{'count':len(edges),'edges':edges,'warning':'Each edge has a type. Coauthorship does not automatically establish friendship.'})
master=OUT/(PREFIX+'collision1926.pdf')
im=OUT/(PREFIX+'collision1926-p3.png')
pix=fitz.Pixmap(str(im))
dump('image-ledger',{'images':[{'id':'LB-IMG01','file':str(im.relative_to(BOOK)),
 'master':str(master.relative_to(BOOK)),'master_sha256':sha(master),'image_sha256':sha(im),
 'dimensions_px':[pix.width,pix.height],'printed_page':865,
 'source_url':'https://www.fisicafundamental.net/relicario/doc/Born-1926.pdf',
 'author':'Max Born','publication':'Zeitschrift fuer Physik 37 (1926), 863-867',
 'document_identity':'Published p. 865: collision calculation, amplitude/probability statement, correction footnote explicitly specifying square.',
 'alterations':'None; full-page raster rendered from local original master; HTML transcription combines printed two-tier subscript nm above tau as nm,tau, explicitly explained in prose.',
 'german_transcription':'Anmerkung bei der Korrektur: Genauere Überlegung zeigt, daß die Wahrscheinlichkeit dem Quadrat der Größe Φ_{nm,τ} proportional ist.',
 'english_translation':'Note added in proof: Closer consideration shows that the probability is proportional to the square of the quantity Phi_{nm,tau}.',
 'rights_basis':'Published 1926 work, U.S. public domain; worldwide expiry not asserted.',
 'rights_reference':'https://cspd.law.duke.edu/publicdomainday/2026',
 'inspection':'Actual page image, correction footnote, HTML caption/transcription/translation checked.',
 'tau_notation':'Printed nm above tau preserved in the regularized HTML subscript; tau is incident translational energy (p. 865).',
 'limit':'Published correction is not a private diary, proof of the entire modern rule, or a dated mental event.'}],
 'linked_not_embedded':['Family photographs with separately identified third-party copyrights',
 'Born family letter transcription with no individual date/shelfmark or autograph inspection',
 '1933 Heisenberg letter and 1947 Born letter known through identified excerpts',
 'IISc appointment-letter illustration with no inherited licence',
 'Official naturalisation text parsed remotely; local retrieval was access-denied and not used as facsimile']})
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
        for name in ['education','household','document1926','persecution','edinburgh','return','lastyears','relationships','sources']:
            page.locator('#'+name).scroll_into_view_if_needed()
            page.screenshot(path=str(OUT/(PREFIX+str(w)+'-'+name+'.png')))
        if w==390:
            table=page.locator('.table-scroll');table.scroll_into_view_if_needed()
            table.evaluate('(e)=>e.scrollLeft=e.scrollWidth')
            report['mobile_relationship_table_scroll']=table.evaluate('(e)=>({clientWidth:e.clientWidth,scrollWidth:e.scrollWidth,scrollLeft:e.scrollLeft,tabindex:e.getAttribute("tabindex")})')
            assert report['mobile_relationship_table_scroll']['tabindex']=='0'
            page.locator('#relationships').scroll_into_view_if_needed()
            table.evaluate('(e)=>e.scrollLeft=0')
            page.screenshot(path=str(OUT/(PREFIX+'390-relationships-left.png')))
            table.focus();page.keyboard.press('ArrowRight');page.wait_for_timeout(160)
            report['mobile_table_keyboard_scroll']=table.evaluate('(e)=>({scrollLeft:e.scrollLeft,focused:document.activeElement===e})')
            assert report['mobile_table_keyboard_scroll']['focused'] and report['mobile_table_keyboard_scroll']['scrollLeft']>0
            table.evaluate('(e)=>e.scrollLeft=e.scrollWidth')
            page.locator('#relationships').scroll_into_view_if_needed()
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
report['print_complete']=all(s in txt for s in ['Max Born','These records leave more than','A typed relationship map','Sources and exact access limits'])
assert report['print_complete']
pdf[0].get_pixmap().save(OUT/(PREFIX+'print-opening.png'))
for i,p in enumerate(pdf):
    if 'Born and Robert Oppenheimer' in p.get_text():
        p.get_pixmap().save(OUT/(PREFIX+'print-molecules.png'));report['print_molecules_page']=i+1;break
pdf[-2].get_pixmap().save(OUT/(PREFIX+'print-final-sources.png'))
pdf[-1].get_pixmap().save(OUT/(PREFIX+'print-lastpage.png'))
assert not report['page_errors']
assert all(not v['overflow'] and not v['mathErrors'] and all(i['loaded'] for i in v['images']) for v in report['viewports'])
dump('validation',report)
print(json.dumps(report,ensure_ascii=True,indent=2))
