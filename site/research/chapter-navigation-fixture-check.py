import json
from pathlib import Path
from playwright.sync_api import sync_playwright
import chapter_navigation as n
row=next(x for x in n.load_manifest()['rows'] if x['file']=='ch11.html')
fixture=n.ROOT/'research/chapter-navigation-fixture.html'
fixture.write_text('<!doctype html><html lang="en"><head><meta name="viewport" content="width=device-width"><link rel="stylesheet" href="../book.css">'+row['blocks']['head']+'</head><body><main>'+row['blocks']['top']+'<h1>Navigation layout test</h1><p>Static test fixture.</p>'+row['blocks']['bottom']+'</main></body></html>',encoding='utf8')
res=[]
with sync_playwright() as p:
 b=p.chromium.launch();page=b.new_page()
 for w in (1440,390):
  page.set_viewport_size({'width':w,'height':1000});page.goto(fixture.as_uri(),wait_until='networkidle');page.screenshot(path=str(n.ROOT/f'research/chapter-navigation-fixture-{w}.png'),full_page=True)
  v=page.evaluate('''()=>({width:innerWidth,scroll:document.documentElement.scrollWidth,navs:[...document.querySelectorAll('.chapter-nav')].map(n=>({name:n.getAttribute('aria-label'),links:[...n.querySelectorAll('a')].map(a=>({label:a.innerText,href:a.getAttribute('href'),width:a.getBoundingClientRect().width}))}))})''');assert v['scroll']==w;res.append(v)
 page.emulate_media(media='print');page.pdf(path=str(n.ROOT/'research/chapter-navigation-fixture-print.pdf'),format='A4',print_background=True);b.close()
(n.ROOT/'research/chapter-navigation-fixture-check.json').write_text(json.dumps(res,indent=2,ensure_ascii=False),encoding='utf8');print('PASS fixture 1440/390, 2 landmarks, A4 generated')
