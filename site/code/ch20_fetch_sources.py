import requests,fitz,json,hashlib,pathlib
base=pathlib.Path('book')
sources={
'dirac1928a':'https://strangepaths.com/wp-content/uploads/2008/01/dirac1928a.pdf',
'dirac1928b':'https://www.astro.puc.cl/~rparra/tools/PAPERS/dirac_1928_II.pdf',
'dirac1930':'https://www.uni-muenster.de/Physik.TP/archive/fileadmin/lehre/vorlesungen/friedrich/QT1213/Dirac-1930.pdf',
'dirac1931':'https://wucj.lab.westlake.edu.cn/teach/CNYang/Lec7_dirac1931.pdf',
'klein1926':'https://edition-open-sources.org/media/sources/10/10/sources10chap8.pdf',
'oppenheimer1930':'https://authors.library.caltech.edu/records/x2723-ks397/files/OPPpr30a.pdf'}
records=[]
for name,url in sources.items():
 try:
  r=requests.get(url,timeout=45);r.raise_for_status(); d=fitz.open(stream=r.content,filetype='pdf'); path=base/'sources'/'primary'/('ch20_'+name+'.pdf');path.write_bytes(r.content)
  text='\n'.join('[PDF PAGE '+str(i+1)+']\n'+p.get_text() for i,p in enumerate(d));(base/'research'/('ch20-'+name+'.txt')).write_text(text,encoding='utf8')
  for i in range(len(d)):
   d[i].get_pixmap(matrix=fitz.Matrix(1.15,1.15)).save(base/'research'/('ch20-'+name+'-p'+str(i+1)+'.png'))
  records.append(dict(id=name,url=url,path=str(path),pages=len(d),sha256=hashlib.sha256(r.content).hexdigest(),status='downloaded; page inspection separate'))
 except Exception as e:records.append(dict(id=name,url=url,error=str(e)))
(base/'research'/'ch20-source-masters.json').write_text(json.dumps(records,indent=2),encoding='utf8');print(json.dumps(records,indent=2))
