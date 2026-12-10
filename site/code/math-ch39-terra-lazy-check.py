from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path('book').resolve()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
 for c in ('39','40'):
  page=b.new_page();page.goto((root/'chapters'/('ch'+c+'.html')).as_uri());page.evaluate('MathJax.startup.promise')
  result=page.evaluate('''async()=>{await Promise.all([...document.images].map(async i=>{i.loading='eager';try{await i.decode()}catch(e){}}));return {bad:[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src),raw:[...document.querySelectorAll('main p')].filter(e=>e.textContent.includes('\\\\(')).map(e=>e.textContent.slice(0,350)), svgErrors:[...document.querySelectorAll('mjx-merror,[data-mml-node="merror"]')].map(e=>e.textContent)}}''')
  print(c,json.dumps(result));page.close()
 b.close()
