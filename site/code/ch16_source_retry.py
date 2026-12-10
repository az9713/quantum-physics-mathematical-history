from pathlib import Path
import urllib.request,fitz
root=Path('book/research/ch16-sources')
urls={'born1926b':'http://kirkmcd.princeton.edu/examples/QM/born_zp_38_803_26.pdf','born1954':'https://www.fisicafundamental.net/relicario/doc/Born-Nobel.pdf','lippmann1950':'https://www.fisicafundamental.net/relicario/doc/Lippmann-Schwinger.pdf'}
for n,u in urls.items():
 try:
  r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'});data=urllib.request.urlopen(r,timeout=25).read(); p=root/(n+'.pdf');p.write_bytes(data);d=fitz.open(p);(root/(n+'.txt')).write_text('\n'.join(f'\n--- PDF PAGE {i+1} ---\n'+x.get_text() for i,x in enumerate(d)),encoding='utf8');print(n,len(d))
 except Exception as e:print(n,str(e))
