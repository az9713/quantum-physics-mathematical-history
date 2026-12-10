import xml.etree.ElementTree as E
from pathlib import Path
ns={'s':'http://www.w3.org/2000/svg'}
for fn in ['ch16-ball.svg','ch16-low-energy.svg','ch16-hydrogen.svg']:
 root=E.parse(Path('book/figures')/fn).getroot();print(fn)
 for g in root.findall('.//s:g',ns):
  if g.get('id','').startswith('axes_'):
   print('AX',g.get('id'))
   for e in g.findall('.//s:text',ns):print('TXT',e.text,e.get('x'),e.get('y'))
   for h in g.findall('./s:g',ns):
    if h.get('id','').startswith('line2d_'):
     p=h.find('./s:path',ns)
     if p is not None and 'stroke-width: 1.5' in p.get('style',''):print('CURVE',h.get('id'),p.get('style'),p.get('d')[:90])
