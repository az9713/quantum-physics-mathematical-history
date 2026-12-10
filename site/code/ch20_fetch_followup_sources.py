import requests,fitz,pathlib,json,hashlib,concurrent.futures
B=pathlib.Path('book')
items=[('dirac1931-original','https://kirkmcd.princeton.edu/examples/QED/dirac_prsla_133_60_31.pdf'),('foldy1950','https://kirkmcd.princeton.edu/examples/QED/foldy_pr_78_29_50.pdf')]
def get(z):
 name,url=z
 try:
  r=requests.get(url,timeout=30);r.raise_for_status();d=fitz.open(stream=r.content,filetype='pdf');p=B/'sources'/'primary'/f'ch20_{name}.pdf';p.write_bytes(r.content)
  (B/'research'/f'ch20-{name}.txt').write_text('\n'.join(p.get_text() for p in d),encoding='utf8')
  for i in range(min(3,len(d))):d[i].get_pixmap(matrix=fitz.Matrix(1.2,1.2)).save(B/'research'/f'ch20-{name}-p{i+1}.png')
  return dict(id=name,url=url,pages=len(d),sha256=hashlib.sha256(r.content).hexdigest())
 except Exception as e:return dict(id=name,url=url,error=str(e))
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as e:out=list(e.map(get,items))
(B/'research'/'ch20-followup-sources.json').write_text(json.dumps(out,indent=2),encoding='utf8'); print(out)
