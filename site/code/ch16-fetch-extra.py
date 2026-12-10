"""Fetch the original March 1927 issue identified by a library catalogue."""
from pathlib import Path
import urllib.request
import hashlib
import json
import fitz

root = Path(__file__).resolve().parents[1]
url = 'https://dlibra.bibliotekaelblaska.pl/Content/61401/PDF/10.pdf'
path = root / 'research/ch16-sources/born1927-statistik-issue.pdf'
data = urllib.request.urlopen(url, timeout=30).read()
path.write_bytes(data)
doc = fitz.open(path)
items = []
for i, page in enumerate(doc):
    text = page.get_text()
    if 'Quantenmechanik und Statistik' in text or i in range(15, 20):
        out = root / 'research' / f'ch16-statistik-issue-p{i+1}.png'
        page.get_pixmap(matrix=fitz.Matrix(1.5, 1.5)).save(out)
        items.append({'index': i, 'image': str(out.relative_to(root))})
(root / 'research/ch16-statistik-source.json').write_text(json.dumps(
    {'url': url, 'path': str(path.relative_to(root)), 'sha256': hashlib.sha256(data).hexdigest(),
     'pages': len(doc), 'rendered': items}, indent=2), encoding='utf-8')
(root / 'research/ch16-sources/born1927-statistik-issue.txt').write_text(
    '\n'.join(f'---PDF page {i+1}---\n'+p.get_text() for i, p in enumerate(doc)), encoding='utf-8')
print(json.dumps({'pages': len(doc), 'rendered': items}))
