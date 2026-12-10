from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(); page=b.new_page(viewport={'width':1440,'height':900}); page.goto(Path('book/chapters/ch71.html').resolve().as_uri());page.evaluate('MathJax.startup.promise');page.set_viewport_size({'width':390,'height':900});print(page.evaluate('''()=>{let x=document.querySelector('.c71-eq'),y=x.firstElementChild; x.scrollLeft=100;y.scrollLeft=100;return {outer:{scroll:x.scrollLeft,style:getComputedStyle(x).overflowX,tab:x.tabIndex},inner:{scroll:y.scrollLeft,style:getComputedStyle(y).overflowX,tab:y.tabIndex,tag:y.tagName}}}'''));b.close()
