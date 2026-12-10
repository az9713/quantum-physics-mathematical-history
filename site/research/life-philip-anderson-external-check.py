from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import concurrent.futures, requests
class P(HTMLParser):
 def __init__(self): super().__init__();self.u=[]
 def handle_starttag(self,t,a):
  if t=='a': self.u += [v for k,v in a if k=='href' and v.startswith('https://')]
p=P();p.feed(Path('book/lives/philip_anderson.html').read_text(encoding='utf-8'))
def check(u):
 try:
  r=requests.get(u,timeout=15,stream=True,headers={'User-Agent':'Mozilla/5.0'});return (r.status_code,u)
 except Exception as e:return (type(e).__name__,u)
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
 for x in pool.map(check,dict.fromkeys(p.u)): print(*x)
