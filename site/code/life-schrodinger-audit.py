"""Author-owned documentary inventory and presentation checks; not historical acceptance."""
from pathlib import Path
import hashlib
import json
import platform
from collections import Counter
from urllib.parse import urlsplit, unquote
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
import fitz

BOOK = Path(__file__).resolve().parents[1]
TARGET = BOOK / 'lives/schrodinger.html'
OUT = BOOK / 'research'
PREFIX = 'life-schrodinger-'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
dump = lambda name, obj: (OUT / (PREFIX + name + '.json')).write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
soup = BeautifulSoup(TARGET.read_text(encoding='utf-8'), 'html.parser')
ids = [t['id'] for t in soup.select('[id]')]
assert len(ids) == len(set(ids)), [i for i,n in Counter(ids).items() if n>1]

limits = {
 's-autobio':'1992 English translation, text and listed page images inspected; late retrospective account, no German-autograph collation',
 's-dib':'Current revised institutional entry read; contradictions identified; no underlying private-file inspection',
 's-oeaw':'Institutional biography and cited archive locations read; ministerial/academy files and newspaper original not inspected',
 's-mactutor':'Historical overview and transmitted contemporary letter excerpts read; no autograph access',
 's-moore':'Publisher metadata, indexed German-translation excerpts, and passages reproduced in 2026 scholarly critique; whole book not read',
 's-brenner':'Catalogue only; private portions explicitly restricted; no private manuscript supplied by repository',
 's-anny-interview':'Catalogue identity verified; current AIP repository denied access; selected quotation via 2026 study only',
 's-uzh-profile':'Indexed institutional-profile text only; direct PDF access failed',
 's-wave1':'Local original German printed pages 361,363,376 visually inspected; C13 author ledger has broader separate inspection',
 's-wave-sequence':'Original pages 489,527,490 (III closing),734,735,756,139 (IV closing) visually inspected in portrait stream; full derivations not reinspected',
 's-meyenn':'Publisher/critical-edition identity verified; p165 letter transmitted in 2026 footnote193; full critical edition not accessed',
 's-uncertainty':'Original-publication title/page metadata verified; no technical original inspection here',
 's-nobel':'Award/citation cross-check with institutional Nobel profile; Foundation endpoint and lecture PDF failed',
 's-situation':'Original 1935 first-installment p812 visually inspected here; C23 has separate full-paper inspection',
 's-separated':'1935 p555 and1936 p446 original page images inspected; C23 has separate full-paper inspection',
 's-critical':'Publisher full-text sections2.3.3,3.2.1,3.2.2 and controlling notes read; not whole159page article; private originals uncollated',
 's-greene-nolan':'Source route within 2026 study; no separate primary testimony personally inspected',
 's-dias-foundation':'Indexed institutional-history/independent DIB chronology; direct endpoint failed',
 's-dias-teaching':'Indexed institutional-history text inspected; later direct endpoint returned PHP-not-allowed error',
 's-dias-later':'Indexed institutional-history text inspected; later direct endpoint returned PHP-not-allowed error',
 's-life-book':'Original book accessed in1992 reprint; title/preliminary material and selected chapters3–5 inspected; not whole technical work here',
 's-crick':'1953 letter image/typed content in scholarly reproduction and caption inspected; original archive not accessed; image permission not inherited',
 's-yoxen':'Crossref deposited metadata and independent bibliography confirm E.J.Yoxen,17–52; full article not inspected',
 's-unified':'Indexed scholarly-history excerpts and letter transmissions inspected; no manuscript collation',
 's-press1947':'Scholarly review p51 indexed text inspected;1947newspapers not accessed directly',
 's-jumps':'Publisher metadata and institutional bibliography; full technical papers not inspected',
 's-vienna-return':'Indexed institutional exhibit caption only; direct page later inaccessible',
 's-rs':'Institutional catalogue inspected; noted erroneous death location;1961Heitler memoir not read',
}
sources = []
for li in soup.select('ol.references > li'):
    sources.append({'id':li['id'], 'bibliographic_record':li.get_text(' ',strip=True),
      'urls':[a['href'] for a in li.select('a[href]')],
      'access_limit':limits.get(li['id'],'Selected bibliographic/institutional text inspected, not whole corpus'),
      'independent_history_review':'pending'})
dump('source-ledger', {'inspection_date':'2026-12-09','sources':sources,
  'warning':'Access statements are author reports; no source-completeness or independent acceptance claim.'})
sourceids = {s['id'] for s in sources}
events=[]
for p in soup.select('p[data-evidence]'):
    refs=[a['href'][1:] for a in p.select('a[href^="#s-"]')]
    assert all(r in sourceids for r in refs)
    heading=p.find_previous('h2')
    events.append({'id':p['id'],'anchor':'lives/schrodinger.html#'+p['id'],
      'section':heading.get_text(' ',strip=True) if heading else 'Opening',
      'claim_or_evidence_assessment':p.get_text(' ',strip=True),
      'evidence_class':p['data-evidence'],'source_ids':refs,
      'access_limits':[limits.get(r,'Selected institutional/bibliographic text inspected only') for r in refs],
      'contemporary_vs_retrospective':'Explicitly distinguished in claim, evidence class and linked source records',
      'author_source_check':'bounded; see stated access limits',
      'independent_history_review':'pending','acceptance':'not accepted'})
assert len(events)>=41
dump('event-ledger',{'events':events,'event_count':len(events),'html_sha256':sha(TARGET)})
relationships=[]
table=soup.find(id='relationship-map').find_next('table')
for i,row in enumerate(table.select('tbody tr'),1):
    cells=[td.get_text(' ',strip=True) for td in row.select('td')]
    relationships.append({'id':f'LS-R{i:02d}','subject':cells[0],'relationship_type_and_scope':cells[1],
      'documentary_basis_and_limit':cells[2],'inferred_friendship':False,
      'independent_history_review':'pending'})
dump('relationship-ledger',{'edges':relationships,'count':len(relationships),'warning':'Table is a typed documentary map; coauthorship/communication does not establish friendship.'})

im=OUT/(PREFIX+'wave1926-p363.png')
master=BOOK/'sources/primary/ch13_schrodinger1926_i.pdf'
dump('image-ledger',{'images':[{'id':'LS-IMG01','file':str(im.relative_to(BOOK)),
 'master':str(master.relative_to(BOOK)),'master_sha256':sha(master),'image_sha256':sha(im),
 'dimensions_px':[555,857],'page':363,'author':'E.Schrödinger','recipient':'printed journal readership',
 'publication':'Quantisierung als Eigenwertproblem I, Annalen der Physik79(1926),361–376',
 'source_url':'https://uni-tuebingen.de/fileadmin/Uni_Tuebingen/Fakultaeten/MathePhysik/Institute/IAP/Forschung/MOettel/Geburt_QM/schrodinger_AnnPhys_384_361_1926.pdf',
 'credit':'E.Schrödinger, Annalen der Physik79(1926),p363; public scan hosted by University of Tübingen',
 'alterations':'None; copied existing full-page raster produced from local PDF. No crop, color change, handwriting or generation.',
 'rights':'1926published printed work: US public domain since2022. No worldwide-expiry claim. Simple faithful page reproduction; no new creative image treatment.',
 'rights_basis_url':'https://cspd.law.duke.edu/publicdomainday/2026',
 'inspected':'Actual page image viewed in this author stream,2026-12-09; footnote transcription and translation checked.',
 'visible_passage':'Footnote1 acknowledges Hermann Weyl for guidance treating equation7.',
 'limit':'Does not establish friendship, private relationship, complete authorship or a modern operator-domain theorem.'}],
 'not_embedded':[{'item':'Private diaries, domestic photographs andCrick1953letter','reason':'Identity routes available but independent reuse basis not established; linked only.'}]})

local=[]
for a in soup.select('[href],[src]'):
    link=a.get('href',a.get('src'))
    u=urlsplit(link)
    if u.scheme or u.netloc:continue
    dest=(TARGET.parent/unquote(u.path)).resolve() if u.path else TARGET
    assert dest.exists(), link
    if u.fragment and dest.suffix=='.html':
        ds=BeautifulSoup(dest.read_text(encoding='utf-8'),'html.parser')
        assert ds.find(id=unquote(u.fragment)),link
    local.append(link)

report={'html_sha256':sha(TARGET),'words':len(soup.get_text(' ',strip=True).split()),
 'event_count':len(events),'relationship_edges':len(relationships),'sources':len(sources),
 'local_links_checked':len(local),'duplicate_ids':[], 'python':platform.python_version(),
 'independent_history_review':'pending','presentation_checks':[],'page_errors':[]}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
    report['browser_version']=b.version
    page=b.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1)
    page.on('pageerror',lambda e:report['page_errors'].append(str(e)))
    page.goto(TARGET.as_uri(),wait_until='load')
    page.evaluate('async()=>{if(window.MathJax?.startup?.promise)await MathJax.startup.promise}')
    for width in [1440,390]:
        page.set_viewport_size({'width':width,'height':1000})
        page.evaluate('scrollTo(0,0)')
        report['presentation_checks'].append(page.evaluate('''()=>({width:innerWidth,documentWidth:document.documentElement.scrollWidth,
          overflow:document.documentElement.scrollWidth>innerWidth+1,images:[...document.images].map(i=>({loaded:i.complete&&i.naturalWidth>0,w:i.naturalWidth,h:i.naturalHeight})),
          mathJaxPresent:!!window.MathJax,mathErrors:document.querySelectorAll('mjx-merror').length})'''))
        page.screenshot(path=str(OUT/(PREFIX+str(width)+'-opening.png')))
        for name in ['weyl-document','relationships','relationship-map','sources']:
            page.locator('#'+name).scroll_into_view_if_needed()
            page.screenshot(path=str(OUT/(PREFIX+str(width)+'-'+name+'.png')))
    # Print CSS expands details; do not mutate the screen's open/closed state.
    before=page.locator('details').evaluate_all('(els)=>els.map(e=>e.open)')
    page.emulate_media(media='print')
    report['print_detail_child_display']=page.locator('#contested-records .table-scroll').evaluate('(e)=>getComputedStyle(e).display')
    assert report['print_detail_child_display']!='none'
    page.pdf(path=str(OUT/(PREFIX+'print.pdf')),format='A4',print_background=False)
    page.emulate_media(media='screen')
    after=page.locator('details').evaluate_all('(els)=>els.map(e=>e.open)')
    assert before==after
    report['print_open_state_restored']={'before':before,'after':after}
    b.close()
pdf=fitz.open(OUT/(PREFIX+'print.pdf'))
printed='\n'.join(p.get_text() for p in pdf)
report['print_pages']=len(pdf)
report['print_evidence_table_included']='Exact dating and medical outcome' in printed
assert report['print_evidence_table_included'], 'Closed detail content omitted from print'
for idx,p in enumerate(pdf):
    if 'Exact dating and medical outcome' in p.get_text():
        p.get_pixmap().save(OUT/(PREFIX+'print-evidence.png'))
        report['print_evidence_table_page']=idx+1
pdf[0].get_pixmap().save(OUT/(PREFIX+'print-opening.png'))
assert not report['page_errors']
assert all(not r['overflow'] and not r['mathErrors'] and all(i['loaded'] for i in r['images']) for r in report['presentation_checks'])
dump('validation',report)
print(json.dumps(report,ensure_ascii=True,indent=2))
