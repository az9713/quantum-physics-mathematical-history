import urllib.request,json,pathlib,fitz
r=pathlib.Path('book/research')
for year,vol in [(1925,31),(1927,43),(1921,7)]:
 item=f'zeitschrift-fuer-physik-a-atoms-and-nuclei_{year}_{vol}'
 try:
  meta=json.load(urllib.request.urlopen('https://archive.org/metadata/'+item,timeout=20))
  files=[x for x in meta.get('files',[]) if x['name'].endswith('.pdf') and x.get('private')!='true']
  print(item,[(x['name'],x.get('size')) for x in files])
  if not files:continue
  f=files[0];u='https://archive.org/download/'+item+'/'+urllib.parse.quote(f['name'])
  b=urllib.request.urlopen(u,timeout=90).read();p=r/f'ch19-zphys{vol}-volume.pdf';p.write_bytes(b);d=fitz.open(p)
  (r/f'ch19-zphys{vol}-metadata.json').write_text(json.dumps({'item':item,'url':u,'selected':f,'metadata':meta.get('metadata')},indent=2))
  print('downloaded',vol,len(b),len(d))
  hits=[]
  for i,page in enumerate(d):
   t=page.get_text()
   if ('Geschwindigkeitsabh' in t or 'magnetischen Elektrons' in t or 'anomalen Zeemaneffekt' in t):hits.append((i,t[:400]))
  print('hits',hits)
 except Exception as e:print(item,'FAILED',str(e))
