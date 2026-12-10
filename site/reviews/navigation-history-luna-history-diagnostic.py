from pathlib import Path
import json
from playwright.sync_api import sync_playwright

BOOK=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser=p.chromium.launch()
    page=browser.new_page(viewport={'width':1440,'height':900})
    events=[]
    page.on('pageerror',lambda e:events.append({'kind':'pageerror','text':str(e)}))
    page.on('requestfailed',lambda r:events.append({'kind':'requestfailed','url':r.url,'failure':r.failure}))
    page.on('console',lambda m:events.append({'kind':'console','type':m.type,'text':m.text}) if m.type=='error' else None)
    page.goto((BOOK/'history.html').as_uri(),wait_until='load')
    result={'url':page.url,'events':events,'script_tags':page.locator('script').evaluate_all('(xs)=>xs.map(x=>({src:x.src,type:x.type,inline:x.textContent.slice(0,80)}))')}
    print(json.dumps(result,indent=2))
    browser.close()
