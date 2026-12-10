"""Development C43 checks for a coherent partial handoff, never chapter acceptance."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
from playwright.sync_api import sync_playwright
import re,json,hashlib
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'chapters/ch43.html';s=p.read_text(encoding='utf-8-sig')
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.links=[]
 def handle_starttag(self,tag,attrs):
  attrs=dict(attrs)
  if 'id' in attrs:self.ids.append(attrs['id'])
  for key in ['href','src']:
   if key in attrs:self.links.append(attrs[key])
a=Parser();a.feed(s);assert len(a.ids)==len(set(a.ids))
assert s.count(r'\(')==s.count(r'\)') and s.count(r'\[')==s.count(r'\]')
clean=re.sub(r'<script\b[^>]*>.*?</script>','',s,flags=re.S)
segments=re.findall(r'\\\((.*?)\\\)|\\\[(.*?)\\\]',clean,re.S)
for inline,display in segments:
 t=inline or display;assert t.count('{')==t.count('}') and '<' not in t and '>' not in t
nums=list(map(int,re.findall(r'\\tag\{43\.(\d+)\}',s)));assert nums==list(range(1,44))
for link in a.links:
 u=urlsplit(link)
 if u.scheme or u.netloc:continue
 dest=(p.parent/unquote(u.path)).resolve() if u.path else p
 assert dest.exists(),link
 if u.fragment and dest.suffix=='.html':
  q=Parser();q.feed(dest.read_text(encoding='utf-8-sig'));assert unquote(u.fragment) in q.ids,link
report={'partial_draft_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'not_acceptance':True,'status':'Unfinished sections 1–25; no final source/figure/solution/print review','equations':43,'math_segments':len(segments),'links':len(a.links),'viewports':[]}
with sync_playwright() as playwright:
 b=playwright.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
 page=b.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(p.as_uri());page.evaluate('()=>MathJax.startup.promise.then(()=>undefined)')
 for width in [1440,390]:
  page.set_viewport_size({'width':width,'height':1000})
  result=page.evaluate('''()=>({width:innerWidth,math:document.querySelectorAll('mjx-container').length,mathErrors:document.querySelectorAll('mjx-merror').length,overflow:document.documentElement.scrollWidth>innerWidth+1})''')
  assert result['math']==len(segments) and not result['mathErrors'] and not result['overflow']
  report['viewports'].append(result)
  page.locator('#spectral-spin-statistics').scroll_into_view_if_needed();page.screenshot(path=str(ROOT/f'research/ch43-development-theorem-{width}.png'))
 assert not errors;report['page_errors']=errors;b.close()
(ROOT/'research/ch43-development-checks.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
