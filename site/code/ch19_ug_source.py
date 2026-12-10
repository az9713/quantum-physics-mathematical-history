import urllib.request,json,pathlib,fitz
r=pathlib.Path('book/research')
for item in ['sim_nature-uk_1926-02-20_117_2938','Nature192602']:
 try:
  meta=json.load(urllib.request.urlopen('https://archive.org/metadata/'+item,timeout=20))
  files=[x for x in meta.get('files',[]) if x['name'].endswith('.pdf') and x.get('private')!='true']
  print(item,[(x['name'],x.get('private')) for x in meta.get('files',[]) if x['name'].endswith('.pdf')],flush=True)
  if not files:continue
  f=files[0];u='https://archive.org/download/'+item+'/'+urllib.parse.quote(f['name']);b=urllib.request.urlopen(u,timeout=60).read();p=r/'ch19-ug1926-original-volume.pdf';p.write_bytes(b);d=fitz.open(p)
  (r/'ch19-ug1926-original-metadata.json').write_text(json.dumps({'item':item,'url':u,'file':f},indent=2))
  hits=[i for i,p in enumerate(d) if 'Spinning Electrons' in p.get_text()]
  print('pages',len(d),'hits',hits,flush=True)
  for i in hits:
   out=fitz.open();out.insert_pdf(d,from_page=i,to_page=min(i+1,len(d)-1));out.save(r/'ch19-ug1926-original.pdf');(r/'ch19-ug1926-original.txt').write_text('\n'.join(x.get_text()for x in out),encoding='utf-8')
   for j,p in enumerate(out):p.get_pixmap(matrix=fitz.Matrix(1.6,1.6)).save(str(r/f'ch19-ug1926-original-p{264+j}.png'))
  if hits:break
 except Exception as e:print(item,str(e),flush=True)
