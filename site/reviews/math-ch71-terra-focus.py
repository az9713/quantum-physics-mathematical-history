from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(); page=b.new_page(viewport={'width':390,'height':900}); page.goto(Path('book/chapters/ch71.html').resolve().as_uri()); page.evaluate('MathJax.startup.promise'); print(page.evaluate('''()=>{let a=[...document.querySelectorAll('.c71-eq')].filter(x=>x.scrollWidth>x.clientWidth+1),f=document.querySelector('figure');return {long:a.length,notFocusable:a.filter(x=>x.tabIndex<0||getComputedStyle(x).overflowX!=='auto').length,figure:{tabIndex:f.tabIndex,width:f.clientWidth,scrollWidth:f.scrollWidth}}}''')); b.close()
