from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
    pg=b.new_page(); pg.goto(Path('book/chapters/ch45.html').resolve().as_uri()); pg.evaluate('MathJax.startup.promise')
    for x in pg.evaluate(r'''()=>[...document.querySelectorAll('main p')].filter(p=>p.textContent.includes('\\(')).map(p=>p.outerHTML)'''): print(x[:2000])
    b.close()
