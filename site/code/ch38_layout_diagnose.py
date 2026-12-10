from pathlib import Path
import json
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",headless=True)
 page=b.new_page(viewport={"width":794,"height":1000})
 page.goto((ROOT/"chapters/ch38.html").as_uri(),wait_until="load")
 page.evaluate("()=>MathJax.startup.promise.then(()=>undefined)")
 page.emulate_media(media="print")
 rows=page.evaluate("""()=>[...MathJax.startup.document.math].filter(m=>m.display&&m.typesetRoot.scrollWidth>m.typesetRoot.clientWidth+1).map(m=>({tex:m.math,width:m.typesetRoot.scrollWidth,client:m.typesetRoot.clientWidth}))""")
 print(json.dumps(rows,indent=2))
 (ROOT/"research/ch38-layout-overflow.json").write_text(json.dumps(rows,indent=2),encoding="utf-8")
 b.close()
