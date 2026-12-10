from playwright.sync_api import sync_playwright
from pathlib import Path
import hashlib,json
root=Path('book').resolve(); pagefile=root/'chapters'/'ch47-s01.html'
record={'sha256':hashlib.sha256(pagefile.read_bytes()).hexdigest(),'views':{},'print':{}}
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
    for width in (1440,390):
        page=browser.new_page(viewport={'width':width,'height':900})
        errors=[]; page.on('pageerror',lambda err:errors.append(str(err)))
        page.goto(pagefile.as_uri(),wait_until='load')
        page.evaluate('MathJax.startup.promise')
        page.evaluate("Promise.all([...document.images].map(i=>{i.loading='eager';return i.decode().catch(()=>null)}))")
        info=page.evaluate('''()=>({viewport:innerWidth,docWidth:document.documentElement.scrollWidth,mathContainers:document.querySelectorAll('mjx-container').length,mathErrors:document.querySelectorAll('mjx-merror').length,brokenImages:[...document.images].filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.src),details:document.querySelectorAll('details').length})''')
        info['pageErrors']=errors
        record['views'][str(width)]=info
        page.screenshot(path=str(root/'research'/f'math-ch47-luna-reader-{width}.png'),full_page=True)
        if width==390:
            before=page.evaluate("[...document.querySelectorAll('details')].map((d,i)=>(d.open=i%2===0,d.open))")
            page.emulate_media(media='print');page.evaluate("dispatchEvent(new Event('beforeprint'))")
            during=page.evaluate("[...document.querySelectorAll('details')].map(d=>({open:d.open,contentVisible:!!d.querySelector('p').getClientRects().length}))")
            page.evaluate("dispatchEvent(new Event('afterprint'))")
            after=page.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)")
            page.pdf(path=str(root/'research'/'math-ch47-luna-reader-print.pdf'),format='A4',print_background=True)
            after_pdf=page.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)")
            record['print']={'before':before,'during':during,'after':after,'after_pdf':after_pdf,'restored':before==after==after_pdf,'allSolutionsVisible':all(x['open'] and x['contentVisible'] for x in during)}
        page.close()
    browser.close()
(root/'research'/'math-ch47-luna-reader-results.json').write_text(json.dumps(record,indent=2))
print(json.dumps(record,indent=2))
assert all(int(w)==v['viewport'] and v['docWidth']<=v['viewport'] and v['mathContainers']>0 and not v['mathErrors'] and not v['brokenImages'] and not v['pageErrors'] for w,v in record['views'].items())
assert record['print']['restored'] and record['print']['allSolutionsVisible']
