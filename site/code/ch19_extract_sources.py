import fitz,pathlib
r=pathlib.Path('book/research')
for vol,start,end,base,key in [(31,384,396,373,'pauli1925-zeeman-de'),(43,614,636,601,'pauli1927-de'),(7,401,408,398,'lande1921-II')]:
 d=fitz.open(r/f'ch19-zphys{vol}-volume.pdf');out=fitz.open();out.insert_pdf(d,from_page=start,to_page=end);out.save(r/f'ch19-{key}.pdf')
 (r/f'ch19-{key}.txt').write_text('\n'.join(p.get_text() for p in out),encoding='utf-8')
 for j,p in enumerate(out):p.get_pixmap(matrix=fitz.Matrix(1.3,1.3)).save(str(r/f'ch19-{key}-p{base+j}.png'))
 print(key,len(out))
