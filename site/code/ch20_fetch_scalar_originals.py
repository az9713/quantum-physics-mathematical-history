import requests,pathlib,fitz,json,concurrent.futures
B=pathlib.Path('book'); records=[]
def one(y,v,lo,hi,name):
 item=f'zeitschrift-fuer-physik-a-atoms-and-nuclei_{y}_{v}'
 meta=requests.get(f'https://archive.org/metadata/{item}',timeout=30).json()
 fn=f'{item}.pdf'; url=f'https://archive.org/download/{item}/{fn}'
 r=requests.get(url,timeout=180);r.raise_for_status();d=fitz.open(stream=r.content,filetype='pdf')
 matches=[]
 for i,p in enumerate(d):
  t=p.get_text()
  if name.lower() in t.lower() and any(str(x) in t[:90] for x in range(lo,hi+1)): matches.append((i,t[:120]))
 # use original page-number map rather than assumed scan offset
 nums=requests.get(f'https://archive.org/download/{item}/{item}_page_numbers.json',timeout=30).json()
 pg=[]
 for x in nums.get('pages',[]):
  if str(x.get('pageNumber','')).isdigit() and lo<=int(x['pageNumber'])<=hi:pg.append(int(x['leafNum']) - 1)
 if len(pg)!=hi-lo+1:
  print(name,'page map unavailable',len(pg),matches[:3]);return
 out=fitz.open()
 for i in pg:out.insert_pdf(d,from_page=i,to_page=i)
 out.save(B/'sources'/'primary'/f'ch20_{name}-original.pdf')
 (B/'research'/f'ch20-{name}-original.txt').write_text('\n'.join(p.get_text() for p in out),encoding='utf8')
 for i,p in enumerate(out):p.get_pixmap(matrix=fitz.Matrix(1.1,1.1)).save(B/'research'/f'ch20-{name}-original-p{lo+i}.png')
 return dict(name=name,item=item,url=url,pages=pg,metadata=meta.get('metadata'),matches=matches)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
 for result in ex.map(lambda z:one(*z),[(1927,40,117,133,'gordon1926'),(1926,37,895,906,'klein1926')]):
  records.append(result)
(B/'research'/'ch20-scalar-originals.json').write_text(json.dumps(records,indent=2),encoding='utf8');print([(x or {}).get('name') for x in records])


