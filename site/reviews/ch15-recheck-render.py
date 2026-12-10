from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch()
 page=b.new_page(viewport={'width':1100,'height':840})
 for x in ('stark','radial'):
  p=Path('book/figures/ch15-'+x+'.svg').resolve()
  page.set_content('<img style="width:1080px" src="data:image/svg+xml;base64,'+__import__('base64').b64encode(p.read_bytes()).decode()+'">')
  page.locator('img').screenshot(path=f'book/reviews/ch15-recheck-p{x}svg.png')
 b.close()
