from playwright.sync_api import sync_playwright
from pathlib import Path
b=Path(__file__).resolve().parents[1]
with sync_playwright() as driver:
 br=driver.chromium.launch()
 page=br.new_page(viewport={'width':1300,'height':2080})
 page.goto('https://www.scribd.com/document/962490056/Edwards-1975',wait_until='domcontentloaded',timeout=45000)
 page.wait_for_timeout(3500)
 print(page.title(),page.locator('.outer_page').count(),page.locator('body').inner_text()[:600].encode('ascii','ignore'))
 page.screenshot(path=str(b/'research/ch34-site.png'))
 for i,x in enumerate(page.locator('.outer_page').all()):
  x.evaluate("e=>e.scrollIntoView({block:'center'})");page.wait_for_timeout(2900)
  print(i,x.inner_text()[:70].encode('ascii','ignore'),flush=True)
  x.screenshot(path=str(b/f'research/ch34-eapage-{i}.png'),timeout=5000)
 br.close()

