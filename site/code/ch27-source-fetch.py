"""Acquire public source through ordinary browser navigation; record responses."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json
out=Path(__file__).resolve().parents[1]/'research'
records=[]
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    context=browser.new_context(accept_downloads=True)
    page=context.new_page()
    def response(r):
        if 'Thomas.pdf' in r.url:
            typ=r.headers.get('content-type','');records.append({'url':r.url,'status':r.status,'type':typ})
    page.on('response',response)
    try:
        with page.expect_download(timeout=45000) as pending:
            page.goto('https://is.muni.cz/el/sci/jaro2015/F8592/um/Thomas.pdf',wait_until='domcontentloaded',timeout=30000)
        download=pending.value
        download.save_as(out.parent/'sources/primary/ch27-thomas1927-original.pdf')
        records.append({'download_failure':download.failure()})
    except Exception as e:records.append({'navigation':str(e)})
    try:
        fetched=context.request.get('https://is.muni.cz/el/sci/jaro2015/F8592/um/Thomas.pdf',timeout=45000)
        payload=fetched.body()
        records.append({'request_status':fetched.status,'bytes':len(payload),'pdf_magic':payload.startswith(b'%PDF')})
        if payload.startswith(b'%PDF'):(out.parent/'sources/primary/ch27-thomas1927-original.pdf').write_bytes(payload)
    except Exception as e:records.append({'request_error':str(e)})
    browser.close()
(out/'ch27-thomas-fetch.json').write_text(json.dumps(records,indent=2))
print(json.dumps(records,indent=2))
