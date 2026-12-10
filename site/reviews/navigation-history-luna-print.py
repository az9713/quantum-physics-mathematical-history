from pathlib import Path
import hashlib,json
import fitz
from PIL import Image
from playwright.sync_api import sync_playwright
BOOK=Path(__file__).resolve().parents[1];HTML=BOOK/'chapters'/'ch01.html';CSS=BOOK/'chapter-navigation.css'
EXPECTED='54e9f3b6557b4b604513834bd66b1ca47c3e805db9c58fbfdc5b3f7955ea672e'
CSS_EXPECTED='77b72eb3c54de32e46d73b0239cb8077753fab29eede03f2187d03af2227fc68'
start=hashlib.sha256(HTML.read_bytes()).hexdigest();css=hashlib.sha256(CSS.read_bytes()).hexdigest();assert start==EXPECTED and css==CSS_EXPECTED,(start,css)
PDF=BOOK/'reviews'/'navigation-history-luna-print.pdf';png=BOOK/'reviews'/'navigation-history-luna-print-p1.png'
with sync_playwright() as p:
 b=p.chromium.launch();page=b.new_page(viewport={'width':1200,'height':900},device_scale_factor=1)
 page.goto(HTML.as_uri(),wait_until='load');page.evaluate('MathJax.startup.promise')
 page.emulate_media(media='print')
 state=page.evaluate('''()=>({navDisplay:[...document.querySelectorAll('nav.chapter-nav')].map(n=>getComputedStyle(n).display),bodyBg:getComputedStyle(document.body).backgroundColor,htmlBg:getComputedStyle(document.documentElement).backgroundColor,mainWidth:document.querySelector('main')?.getBoundingClientRect().width})''')
 assert state['navDisplay']==['none','none'] and state['bodyBg']=='rgb(255, 255, 255)',state
 page.pdf(path=str(PDF),format='A4',print_background=True,prefer_css_page_size=True)
 b.close()
doc=fitz.open(PDF);text0=doc[0].get_text();assert len(doc)>1
assert 'Planck' in text0 or 'Chapter 1' in text0
assert 'Previous · Index' not in text0 and 'History & lives' not in text0
pix=doc[0].get_pixmap(matrix=fitz.Matrix(1,1),alpha=False);pix.save(png)
im=Image.open(png).convert('RGB');corner=[im.getpixel(x) for x in [(0,0),(im.width-1,0),(0,im.height-1),(im.width-1,im.height-1)]]
assert all(min(px)>=250 for px in corner),corner
end=hashlib.sha256(HTML.read_bytes()).hexdigest();assert end==start
res={'chapter_sha256':start,'css_sha256':css,'print_nav_display':state['navDisplay'],'body_background':state['bodyBg'],'html_background':state['htmlBg'],'pdf_pages':len(doc),'nav_labels_absent_from_first_page':True,'corner_rgb':corner,'pdf_sha256':hashlib.sha256(PDF.read_bytes()).hexdigest(),'first_page_png':str(png.relative_to(BOOK))}
(BOOK/'reviews'/'navigation-history-luna-print.json').write_text(json.dumps(res,indent=2)+'\n',encoding='utf-8');print(json.dumps(res,indent=2))
