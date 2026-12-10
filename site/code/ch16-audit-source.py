"""Narrow bibliography/METS inspection; acquires the identified Born article."""
from pathlib import Path
import xml.etree.ElementTree as ET
import re
import json
import urllib.request
import hashlib

root = Path(__file__).resolve().parents[1]
source = root / 'research/ch16-sources'
bib = (source / 'born-bibliography.bib').read_text('utf-8')
for entry in re.split(r'(?=@[A-Z])', bib):
    if any(key in entry[:100] for key in ('Born:1926:QSG', 'Born:1926:WSG', 'Born:1927:QSG')):
        print(entry[:4500])
tree = ET.parse(source / 'born-gdz-mets.xml')
ns = {'m': 'http://www.loc.gov/METS/', 'mods': 'http://www.loc.gov/mods/v3',
      'x': 'http://www.w3.org/1999/xlink'}
node = next(d for d in tree.findall('.//m:div', ns) if 'Wellenmechanik der' in d.get('LABEL', ''))
print('Logical article', node.attrib)
phys = [s.get('{%s}to' % ns['x']) for s in tree.findall('.//m:smLink', ns)
        if s.get('{%s}from' % ns['x']) == node.get('ID')]
print('Physical pages', phys)
manifest = []
for pid in phys:
    page = tree.find(f'.//m:div[@ID="{pid}"]', ns)
    print('Page', page.attrib)
    fid = page.find('m:fptr', ns).get('FILEID')
    file = tree.find(f'.//m:file[@ID="{fid}"]/m:FLocat', ns)
    url = file.get('{%s}href' % ns['x']).replace('http:', 'https:')
    item = {'physical_id': pid, 'page': page.get('ORDERLABEL'), 'url': url}
    try:
        data = urllib.request.urlopen(url, timeout=20).read()
        path = source / f'born1926-gottingen-{page.get("ORDERLABEL")}.jpg'
        path.write_bytes(data)
        item.update(path=str(path.relative_to(root)), bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
    except Exception as error:
        item['error'] = str(error)
    manifest.append(item)
    print(json.dumps(item))
(root / 'research/ch16-gdz-manifest.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
