from pathlib import Path
import hashlib, json
import fitz
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

book = Path(__file__).resolve().parents[1]
targets = [book/'bridges/b12.html', book/'bridges/b12-forest-proof.html']
out = {'documents': []}
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe', headless=True)
    for target in targets:
        raw = target.read_bytes()
        soup = BeautifulSoup(raw, 'html.parser')
        ids = [x['id'] for x in soup.select('[id]')]
        broken = []
        for node in soup.select('[href],[src]'):
            link = node.get('href', node.get('src', ''))
            if link.startswith(('http:', 'https:', 'mailto:')): continue
            path, _, anchor = link.partition('#')
            dest = (target.parent/path).resolve() if path else target
            if not dest.exists() or (anchor and dest.suffix=='.html' and not BeautifulSoup(dest.read_bytes(), 'html.parser').find(id=anchor)):
                broken.append(link)
        result = {'path': str(target), 'sha256': hashlib.sha256(raw).hexdigest(), 'duplicate_ids':len(ids)-len(set(ids)), 'broken': broken, 'viewports': []}
        page = browser.new_page(viewport={'width':1440,'height':1000})
        errors=[]
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto(target.as_uri(), wait_until='load')
        page.evaluate('() => MathJax.startup.promise')
        for width in [1440,390]:
            page.set_viewport_size({'width':width,'height':1000})
            result['viewports'].append(page.evaluate('''() => ({width:innerWidth,documentWidth:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,mathErrors:[...document.querySelectorAll('mjx-merror,[data-mjx-error],mjx-container [fill=red]')].map(x=>x.textContent)})'''))
            page.screenshot(path=str(book/f'research/{target.stem}-{width}-proof-check.png'))
            if target.stem == 'b12-forest-proof':
                for section in ['proof-16','proof-28']:
                    page.locator('#'+section).scroll_into_view_if_needed()
                    page.screenshot(path=str(book/f'research/b12-{section}-{width}-proof-check.png'))
        pdf = book/f'research/{target.stem}-forest-check.pdf'
        page.pdf(path=str(pdf), format='A4')
        result['pageErrors']=errors
        page.close()
        doc=fitz.open(pdf)
        bounds=[]
        for p in doc:
            for x0,y0,x1,y1,*_ in p.get_text('words'):
                bounds.append((x0,y0,p.rect.width-x1,p.rect.height-y1))
        result['print']={'pages':len(doc),'minWordMarginsPt':[round(min(v[i] for v in bounds),2) for i in range(4)]}
        out['documents'].append(result)
    out['browser']=browser.version
    browser.close()
(book/'research/b12-forest-proof-validation.json').write_text(json.dumps(out,indent=2),encoding='utf8')
print(json.dumps(out,indent=2))
