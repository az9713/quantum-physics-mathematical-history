from pathlib import Path
from urllib.request import Request,urlopen
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor
import json,re
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[1];C=R/'publication-local/historical-image-research'
UA='QuantumHistoryBook/1.0 (https://github.com/az9713/quantum-physics-mathematical-history)'
def api(p):
 with urlopen(Request('https://commons.wikimedia.org/w/api.php?'+urlencode({'format':'json',**p}),headers={'User-Agent':UA}),timeout=45) as r:return json.load(r)
queries=[
 'intitle:Einstein intitle:sons','intitle:Einstein intitle:family','intitle:Fermi intitle:Laura',
 'intitle:Bohr intitle:family','intitle:Dirac intitle:Margit','intitle:Dirac intitle:1933',
 'intitle:Born intitle:Hedi','intitle:Heisenberg intitle:Elisabeth','intitle:Planck intitle:family',
 'intitle:Nobel intitle:1933','intitle:Nobel intitle:2004','intitle:Nobel intitle:1979',
 'intitle:Nobel intitle:ceremony intitle:2013','intitle:Nobel intitle:ceremony intitle:2008',
 'intitle:Goldstone Jeffrey','intitle:Gross David','intitle:Politzer',
 'intitle:Anderson Philip','intitle:Kepler intitle:Heyden','intitle:Hooke microscope',
 'intitle:Einstein intitle:Bohr','intitle:Göttingen intitle:1922','intitle:Solvay intitle:1911',
 'intitle:Schrodinger intitle:Annemarie','intitle:Yang intitle:Tu','intitle:Wu intitle:Luke']
def search(q):
 d=api({'action':'query','list':'search','srsearch':q+' filetype:bitmap','srnamespace':6,'srlimit':7})
 return q,[x['title'] for x in d.get('query',{}).get('search',[])]
with ThreadPoolExecutor(max_workers=3) as pool:new=dict(pool.map(search,queries))
searches=json.loads((C/'searches.json').read_text(encoding='utf-8'));searches.update(new)
(C/'searches.json').write_text(json.dumps(searches,ensure_ascii=False,indent=2),encoding='utf-8')
pages=json.loads((C/'commons-metadata.json').read_text(encoding='utf-8'))
titles=sorted({t for ts in new.values() for t in ts}-set(pages))
for start in range(0,len(titles),12):
 data=api({'action':'query','prop':'imageinfo|categories|revisions','iiprop':'url|extmetadata|size',
  'iiurlwidth':1000,'cllimit':'max','rvprop':'content','rvslots':'main','titles':'|'.join(titles[start:start+12])})
 for p in data.get('query',{}).get('pages',{}).values():pages[p['title']]=p
(C/'commons-metadata.json').write_text(json.dumps(pages,ensure_ascii=False,indent=2),encoding='utf-8')
old={x['title']:x for x in json.loads((C/'candidates.json').read_text(encoding='utf-8'))}
summary=[]
for title,p in pages.items():
 i=(p.get('imageinfo') or [{}])[0];m=i.get('extmetadata',{})
 get=lambda k:BeautifulSoup(m.get(k,{}).get('value',''),'html.parser').get_text(' ',strip=True)
 wiki=(p.get('revisions') or [{}])[0].get('slots',{}).get('main',{}).get('*','')
 issues=[]
 for label,pat in [('deletion nomination',r'\{\{\s*(?:delete|copyvio)\b'),('copyright uncertainty',r'\{\{\s*(?:no permission|no license|disputed|copyright violation|npd|nld|fop)\b')]:
  if re.search(pat,wiki,re.I):issues.append(label)
 summary.append({'title':title,'people':old.get(title,{}).get('people',[]),
  'queries':[q for q,ts in searches.items() if title in ts],'description':get('ImageDescription')[:1600],
  'creator':get('Artist'),'date':get('DateTimeOriginal'),'credit':get('Credit')[:700],
  'license':get('LicenseShortName'),'license_url':get('LicenseUrl'),'restrictions':get('Restrictions'),
  'issues':issues,'image_url':i.get('thumburl'),'source_page':i.get('descriptionurl'),
  'width':i.get('thumbwidth'),'height':i.get('thumbheight')})
(C/'candidates.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
for x in summary:
 if any(q in new for q in x['queries']):
  print(x['title'],'|',x['date'],'|',x['license'],'|',','.join(x['issues']),'|',x['description'][:260])
