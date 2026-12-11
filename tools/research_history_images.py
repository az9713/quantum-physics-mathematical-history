"""Collect public catalogue metadata, without treating search hits as captions."""
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor
import json,re,time
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[1]
C=R/'publication-local/historical-image-research';C.mkdir(parents=True,exist_ok=True)
UA='QuantumHistoryBook/1.0 (https://github.com/az9713/quantum-physics-mathematical-history)'
def api(host,params):
 u='https://'+host+'/w/api.php?'+urlencode({'format':'json',**params})
 with urlopen(Request(u,headers={'User-Agent':UA}),timeout=45) as response:return json.load(response)
def plain(s):return BeautifulSoup(s or '','html.parser').get_text(' ',strip=True)
roster=json.loads((R/'book/research/life-stories.json').read_text(encoding='utf-8'))['people']
wiki_names={
 'galileo':'Galileo Galilei','kepler':'Johannes Kepler','huygens':'Christiaan Huygens',
 'hooke':'Robert Hooke','wren':'Christopher Wren','newton':'Isaac Newton','halley':'Edmond Halley',
 'planck':'Max Planck','einstein':'Albert Einstein','rutherford':'Ernest Rutherford',
 'bohr':'Niels Bohr','bose':'Satyendra Nath Bose','de_broglie':'Louis de Broglie',
 'born':'Max Born','jordan':'Pascual Jordan','heisenberg':'Werner Heisenberg',
 'schrodinger':'Erwin Schrödinger','pauli':'Wolfgang Pauli','dirac':'Paul Dirac',
 'fermi':'Enrico Fermi','carl_anderson':'Carl David Anderson','philip_anderson':'Philip W. Anderson',
 'yang':'Yang Chen-Ning','lee':'Tsung-Dao Lee','mills':'Robert Mills (physicist)',
 'wu':'Chien-Shiung Wu','nambu':'Yoichiro Nambu','goldstone':'Jeffrey Goldstone',
 'higgs':'Peter Higgs','brout':'Robert Brout','englert':'François Englert',
 'gell_mann':'Murray Gell-Mann','zweig':'George Zweig','weinberg':'Steven Weinberg',
 'salam':'Abdus Salam','gross':'David Gross','wilczek':'Frank Wilczek','politzer':'Hugh David Politzer',
 'minkowski':'Hermann Minkowski','grossmann':'Marcel Grossmann','schwarzschild':'Karl Schwarzschild'}
lead=api('en.wikipedia.org',{'action':'query','prop':'pageimages','piprop':'name','redirects':1,
 'titles':'|'.join(wiki_names.values())})
(C/'wikipedia-lead-images.json').write_text(json.dumps(lead,ensure_ascii=False,indent=2),encoding='utf-8')
leads={p['title']:p.get('pageimage') for p in lead['query']['pages'].values()}
queries=[
 'Einstein Elsa Bain','Einstein family','Planck family','Niels Bohr Margrethe',
 'Fermi Laura family','Dirac Margit','Max Born family','Heisenberg Elisabeth',
 'Solvay conference 1911','Solvay conference 1927','Göttingen 1922 physicists',
 'Einstein Bohr Ehrenfest','Einstein Ehrenfest Lorentz Leiden',
 'Nobel 1933 Dirac Heisenberg Schrodinger','Nobel 1979 Salam Weinberg',
 'Nobel 2004 ceremony physics','Nobel 2013 ceremony Higgs Englert',
 'Nobel 2013 Bengt Nyman','Nambu Nobel Chicago 2008','Bose Einstein meeting',
 'Jeffrey Goldstone','Robert Mills physicist','George Zweig']
def search(q):
 data=api('commons.wikimedia.org',{'action':'query','list':'search','srsearch':q,'srnamespace':6,'srlimit':5})
 return q,[x['title'] for x in data.get('query',{}).get('search',[])]
with ThreadPoolExecutor(max_workers=3) as pool:searches=dict(pool.map(search,queries))
(C/'searches.json').write_text(json.dumps(searches,ensure_ascii=False,indent=2),encoding='utf-8')
titles=set(t for ts in searches.values() for t in ts)
lead_mapping={}
for pid,name in wiki_names.items():
 image=leads.get(name)
 if not image:
  # Follow only explicit API redirects, rather than guessing a sitter.
  redirect=next((x['to'] for x in lead['query'].get('redirects',[]) if x['from']==name),None)
  image=leads.get(redirect)
 if image:titles.add('File:'+image.replace('_',' '));lead_mapping[pid]='File:'+image.replace('_',' ')
def info(batch):
 return api('commons.wikimedia.org',{'action':'query','prop':'imageinfo|categories|revisions',
  'iiprop':'url|extmetadata|size','iiurlwidth':1000,'cllimit':'max',
  'rvprop':'content','rvslots':'main','titles':'|'.join(batch)})
pages={}
titles=sorted(titles)
for start in range(0,len(titles),12):
 data=info(titles[start:start+12])
 for p in data.get('query',{}).get('pages',{}).values():pages[p['title']]=p
 print('Metadata',min(start+12,len(titles)),'of',len(titles),flush=True)
(C/'commons-metadata.json').write_text(json.dumps(pages,ensure_ascii=False,indent=2),encoding='utf-8')
summary=[]
for title,p in pages.items():
 i=(p.get('imageinfo') or [{}])[0];m=i.get('extmetadata',{})
 get=lambda k:plain(m.get(k,{}).get('value',''))
 wiki=(p.get('revisions') or [{}])[0].get('slots',{}).get('main',{}).get('*','')
 issues=[]
 for label,pattern in [('deletion nomination',r'\{\{\s*(?:delete|copyvio)\b'),
  ('copyright uncertainty',r'\{\{\s*(?:no permission|no license|disputed|copyright violation|npd|nld|fop)\b')]:
  if re.search(pattern,wiki,re.I):issues.append(label)
 summary.append({'title':title,'people':[pid for pid,t in lead_mapping.items() if t==title],
  'queries':[q for q,ts in searches.items() if title in ts],
  'description':get('ImageDescription')[:1200],'creator':get('Artist'),
  'date':get('DateTimeOriginal'),'credit':get('Credit')[:600],
  'license':get('LicenseShortName'),'license_url':get('LicenseUrl'),
  'restrictions':get('Restrictions'),'issues':issues,'image_url':i.get('thumburl'),
  'source_page':i.get('descriptionurl'),'width':i.get('thumbwidth'),'height':i.get('thumbheight')})
(C/'candidates.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'lead_images':len(lead_mapping),'candidate_records':len(summary),'cached_in':'publication-local/historical-image-research'},indent=2))
