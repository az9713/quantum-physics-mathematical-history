import hashlib, json
from pathlib import Path

root = Path(__file__).resolve().parents[2]
ledger = root / 'book/research/ch46-source-ledger.json'
data = json.loads(ledger.read_text(encoding='utf-8'))
for source in data['sources']:
    if source['id'] == 'Ward1950':
        source['access'] = 'Complete one-page letter reproduced on slide 62, https://fcfm.unach.mx/images/PlaticasPDF/seminariodrcraig.pdf; image visually inspected. It presents a zero-photon-momentum vertex/self-energy relation and obtains Z1=Z2.'
        source['image_inspection'] = 'Slide reproduction inspected; not an independent APS issue scan. Local files ch46-ward-slide.pdf and ch46-ward-slide-page.png.'
    if source['id'] == 'GellMannLow1954':
        source['access'] = 'First-page header and opening abstract reproduced on slide 5, https://itp.uni-frankfurt.de/~kopietz/documents/talk_09_innsbruck.pdf; image visually inspected. Remainder of paper and detailed derivation not inspected.'
        source['image_inspection'] = 'Opening portion reproduced on slide; not the complete original page or an independent issue scan. Local files ch46-gellmannlow-slide.pdf and ch46-gellmannlow-slide-page.png.'
data['history_status'] = 'Partial. Pauli-Villars was read in publisher text only; Ward one-page reproduction and the Gell-Mann–Low first-page opening were visually inspected in slides. Other original-page and detailed technical audits remain open.'
ledger.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
for p in ['book/chapters/ch46.html','book/research/ch46-ward-slide.pdf','book/research/ch46-ward-slide-page.png','book/research/ch46-gellmannlow-slide.pdf','book/research/ch46-gellmannlow-slide-page.png']:
    print(hashlib.sha256((root/p).read_bytes()).hexdigest(),p)
