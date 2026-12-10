from pathlib import Path
import hashlib, json
import fitz
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

book = Path(__file__).resolve().parents[1]
target = book / 'bridges' / 'b12-double-bubble.html'
raw = target.read_bytes()
soup = BeautifulSoup(raw, 'html.parser')
ids = [n['id'] for n in soup.select('[id]')]
broken, failed_images, missing_anchors = [], [], []
for node in soup.select('[href], [src]'):
    link = node.get('href', node.get('src', ''))
    if link.startswith(('http:', 'https:', 'mailto:')):
        continue
    path, _, anchor = link.partition('#')
    dest = (target.parent / path).resolve() if path else target
    if not dest.exists():
        broken.append(link)
    elif anchor and dest.suffix == '.html':
        dest_soup = BeautifulSoup(dest.read_bytes(), 'html.parser')
        if not dest_soup.find(id=anchor):
            missing_anchors.append(link)

manifest_path = book / 'figures' / 'b12-doublebubble-manifest.json'
manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
figure_hashes = {}
for name, expected in manifest['hashes'].items():
    actual = hashlib.sha256((book / 'figures' / name).read_bytes()).hexdigest()
    figure_hashes[name] = actual
    if actual != expected:
        failed_images.append(f'{name}: manifest mismatch')

result = {
    'html_sha256': hashlib.sha256(raw).hexdigest(),
    'duplicate_ids': len(ids) - len(set(ids)),
    'broken_links': broken,
    'missing_anchors': missing_anchors,
    'figure_hashes': figure_hashes,
    'viewports': [],
}
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe', headless=True)
    page = browser.new_page(viewport={'width': 1440, 'height': 1000})
    page_errors = []
    page.on('pageerror', lambda exc: page_errors.append(str(exc)))
    page.goto(target.as_uri(), wait_until='load')
    page.evaluate('() => MathJax.startup.promise')
    for width in (1440, 390):
        page.set_viewport_size({'width': width, 'height': 1000})
        page.wait_for_timeout(120)
        state = page.evaluate('''() => ({width: innerWidth, documentWidth: document.documentElement.scrollWidth,
          bodyWidth: document.body.scrollWidth, mathCount: document.querySelectorAll('mjx-container').length,
          mathErrors: [...document.querySelectorAll('mjx-merror,[data-mjx-error],mjx-container [fill=red]')].map(x=>x.textContent),
          failedImages: [...document.images].filter(x=>!x.complete || x.naturalWidth===0).map(x=>x.src),
          details: [...document.querySelectorAll('details')].map(x=>x.open)})''')
        result['viewports'].append(state)
        page.screenshot(path=str(book / 'research' / f'history-s02-luna-prefixed-b12-double-bubble-{width}.png'), full_page=True)
    pdf_path = book / 'research' / 'history-s02-luna-prefixed-b12-double-bubble-print.pdf'
    page.pdf(path=str(pdf_path), format='A4')
    result['page_errors'] = page_errors
    result['browser'] = browser.version
    browser.close()

pdf = fitz.open(pdf_path)
outside, word_bounds, pages = [], [], []
for index, p in enumerate(pdf, 1):
    words = p.get_text('words')
    pages.append({'page': index, 'text_blocks': len(p.get_text('blocks')), 'words': len(words)})
    for word in words:
        x0, y0, x1, y1 = word[:4]
        word_bounds.append((x0, y0, p.rect.width - x1, p.rect.height - y1))
        if x0 < 0 or y0 < 0 or x1 > p.rect.width or y1 > p.rect.height:
            outside.append({'page': index, 'word': word[4]})
result['print'] = {
    'pages': len(pdf),
    'pages_detail': pages,
    'outside_page_words': outside,
    'min_word_margins_pt': [round(min(bound[i] for bound in word_bounds), 2) for i in range(4)],
    'all_solutions_present': all(f'Problem {i}.' in ''.join(p.get_text() for p in pdf) for i in (1, 2)),
}
out_path = book / 'research' / 'history-s02-luna-prefixed-b12-double-bubble-reader.json'
out_path.write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps(result, indent=2))
