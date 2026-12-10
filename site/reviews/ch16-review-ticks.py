import xml.etree.ElementTree as E
ns={'s':'http://www.w3.org/2000/svg'}
for f in ['low-energy','hydrogen']:
 r=E.parse('book/figures/ch16-'+f+'.svg').getroot();print(f)
 for g in r.findall('.//s:g',ns):
  if g.get('id','').startswith('xtick_'):
   texts=g.findall('.//s:text',ns)
   if texts:
    print(''.join(texts[0].itertext()).strip().replace('\n',' '),[(h.get('transform'),h.get('x')) for h in g.findall('.//s:g',ns) if h.get('transform')],[(u.get('x'),u.get('y')) for u in g.findall('.//s:use',ns)])
