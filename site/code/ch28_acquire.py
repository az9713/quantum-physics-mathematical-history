import requests,concurrent.futures,pathlib,json
def get(v):
 name=f'zeitschrift-fuer-physik-a-atoms-and-nuclei_{1926 if v==39 else 1927 if v in (41,44) else 1928}_{v}'
 meta=requests.get('https://archive.org/metadata/'+name,timeout=70).json()
 f=next(x for x in meta['files'] if x['name']==name+'.pdf' and not x.get('private'))
 p=pathlib.Path(f'book/sources/primary/ch28_zphys{v}_volume.pdf')
 print(v,f,flush=True)
 if not p.exists():
  r=requests.get('https://archive.org/download/'+name+'/'+f['name'],timeout=160);r.raise_for_status();assert len(r.content)==int(f['size']);p.write_bytes(r.content)
 pathlib.Path(f'book/research/ch28-ia{v}.json').write_text(json.dumps({'source':name,'file':f}))
with concurrent.futures.ThreadPoolExecutor(3) as e:
 for t in [e.submit(get,v) for v in [41,39,49,44]]:
  try:t.result()
  except Exception as ex:print(str(ex))

