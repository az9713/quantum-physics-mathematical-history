from pathlib import Path
from playwright.sync_api import sync_playwright
import json
B=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch()
 page=b.new_page(viewport={'width':1440,'height':1100},device_scale_factor=1)
 page.goto(Path(r'[local-home]\Downloads\my_history_book\heat-atoms-network.html').as_uri())
 page.screenshot(path=str(B/'research/atlas-reference-heat-atoms.png'),full_page=True)
 errors=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto((B/'scientist-relationships.html').as_uri())
 page.screenshot(path=str(B/'research/atlas-columns-desktop.png'),full_page=True)
 print(json.dumps({'errors':errors,'nodes':page.locator('#network g[data-person]').count(),'links':page.locator('#network g[data-edge]').count(),'status':page.locator('#view-count').inner_text(),'documentWidth':page.evaluate('document.documentElement.scrollWidth'),'canvas':page.locator('#network').evaluate('x=>({w:x.getBoundingClientRect().width,h:x.getBoundingClientRect().height})')}))
 page.locator('[data-mode=all]').click()
 page.screenshot(path=str(B/'research/atlas-columns-all.png'),full_page=True)
 page.set_viewport_size({'width':390,'height':844})
 page.locator('#reset').click()
 page.screenshot(path=str(B/'research/atlas-columns-mobile.png'),full_page=True)
 b.close()
