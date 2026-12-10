"""Static audit of reader artifacts; never opens or renders restricted resources."""
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
from urllib.parse import urlsplit, unquote
import hashlib
import json
import re

from bs4 import BeautifulSoup

B = Path(__file__).resolve().parents[1]
plan = json.loads((B / 'plan/chapters.json').read_text(encoding='utf-8'))
documents = [B / name for name in ['index.html', 'plan.html', 'bibliography.html',
                                 'prologue.html', 'scientist-relationships.html']]
documents += sorted(p for p in (B / 'chapters').glob('ch*.html')
                    if re.fullmatch(r'ch\d{2}(?:-s\d{2})?\.html', p.name))
documents += sorted((B / 'lives').glob('*.html'))
documents += sorted((B / 'bridges').glob('*.html'))
cache = {}

def parsed(path):
    path = path.resolve()
    if path not in cache:
        cache[path] = BeautifulSoup(path.read_text(encoding='utf-8'), 'html.parser')
    return cache[path]

rows = []
for path in documents:
    doc = parsed(path)
    ids = Counter(x['id'] for x in doc.select('[id]'))
    broken = []
    for tag in doc.select('a[href],link[href],script[src],img[src],source[srcset]'):
        raw = tag.get('href') or tag.get('src') or tag.get('srcset')
        if tag.name == 'source':
            continue  # srcset requires parsing multiple URL/density pairs.
        url = urlsplit(raw)
        if url.scheme or url.netloc:
            continue
        dest = (path.parent / unquote(url.path)).resolve() if url.path else path.resolve()
        reason = None
        if not dest.exists():
            reason = 'missing file'
        elif url.fragment and dest.suffix.lower() == '.html':
            if not parsed(dest).find(id=unquote(url.fragment)):
                reason = 'missing fragment'
        if reason:
            broken.append({'reference': raw, 'reason': reason})
    copy = BeautifulSoup(str(doc), 'html.parser')
    for node in copy(['script', 'style']):
        node.decompose()
    plain = copy.get_text(' ', strip=True)
    controls = sorted({ord(c) for c in plain if ord(c) < 32 and c not in '\t\r\n'})
    rows.append({
        'path': path.relative_to(B).as_posix(),
        'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
        'h1': [h.get_text(' ', strip=True) for h in doc.find_all('h1')],
        'approximate_whitespace_tokens_including_math': len(plain.split()),
        'sections_h2': len(doc.find_all('h2')),
        'figures': len(doc.find_all('figure')),
        'disclosures': len(doc.find_all('details')),
        'duplicate_ids': [k for k, v in ids.items() if v > 1],
        'broken_local_references': broken,
        'control_characters': controls,
        'explicit_placeholder_markers': re.findall(r'\[(?:PROOF NEEDED|CITATION NEEDED|NUMBER NOT YET COMPUTED|AUTHOR DECISION NEEDED)[^\]]*\]', plain),
    })

bridges = []
for item in plan['bridges']:
    p = B / 'bridges' / (item['id'].lower()+'.html')
    bridges.append({
        'id': item['id'], 'title': item['title'],
        'standalone_manuscript_exists': p.exists(),
        'planned_status': item['status'],
        'used_by': item['used_by'],
        'note': 'File presence is not proof coverage. Inline chapter proofs may cover a dependency; exact result-to-proof mapping remains required.'
    })
report = {
    'updated_utc': datetime.now(timezone.utc).isoformat(),
    'scope': 'Static reader documents, local links, IDs, controls, explicit placeholders and planned bridge file presence. No scientific verification or browser access is implied.',
    'main_chapter_manuscripts': sum((B / 'chapters' / f'ch{i:02}.html').exists() for i in range(1, 73)),
    'documents': rows, 'planned_bridge_coverage': bridges,
    'reader_documents_with_local_reference_errors': [r['path'] for r in rows if r['broken_local_references']],
    'reader_documents_with_duplicate_ids': [r['path'] for r in rows if r['duplicate_ids']],
    'whole_book_complete': False,
}
(B / 'reviews/book-structure-current.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print(json.dumps({
    'main_chapter_manuscripts': report['main_chapter_manuscripts'],
    'reader_documents': len(rows),
    'local_reference_errors': sum(len(r['broken_local_references']) for r in rows),
    'duplicate_id_documents': report['reader_documents_with_duplicate_ids'],
    'standalone_bridges': sum(x['standalone_manuscript_exists'] for x in bridges),
    'planned_bridges': len(bridges),
    'controls': [r['path'] for r in rows if r['control_characters']],
    'placeholders': [r['path'] for r in rows if r['explicit_placeholder_markers']],
}, ensure_ascii=False, indent=2))
