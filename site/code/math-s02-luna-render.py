from pathlib import Path
import hashlib, json
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[2]
html=(root/'book/chapters/ch11-s02.html').resolve()
out=root/'book/research'
result={'html_sha256':hashlib.sha256(html.read_bytes()).hexdigest(),'viewports':[], 'local_links':[], 'page_errors':[]}
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
    page=browser.new_page(viewport={'width':1440,'height':1000})
    page.on('pageerror',lambda e:result['page_errors'].append(str(e)))
    page.goto(html.as_uri(),wait_until='load')
    page.evaluate('MathJax.startup.promise.then(()=>undefined)')
    for width in (1440,390):
        page.set_viewport_size({'width':width,'height':1000})
        state=page.evaluate('''()=>({innerWidth,docWidth:document.documentElement.scrollWidth,
          bodyWidth:document.body.scrollWidth,math:document.querySelectorAll('mjx-container').length,
          mathErrors:document.querySelectorAll('mjx-merror').length,
          images:[...document.images].map(i=>({src:i.getAttribute('src'),ok:i.complete&&i.naturalWidth>0}))})''')
        state['width']=width
        result['viewports'].append(state)
        page.screenshot(path=str(out/f'math-s02-luna-screen-{width}.png'),full_page=False)
    links=page.locator('a[href]').evaluate_all("as=>as.map(a=>a.getAttribute('href')).filter(h=>h&&!/^(https?:|mailto:)/.test(h))")
    for href in links:
        target=(html.parent / href.split('#')[0]).resolve() if href.split('#')[0] else html
        exists=target.exists()
        fragment=href.split('#',1)[1] if '#' in href else ''
        fragment_ok=True
        if exists and fragment:
            from bs4 import BeautifulSoup
            fragment_ok=fragment in {x.get('id') for x in BeautifulSoup(target.read_text(encoding='utf-8'),'html.parser').select('[id]')}
        result['local_links'].append({'href':href,'exists':exists,'fragment_ok':fragment_ok})
    page.locator('details').evaluate_all('ds=>ds.forEach((d,i)=>d.open=(i%2===0))')
    prior=page.locator('details').evaluate_all('ds=>ds.map(d=>d.open)')
    page.emulate_media(media='print')
    page.evaluate("dispatchEvent(new Event('beforeprint'))")
    result['print_all_solutions_open']=page.locator('details').evaluate_all('ds=>ds.every(d=>d.open)')
    page.pdf(path=str(out/'math-s02-luna-print.pdf'),format='A4',print_background=True)
    page.evaluate("dispatchEvent(new Event('afterprint'))")
    page.emulate_media(media='screen')
    result['print_state_restored']=prior==page.locator('details').evaluate_all('ds=>ds.map(d=>d.open)')
    browser.close()
result['all_local_links_ok']=all(x['exists'] for x in result['local_links'])
result['all_local_fragments_ok']=all(x['fragment_ok'] for x in result['local_links'])
import fitz
pdf=fitz.open(out/'math-s02-luna-print.pdf')
result['print_pages']=len(pdf)
result['print_solution_pages']=[i+1 for i,p in enumerate(pdf) if any(x in p.get_text() for x in ('excited harmonic oscillator','A sideband threshold','finite-dimensional obstruction'))]
(out/'math-s02-luna-render-results.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
