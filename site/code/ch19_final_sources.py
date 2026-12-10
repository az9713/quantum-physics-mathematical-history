import urllib.request,pathlib,fitz,json
root=pathlib.Path('book/research')
items={
'lande1921-I':'https://uni-tuebingen.de/fileadmin/Uni_Tuebingen/Fakultaeten/MathePhysik/Institute/IAP/Forschung/MOettel/Geburt_QM/lande_zphys_5_231_1921.pdf',
'thomas1927':'https://virgilio.mib.infn.it/~oleari/public/relativita/materiale_didattico/Thomas_precession.pdf'}
for k,u in items.items():
 try:
  b=urllib.request.urlopen(u,timeout=20).read();p=root/('ch19-'+k+'.pdf');p.write_bytes(b);d=fitz.open(p)
  (root/('ch19-'+k+'.txt')).write_text('\n'.join(p.get_text() for p in d),encoding='utf-8')
  print(k,len(d),len(b))
  for i in [0,1,len(d)-1]:d[i].get_pixmap(matrix=fitz.Matrix(1.3,1.3)).save(str(root/('ch19-'+k+'-p'+str(i+1)+'.png')))
 except Exception as e:print(k,str(e))
