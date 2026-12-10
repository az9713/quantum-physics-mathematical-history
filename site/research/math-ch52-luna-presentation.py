from pathlib import Path
from urllib.parse import urlparse, unquote
from html.parser import HTMLParser
from playwright.sync_api import sync_playwright
import json
root=Path(r'workspace')
html=root/'book'/'chapters'/'ch52.html'; out=root/'book'/'research'
class Links(HTMLParser):
 def __init__(self): super().__init__(); self.ids=set(); self.hrefs=[]
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if 'id' in d:self.ids.add(d['id'])
  if tag=='a' and 'href' in d:self.hrefs.append(d['href'])
p=Links();p.feed(html.read_text(encoding='utf-8'))
local=[];bad=[]
for href in p.hrefs:
 if href.startswith(('https://','http://','mailto:')):continue
 path,sep,fragment=href.partition('#')
 target=(html.parent / unquote(path)).resolve() if path else html
 exists=target.exists()
 ids=set()
 if exists and target.suffix.lower() in ('.html','.htm'):
  q=Links();q.feed(target.read_text(encoding='utf-8'));ids=q.ids
 valid=exists and (not sep or not fragment or fragment in ids)
 local.append({'href':href,'target':str(target),'exists':exists,'fragment_ok':not sep or not fragment or fragment in ids,'valid':valid})
 if not valid:bad.append(href)
with sync_playwright() as p:
 b=p.chromium.launch(headless=True)
 for w,n in [(1440,'desktop'),(390,'mobile')]:
  page=b.new_page(viewport={'width':w,'height':1000})
  page.goto(html.as_uri(),wait_until='load');page.evaluate('MathJax.startup.promise')
  fig=page.locator('figure').first
  fig.scroll_into_view_if_needed()
  page.screenshot(path=str(out/f'math-ch52-luna-figure-{n}.png'),clip=fig.bounding_box())
  info=fig.evaluate('(e)=>({box:e.getBoundingClientRect().toJSON(),clientWidth:e.clientWidth,scrollWidth:e.scrollWidth,img:e.querySelector("img").getBoundingClientRect().toJSON(),imgNatural:e.querySelector("img").naturalWidth,overflow:getComputedStyle(e).overflowX})')
  print(n,json.dumps(info))
  page.close()
 b.close()
(out/'math-ch52-luna-links.json').write_text(json.dumps({'local':local,'bad':bad},indent=2),encoding='utf-8')
print('local links',len(local),'bad',bad)
print(json.dumps(local,indent=2))
