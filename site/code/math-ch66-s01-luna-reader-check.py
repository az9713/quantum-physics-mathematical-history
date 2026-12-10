from playwright.sync_api import sync_playwright
from pathlib import Path
import hashlib,json,fitz
root=Path('book').resolve(); target=root/'chapters'/'ch66-s01.html'
report={'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'views':{},'print':{}}
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
    for width in (1440,390):
        page=browser.new_page(viewport={'width':width,'height':900})
        errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(target.as_uri(),wait_until='load');page.evaluate('MathJax.startup.promise')
        page.wait_for_timeout(500)
        info=page.evaluate('''()=>({viewport:innerWidth,docWidth:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,mathErrors:document.querySelectorAll('mjx-merror').length,broken:[...document.images].filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.src),equations:[...document.querySelectorAll('.eq')].map(x=>({outerTab:x.tabIndex,inner:[...x.querySelectorAll('mjx-container')].map(y=>({tab:y.tabIndex,client:y.clientWidth,scroll:y.scrollWidth,overflow:getComputedStyle(y).overflowX}))}))})''')
        info['pageErrors']=errors;report['views'][str(width)]=info
        page.screenshot(path=str(root/'reviews'/f'math-ch66-s01-luna-reader-{width}.png'),full_page=True)
        if width==390:
            # Focus each genuinely overwide MathJax container and check that keyboard End scrolls it.
            scroll_cases=[]
            for i in range(page.locator('.eq mjx-container').count()):
                node=page.locator('.eq mjx-container').nth(i)
                dims=node.evaluate('(e)=>({client:e.clientWidth,scroll:e.scrollWidth,tab:e.tabIndex})')
                if dims['scroll']>dims['client']+1:
                    node.focus(); before=node.evaluate('(e)=>e.scrollLeft');page.keyboard.press('ArrowRight');page.keyboard.press('ArrowRight');after=node.evaluate('(e)=>e.scrollLeft')
                    scroll_cases.append({'index':i,'tab':dims['tab'],'before':before,'after':after,'max':dims['scroll']-dims['client']})
            report['views'][str(width)]['keyboardScrollCases']=scroll_cases
    page=browser.new_page(viewport={'width':1440,'height':900})
    events=[];page.expose_function('recordPrint',lambda e:events.append(e))
    page.goto(target.as_uri(),wait_until='load');page.evaluate('MathJax.startup.promise')
    page.evaluate("addEventListener('beforeprint',()=>window.recordPrint('beforeprint'));addEventListener('afterprint',()=>window.recordPrint('afterprint'))")
    before=page.evaluate("[...document.querySelectorAll('details')].map((d,i)=>(d.open=i%2===0,d.open))")
    page.pdf(path=str(root/'reviews'/'math-ch66-s01-luna-reader-print.pdf'),format='A4',margin={'top':'12mm','bottom':'12mm','left':'10mm','right':'10mm'},print_background=True)
    after=page.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)")
    during=page.evaluate("[...document.querySelectorAll('details')].map(d=>({open:d.open,visible:!!d.querySelector('p').getClientRects().length}))")
    report['print']={'before':before,'after':after,'during':during,'events':events,'restored':before==after,'allSolutionsVisible':all(x['visible'] for x in during)}
    doc=fitz.open(root/'reviews'/'math-ch66-s01-luna-reader-print.pdf')
    pdftext='\n'.join(p.get_text() for p in doc)
    headings=['Problem 1: exchange versus full winding','Problem 2: characters for three strands','Problem 3: a contact-domain threshold']
    report['print']['pages']=len(doc)
    report['print']['problemHeadingsInPDF']={h:h in pdftext for h in headings}
    report['print']['solutionCount']=pdftext.count('Solution.')
    page.close();browser.close()
(root/'reviews'/'math-ch66-s01-luna-reader-results.json').write_text(json.dumps(report,indent=2))
print(json.dumps({'sha256':report['sha256'],'views':{k:{'docWidth':v['docWidth'],'viewport':v['viewport'],'math':v['math'],'errors':v['mathErrors'],'broken':v['broken'],'keyboardScrollCases':v.get('keyboardScrollCases')} for k,v in report['views'].items()},'print':report['print']},indent=2))
assert all(v['docWidth']<=v['viewport'] and v['math']>=164 and v['mathErrors']==0 and not v['broken'] and not v['pageErrors'] for v in report['views'].values())
assert len(report['views']['390']['keyboardScrollCases'])==3 and all(x['after']>x['before'] and x['tab']>=0 for x in report['views']['390']['keyboardScrollCases'])
assert report['print']['restored'] and report['print']['allSolutionsVisible'] and report['print']['events']==['beforeprint','afterprint']
assert all(report['print']['problemHeadingsInPDF'].values()) and report['print']['solutionCount']==3
