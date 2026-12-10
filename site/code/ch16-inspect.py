"""Inspect source masters and local prerequisite anchors, without changing them."""
from pathlib import Path
import hashlib
import json
import re
import fitz

base = Path(__file__).resolve().parents[1]
for num in (5, 13, 14):
    text = (base / 'chapters' / f'ch{num:02d}.html').read_text('utf-8')
    print(f'C{num:02d} anchors', re.findall(r'id="([^"]+)"', text))
for name, pages in [('born1926a', [0, 2, 3, 4]),
                    ('born1926b-delphenich-translation', [0, 12, 18, 23, 24]),
                    ('lippmann1950', [0, 4, 5, 6])]:
    source = base / 'research/ch16-sources' / f'{name}.pdf'
    doc = fitz.open(source)
    print(name, len(doc), hashlib.sha256(source.read_bytes()).hexdigest())
    for index in pages:
        doc[index].get_pixmap(matrix=fitz.Matrix(1.35, 1.35)).save(
            base / 'research' / f'ch16-{name}-p{index + 1}.png')
print('Source render complete; images still require actual visual inspection.')
