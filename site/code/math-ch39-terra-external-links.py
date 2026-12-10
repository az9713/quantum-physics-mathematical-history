from pathlib import Path
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request,urlopen
from urllib.error import HTTPError,URLError
import hashlib,json
chapters={}
for n in (39,40,45):
    f=Path(f'book/chapters/ch{n}.html'); data=f.read_bytes(); soup=BeautifulSoup(data,'html.parser')
    chapters[n]={'sha256':hashlib.sha256(data).hexdigest(),'urls':sorted({a['href'] for a in soup.select('a[href]') if a['href'].startswith(('https://','http://'))})}
urls=sorted({u for v in chapters.values() for u in v['urls']})
def check(u):
    try:
        with urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0'},method='HEAD'),timeout=15) as r: return {'url':u,'status':r.status,'final':r.geturl()}
    except HTTPError as e: return {'url':u,'status':e.code,'final':e.geturl()}
    except (URLError,TimeoutError,OSError) as e: return {'url':u,'error':str(e)}
with ThreadPoolExecutor(max_workers=10) as pool: results=list(pool.map(check,urls))
print(json.dumps({'chapters':chapters,'results':results},indent=2))
