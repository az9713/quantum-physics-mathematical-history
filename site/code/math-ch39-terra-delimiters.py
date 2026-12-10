from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib, json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
    for n in (39,40,45):
        page=b.new_page(); page.goto(Path(f'book/chapters/ch{n}.html').resolve().as_uri()); page.evaluate('MathJax.startup.promise')
        found=page.evaluate(r'''()=>{let w=document.createTreeWalker(document.querySelector('main'),NodeFilter.SHOW_TEXT),a=[],x;while(x=w.nextNode()){if(x.parentElement.closest('mjx-container,script,style,code,pre'))continue;if(/\\[()[\]]/.test(x.data))a.push(x.data.trim().slice(0,140))}return a}''')
        f=Path(f'book/chapters/ch{n}.html')
        print(json.dumps({'chapter':n,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'raw_delimiter_nodes':found})); page.close()
    b.close()
