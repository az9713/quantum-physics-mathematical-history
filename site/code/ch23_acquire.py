"""Acquire specifically identified originals; retain response status and hashes."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib
import json
import requests
import fitz

ROOT = Path(__file__).resolve().parents[1]
URLS = {
    'epr1935': 'https://boulderschool.yale.edu/sites/default/files/files/Entanglement.pdf',
    'bohr1935': 'https://www.if.ufrj.br/~tclp/quantica/PhysRev.48.696.pdf',
    'schrodinger1935cambridge': 'https://www.informationphilosopher.com/solutions/scientists/schrodinger/Schrodinger-1935.pdf',
    'schrodinger1936cambridge': 'https://www.informationphilosopher.com/solutions/scientists/schrodinger/Schrodinger-1936.pdf',
    'schrodinger1935nat1': 'https://www.informationphilosopher.com/solutions/scientists/schrodinger/Die_Situation.pdf',
    'schrodinger1935nat2': 'https://www.informationphilosopher.com/solutions/scientists/schrodinger/Die_Situation-2.pdf',
    'schrodinger1935nat3': 'https://www.informationphilosopher.com/solutions/scientists/schrodinger/Die_Situation-3.pdf',
    'bell1964': 'https://csiflabs.cs.ucdavis.edu/~gusfield/Bell-paper.pdf',
    'chsh1969': 'https://journals.aps.org/prl/pdf/10.1103/PhysRevLett.23.880',
    'chsh1970erratum': 'https://journals.aps.org/prl/pdf/10.1103/PhysRevLett.24.549',
}


def acquire(item):
    key, url = item
    try:
        response = requests.get(url, timeout=50)
        rec = {'key': key, 'url': url, 'final_url': response.url,
               'status': response.status_code, 'bytes': len(response.content)}
        if response.ok and response.content.startswith(b'%PDF'):
            path = ROOT / f'research/ch23-source-{key}.pdf'
            path.write_bytes(response.content)
            doc = fitz.open(path)
            rec.update({'file': str(path.relative_to(ROOT)), 'pages': len(doc),
                        'sha256': hashlib.sha256(response.content).hexdigest()})
            (ROOT / f'research/ch23-source-{key}.txt').write_text(
                '\n'.join(p.get_text() for p in doc), encoding='utf-8')
            for i, page in enumerate(doc):
                page.get_pixmap(matrix=fitz.Matrix(1.3, 1.3)).save(
                    ROOT / f'research/ch23-source-{key}-pdf{i+1}.png')
        else:
            rec['access_failure'] = 'Response not an accessible PDF; no inspection claimed'
        return rec
    except Exception as exc:
        return {'key': key, 'url': url, 'access_failure': str(exc)}


if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=6) as pool:
        records = list(pool.map(acquire, URLS.items()))
    (ROOT / 'research/ch23-source-acquisition.json').write_text(
        json.dumps(records, indent=2), encoding='utf-8')
    print(json.dumps(records, indent=2))
