import urllib.request,pathlib,fitz
r=pathlib.Path('book/research')
for key,url in {
'lande1921-I':'https://kirkmcd.princeton.edu/examples/QM/lande_zp_5_231_21.pdf',
'lande1921-II':'https://kirkmcd.princeton.edu/examples/QM/lande_zp_7_398_21.pdf',
'pauli1925-zeeman-princeton':'https://kirkmcd.princeton.edu/examples/QM/pauli_zp_31_373_25.pdf',
'pauli1927-princeton':'https://kirkmcd.princeton.edu/examples/QM/pauli_zp_43_601_27.pdf',
'ug1926-princeton':'https://kirkmcd.princeton.edu/examples/QM/uhlenbeck_nature_117_264_26.pdf',
 'thomas1927':'https://kirkmcd.princeton.edu/examples/QED/thomas_pm_3_1_27.pdf'
}.items():
 try:
  b=urllib.request.urlopen(url,timeout=15).read()
  if not b.startswith(b'%PDF'): raise ValueError('not PDF')
  p=r/('ch19-'+key+'.pdf');p.write_bytes(b);d=fitz.open(p)
  (r/('ch19-'+key+'.txt')).write_text('\n'.join(x.get_text() for x in d),encoding='utf-8')
  print(key,len(b),len(d))
  for i in range(len(d)):
   d[i].get_pixmap(matrix=fitz.Matrix(1.2,1.2)).save(str(r/('ch19-'+key+'-p'+str(i+1)+'.png')))
 except Exception as e: print(key,'FAILED',str(e))
