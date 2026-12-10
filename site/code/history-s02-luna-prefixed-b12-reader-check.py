from pathlib import Path
import hashlib, json
import fitz
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

book=Path(__file__).resolve().parents[1]
targets=[book/'bridges/b12.html',book/'bridges/b12-forest-proof.html']
out={'documents':[]}
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
    for target in targets:
        raw=target.read_bytes(); soup=BeautifulSoup(raw,'html.parser')
        ids=[x['id'] for x in soup.select('[id]')]; known=set(ids)
        broken=[]
        for node in soup.select('[href],[src]'):
            link=node.get('href',node.get('src',''))
            if link.startswith(('http:','https:','mailto:')): continue
            path,_,anchor=link.partition('#'); dest=(target.parent/path).resolve() if path else target
            if not dest.exists() or (anchor and dest.suffix=='.html' and not BeautifulSoup(dest.read_bytes(),'html.parser').find(id=anchor)):
                broken.append(link)
        doc={'path':str(target),'sha256':hashlib.sha256(raw).hexdigest(),'duplicate_ids':len(ids)-len(known),'broken':broken,'viewports':[]}
        page=browser.new_page(viewport={'width':1440,'height':1000})
        errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(target.as_uri(),wait_until='load')
        page.evaluate('() => MathJax.startup.promise')
        for width in (1440,390):
            page.set_viewport_size({'width':width,'height':1000})
            page.wait_for_timeout(100)
            info=page.evaluate('''() => ({width:innerWidth,documentWidth:document.documentElement.scrollWidth,bodyWidth:document.body.scrollWidth,math:document.querySelectorAll('mjx-container').length,errors:[...document.querySelectorAll('mjx-merror,[data-mjx-error],mjx-container [fill=red]')].map(e=>e.textContent),title:document.title})''')
            doc['viewports'].append(info)
            suffix='main' if target.name=='b12.html' else 'proof'
            page.screenshot(path=str(book/f'research/history-s02-luna-prefixed-b12-{suffix}-{width}.png'),full_page=True)
        pdf=book/'research'/f'history-s02-luna-prefixed-b12-{target.stem}-print.pdf'
        page.pdf(path=str(pdf),format='A4')
        doc['pageErrors']=errors
        page.close()
        d=fitz.open(pdf); bounds=[]; per=[]
        for p in d:
            words=p.get_text('words'); per.append(len(words))
            for x0,y0,x1,y1,*_ in words: bounds.append((x0,y0,p.rect.width-x1,p.rect.height-y1))
        doc['print']={'pages':len(d),'minWordMarginsPt':[round(min(v[i] for v in bounds),2) for i in range(4)],'wordsByPage':per}
        contact=fitz.open();
        for p in d:
            pix=p.get_pixmap(matrix=fitz.Matrix(.22,.22),alpha=False)
            q=contact.new_page(width=pix.width,height=pix.height); q.insert_image(q.rect,stream=pix.tobytes('png'))
        # one contact sheet from all page thumbnails
        thumbs=[]
        for p in d:
            thumbs.append(p.get_pixmap(matrix=fitz.Matrix(.32,.32),alpha=False))
        cols=6; cellw=max(x.width for x in thumbs)+18; cellh=max(x.height for x in thumbs)+28; rows=(len(thumbs)+cols-1)//cols
        sheet=fitz.open(); sh=sheet.new_page(width=cols*cellw,height=rows*cellh)
        for i,pix in enumerate(thumbs):
            x=(i%cols)*cellw+9; y=(i//cols)*cellh+20
            sh.insert_image(fitz.Rect(x,y,x+pix.width,y+pix.height),stream=pix.tobytes('png'))
            sh.insert_text((x,y-5),str(i+1),fontsize=8)
        sheet.save(book/'research'/f'history-s02-luna-prefixed-b12-{target.stem}-contact.pdf')
        out['documents'].append(doc)
    out['browser']=browser.version;browser.close()
(book/'research/history-s02-luna-prefixed-b12-reader.json').write_text(json.dumps(out,indent=2),encoding='utf8')
print(json.dumps(out,indent=2))
