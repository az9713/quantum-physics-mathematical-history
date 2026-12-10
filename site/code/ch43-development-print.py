from pathlib import Path
from playwright.sync_api import sync_playwright
import json,hashlib
p=Path('book/chapters/ch43.html').resolve(); output=Path('book/research/ch43-development-print.pdf').resolve()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
 page=b.new_page(viewport={'width':1440,'height':1000});page.goto(p.as_uri());page.evaluate('()=>MathJax.startup.promise.then(()=>undefined)');page.emulate_media(media='print');page.pdf(path=str(output),format='A4',print_background=True,prefer_css_page_size=True);b.close()
print(hashlib.sha256(output.read_bytes()).hexdigest())
