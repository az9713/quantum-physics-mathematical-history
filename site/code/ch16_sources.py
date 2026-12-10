from pathlib import Path
import urllib.request, fitz, hashlib,json
root=Path('book/research/ch16-sources')
urls={'born1926a':'https://www.fisicafundamental.net/relicario/doc/Born-1926.pdf','born1926b':'https://kirkmcd.princeton.edu/examples/QM/born_zp_38_803_26.pdf','born1954':'https://www.nobelprize.org/uploads/2018/06/born-lecture.pdf'}
r=[]
for name,url in urls.items():
 try:
  data=urllib.request.urlopen(url,timeout=45).read(); p=root/(name+'.pdf');p.write_bytes(data)
  d=fitz.open(p); (root/(name+'.txt')).write_text('\n'.join(f'\n--- PDF PAGE {i+1} ---\n'+page.get_text() for i,page in enumerate(d)),encoding='utf-8')
  r.append({'id':name,'url':url,'pages':len(d),'sha256':hashlib.sha256(data).hexdigest()})
 except Exception as e:r.append({'id':name,'error':str(e)})
(root/'manifest.json').write_text(json.dumps(r,indent=2),encoding='utf-8');print(json.dumps(r,indent=2))
