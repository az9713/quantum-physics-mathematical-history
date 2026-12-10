"""Verify only the new audit reader; do not open any chapter in a browser."""
from pathlib import Path
from urllib.parse import urlsplit,unquote
from collections import Counter
import hashlib,json
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
B=Path(__file__).resolve().parents[1]
P=B/'incomplete-work.html'
D=json.loads((B/'research/book-incomplete-work.json').read_text(encoding='utf-8'))
assert D['statistics']['main_drafts']==72
assert D['statistics']['bounded_review_checkpoint']==66
assert D['statistics']['pending_main_cycle']==6
assert D['statistics']['supplement_files']==23
assert len(D['main_chapters'])==72
assert sum(x['checkpoint'].startswith('Pending') for x in D['main_chapters'])==6
assert {x['id'] for x in D['main_chapters'] if x['checkpoint'].startswith('Pending')}=={'C43','C44','C46','C55','C60','C61'}
# Ensure the audit did not alter any read source.
for rel,digest in D['input_sha256'].items():
 assert hashlib.sha256((B/rel).read_bytes()).hexdigest()==digest,rel
s=BeautifulSoup(P.read_text(encoding='utf-8'),'html.parser')
ids=[x['id'] for x in s.select('[id]')]
assert len(ids)==len(set(ids))
assert len(s.select('.work-item'))==D['statistics']['action_register_entries']
assert len(s.select('.ledger-task'))==D['statistics']['explicit_ledger_task_or_limit_records']
assert len(s.select('.structured-record'))==D['statistics']['structured_open_status_records']
assert len(s.select('.evidence-record'))==D['statistics']['flagged_evidence_passages']
assert len(s.select('.source-record'))==D['statistics']['source_caveat_records']
assert not s.select('iframe,embed,object,img,link[rel=stylesheet],script[src]')
cache={P:s}
link_errors=[];link_count=0
for a in s.select('a[href]'):
 u=urlsplit(a['href'])
 if u.scheme or u.netloc:continue
 target=(P.parent/unquote(u.path)).resolve() if u.path else P
 if not target.exists():link_errors.append(a['href']);continue
 if u.fragment and target.suffix=='.html':
  if target not in cache:cache[target]=BeautifulSoup(target.read_text(encoding='utf-8'),'html.parser')
  if cache[target].find(id=unquote(u.fragment)) is None:link_errors.append(a['href'])
 link_count+=1
assert not link_errors,link_errors
report={'html_sha256':hashlib.sha256(P.read_bytes()).hexdigest(),
 'statistics':D['statistics'],'unchanged_hashed_inputs':len(D['input_sha256']),
 'checked_local_links':link_count,'link_errors':link_errors,'viewports':[],
 'scope':'Only incomplete-work.html was rendered. No chapter reader was opened, copied, embedded or rehosted.'}
with sync_playwright() as pw:
 browser=pw.chromium.launch()
 for width in (1440,390):
  page=browser.new_page(viewport={'width':width,'height':1000})
  errors=[];requests=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.on('request',lambda r:requests.append(r.url))
  page.goto(P.as_uri(),wait_until='load')
  page.evaluate('document.fonts.ready')
  fit=page.evaluate('({width:innerWidth,documentWidth:document.documentElement.scrollWidth})')
  assert fit['width']==fit['documentWidth'],fit
  page.screenshot(path=str(B/'research'/f'book-incomplete-work-{width}.png'))
  page.locator('#area-filter').select_option('C61')
  c61=page.locator('.work-item:not([hidden])').count()
  assert c61==4,c61
  page.locator('#work-search').fill('unlikely-audit-query-no-match')
  assert page.locator('.work-item:not([hidden])').count()==0
  assert page.locator('#no-results').is_visible()
  # Test repeated beforeprint and restoration with zero-result and mixed states.
  print_result=page.evaluate("""()=>{
   const ds=[...document.querySelectorAll("details")];
   ds[0].open=true;ds[1].open=false;ds[2].open=true;
   const before=ds.map(e=>e.open);
   const noResultBefore=document.querySelector("#no-results").hidden;
   const hiddenBefore=[...document.querySelectorAll(".work-item")].map(e=>e.hidden);
   dispatchEvent(new Event("beforeprint"));
   dispatchEvent(new Event("beforeprint"));
   const expanded=ds.every(e=>e.open);
   const allWorkVisible=[...document.querySelectorAll(".work-item")].every(e=>!e.hidden);
   dispatchEvent(new Event("afterprint"));
   return {expanded,allWorkVisible,restored:ds.every((e,i)=>e.open===before[i]),
    hiddenRestored:[...document.querySelectorAll(".work-item")].every((e,i)=>e.hidden===hiddenBefore[i]),
    noResultsRestored:document.querySelector("#no-results").hidden===noResultBefore};
  }""")
  assert all(print_result.values()),print_result
  page.locator('#reset').click()
  assert page.locator('.work-item:not([hidden])').count()==len(D['actions'])
  field=page.locator('input[data-filter="#source-records .source-record"]')
  field.fill('Goldstone')
  source_matches=page.locator('#source-records .source-record:not([hidden])').count()
  assert 0<source_matches<len(D['source_access_caveats'])
  field.fill('')
  # A wide table is intentionally scrollable on a phone, not wider than the page.
  region=page.locator('#chapters .table-wrap')
  region.scroll_into_view_if_needed();region.focus()
  left=region.evaluate('(e)=>e.scrollLeft')
  page.keyboard.press('ArrowRight');page.wait_for_timeout(200)
  right=region.evaluate('(e)=>e.scrollLeft')
  if width==390:assert right>left,(left,right)
  page.screenshot(path=str(B/'research'/f'book-incomplete-work-chapters-{width}.png'))
  assert not errors,errors
  assert requests==[P.as_uri()],requests
  report['viewports'].append({'viewport':width,'document_width':fit['documentWidth'],
    'C61_filtered_items':c61,'source_search_matches':source_matches,
    'print_state':print_result,'table_scroll_before':left,'table_scroll_after':right,
    'page_errors':errors,'loaded_resources':requests})
  page.close()
 browser.close()
report['result']='PASS'
(B/'reviews/book-incomplete-work-check.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'result':'PASS','unchanged_inputs':report['unchanged_hashed_inputs'],
 'local_links':link_count,'action_items':len(D['actions']),'viewports':[1440,390],
 'chapter_readers_opened':0},indent=2))
