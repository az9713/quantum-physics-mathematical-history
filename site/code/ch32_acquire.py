"""Acquire original C32 research sources; record responses without claiming inspection."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import requests
import fitz

ROOT = Path(__file__).resolve().parents[1]
JOBS = {
    'anderson1961': 'https://electronicsandbooks.com/edt/manual/Magazine/P/Physical%20Review/Physical%20Review%201960-1962/root/data/PhysRev%201960-1962/pdf/PR/v124/i1/PR_v124_p41_1.pdf',
    'kondo1964': 'https://jmschwarztheorygroup.org/phy576/PHY576.KONDO.pdf',
    'schriefferwolff1966': 'https://electronicsandbooks.com/edt/manual/Magazine/P/Physical%20Review/Physical%20Review%201966/root/data/PhysRev%201966/pdf/PR/v149/i2/PR_v149_p491_1.pdf',
    'anderson1970': 'https://iopscience.iop.org/article/10.1088/0022-3719/3/12/008/pdf',
    'wilson1975': 'https://harvest.aps.org/v2/journals/articles/10.1103/RevModPhys.47.773/fulltext',
}


def acquire(job):
    name, url = job
    result = {'name': name, 'url': url, 'original_images_viewed': []}
    try:
        r = requests.get(url, timeout=40, headers={'User-Agent':'Mozilla/5.0', 'Accept':'application/pdf,*/*'})
        result.update(status=r.status_code, final_url=r.url, bytes=len(r.content))
        if r.ok and r.content.startswith(b'%PDF'):
            path = ROOT / f'research/ch32-source-{name}.pdf'
            if path.exists() and path.read_bytes() != r.content:
                raise ValueError('Existing source preserved: new bytes differ; inspect under a new provenance filename')
            path.write_bytes(r.content)
            result['sha256'] = hashlib.sha256(r.content).hexdigest()
            doc = fitz.open(path)
            result['pdf_pages'] = len(doc)
            (path.with_suffix('.txt')).write_text(''.join(p.get_text() for p in doc), encoding='utf-8')
            result['file'] = str(path.relative_to(ROOT))
        else:
            result['failure'] = 'No accessible original PDF response'
    except Exception as e:
        result['failure'] = str(e)
    return result


if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=5) as pool:
        results = list(pool.map(acquire, JOBS.items()))
    (ROOT / 'research/ch32-source-acquisition.json').write_text(
        json.dumps(results, indent=2), encoding='utf-8')
    print(json.dumps(results, indent=2))
