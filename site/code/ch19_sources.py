import urllib.request, pathlib, json
root=pathlib.Path('book/research')
sources={
'pauli1925-exclusion':'https://galileo-unbound.blog/wp-content/uploads/2024/12/bf02980631-1.pdf',
'ug1925':'https://ncatlab.org/nlab/files/GoudsmitUhlenbeck-ElektronSpin.pdf',
'pauli1927-en':'https://www.neo-classical-physics.info/uploads/3/0/6/5/3065888/pauli_-_the_magnetic_electron.pdf',
'pauli1927-de':'https://link.springer.com/content/pdf/10.1007/BF01397326.pdf',
'pauli1925-zeeman-de':'https://link.springer.com/content/pdf/10.1007/BF02980592.pdf',
'ug1926':'https://www.nature.com/articles/117264a0.pdf',
'ug1926-cern':'https://indico.cern.ch/event/632562/contributions/3117959/attachments/1730432/2796485/4_BLRoberts-Tau2018-historical-g-2-final.pdf',
' thomas1926':'https://perso.ens-lyon.fr/tommaso.roscilde/AML-L3/Thomas-precession.pdf',
}
out=[]
for key,url in sources.items():
 key=key.strip(); p=root/('ch19-'+key+'.pdf')
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
  with urllib.request.urlopen(req,timeout=25) as r: data=r.read(); final=r.url
  if not data.startswith(b'%PDF'): raise ValueError('not PDF '+data[:60].decode(errors='replace'))
  p.write_bytes(data); out.append({'id':key,'url':url,'final':final,'bytes':len(data),'status':'downloaded'})
 except Exception as e:out.append({'id':key,'url':url,'status':'failed','error':str(e)})
(root/'ch19-downloads.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
