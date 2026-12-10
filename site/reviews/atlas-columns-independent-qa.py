from playwright.sync_api import sync_playwright
from pathlib import Path
import json
P=Path('book/scientist-relationships.html').resolve();out=Path('book/reviews/atlas-columns-independent-qa.json')
with sync_playwright() as w:
 b=w.chromium.launch(headless=True,executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',args=['--allow-file-access-from-files']); p=b.new_page(viewport={'width':1440,'height':1000},accept_downloads=True);err=[];p.on('pageerror',lambda e:err.append(str(e)));p.goto(P.as_uri(),wait_until='load',timeout=60000)
 initial=p.evaluate("""() => ({node:document.querySelectorAll('#network [data-person]').length,bundles:document.querySelectorAll('#network [data-bundle]').length,status:document.querySelector('#view-count').innerText})""")
 p.click('[data-mode=all]');p.locator('#filter-details').evaluate('(e)=>e.open=true');p.check('#context')
 full=p.evaluate("""() => {const gs=[...document.querySelectorAll('#network [data-bundle]')], actual=gs.flatMap(x=>x.dataset.bundle.split(',')), expected=DATA.edges.map(x=>x.id);return {nodes:document.querySelectorAll('#network [data-person]').length, count:actual.length,unique:new Set(actual).size,missing:expected.filter(x=>!actual.includes(x)),duplicates:actual.filter((x,i)=>actual.indexOf(x)!==i),status:document.querySelector('#view-count').innerText}}""")
 checks=p.evaluate("""() => {let issues=[];for(const e of DATA.edges){selectEdge(e.id);const pane=document.querySelector('#inspector'),g=[...document.querySelectorAll('#network [data-bundle]')].find(x=>x.dataset.bundle.split(',').includes(e.id)),marked=g?.querySelector('path[marker-end]');if(!pane.innerText.includes(e.description))issues.push(e.id+': description');if(pane.querySelectorAll('.evidence-source').length!==e.evidence.length)issues.push(e.id+': evidence');if(!!marked!==e.directed)issues.push(e.id+': arrow');if(e.directed&&!pane.innerText.includes(nodeById.get(e.source).name+' → '+nodeById.get(e.target).name))issues.push(e.id+': direction');}return issues}""")
 p.click('[data-mode=bridges]');bridges=p.evaluate("""() => ({count:visible.edges.length,wrong:visible.edges.filter(e=>eraById.get(e.source)===eraById.get(e.target)).map(e=>e.id)})""")
 p.click('[data-mode=all]');p.click('[data-mode=person]');p.locator('#network [data-person=bohr]').focus();p.keyboard.press('Enter');keyboard=p.locator('#inspector h2').first.inner_text()
 p.click('[data-mode=all]')
 downloads={}
 for ident in ['export-json','export-csv','export-svg']:
  with p.expect_download() as dl:p.click('#'+ident)
  d=dl.value;downloads[ident]=d.suggested_filename;d.save_as(str(Path('book/reviews')/('atlas-columns-qa-'+d.suggested_filename)))
 result={'initial':initial,'full':full,'per_record_checks':checks,'bridges':bridges,'keyboard_person':keyboard,'downloads':downloads,'page_errors':err};out.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps(result,ensure_ascii=True),flush=True);b.close()
