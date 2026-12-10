"""Source retrieval log. Never substitutes metadata/translation for originals."""
from pathlib import Path
import hashlib
import json
import urllib.request
import fitz

root = Path(__file__).resolve().parents[1]
dest = root / 'research/ch16-sources'
attempts = [
    ('born1926b-original', 'https://kirkmcd.princeton.edu/examples/QM/born_zp_38_803_26.pdf'),
    ('born1926b-springer', 'https://link.springer.com/content/pdf/10.1007/BF01397184.pdf'),
    ('born1954-lecture', 'https://www.nobelprize.org/uploads/2018/06/born-lecture.pdf'),
    ('born-bibliography', 'https://netlib.org/bibnet/authors/b/born-max.bib'),
    ('born-gdz-mets', 'https://gdz.sub.uni-goettingen.de/mets/PPN252457811_1926.xml'),
    ('born-life', 'https://www.deutsche-biographie.de/dbo016338.html'),
]
results = []
for name, url in attempts:
    item = {'id': name, 'url': url}
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=25) as response:
            data = response.read()
            item.update(final_url=response.url, type=response.headers.get('Content-Type'))
        ext = '.pdf' if data.startswith(b'%PDF') else ('.bib' if name.endswith('bibliography') else '.xml' if name.endswith('mets') else '.html')
        path = dest / (name + ext)
        path.write_bytes(data)
        item.update(path=str(path.relative_to(root)), bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        if ext == '.pdf':
            doc = fitz.open(path)
            item['pages'] = len(doc)
            (dest / (name + '.txt')).write_text('\n'.join(p.get_text() for p in doc), encoding='utf-8')
            for i in range(min(len(doc), 2)):
                doc[i].get_pixmap(matrix=fitz.Matrix(1.4, 1.4)).save(root / 'research' / f'ch16-{name}-p{i+1}.png')
    except Exception as exc:
        item['error'] = str(exc)
    results.append(item)
    print(json.dumps(item))
(root / 'research/ch16-fetch-results.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
