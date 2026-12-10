"""Render and inspect both biography pages at desktop, mobile, and print sizes."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
import fitz

ROOT=Path(r"workspace")
OUT=ROOT/"book/research"
results=[]
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",headless=True,args=["--no-sandbox"])
 for person,claim_prefix in [("weinberg","SW"),("salam","LS")]:
  errors=[];page_errors=[];failed=[];bad=[]
  page=browser.new_page(viewport={"width":1440,"height":1000},device_scale_factor=1)
  page.on("console",lambda m:errors.append(m.text) if m.type=="error" else None)
  page.on("pageerror",lambda e:page_errors.append(str(e)))
  page.on("requestfailed",lambda r:failed.append({"url":r.url,"failure":r.failure}))
  page.on("response",lambda r:bad.append({"url":r.url,"status":r.status}) if r.status>=400 else None)
  url=f"[local-preview]/book/lives/{person}.html"
  response=page.goto(url,wait_until="networkidle")
  page.locator(".portrait img").wait_for(state="visible")
  page.wait_for_function("document.querySelector('.portrait img').complete")
  desktop=page.evaluate(f"""() => ({{title:document.title,viewport:[innerWidth,innerHeight],documentWidth:document.documentElement.scrollWidth,bodyWidth:document.body.scrollWidth,image:{{complete:document.querySelector('.portrait img').complete,naturalWidth:document.querySelector('.portrait img').naturalWidth,naturalHeight:document.querySelector('.portrait img').naturalHeight}},claimCount:document.querySelectorAll('p[id^={claim_prefix}]').length,brokenFragments:[...document.querySelectorAll('a[href^=\\\"#]')].filter(a=>!document.getElementById(decodeURIComponent(a.hash.slice(1)))).map(a=>a.hash)}})""")
  page.screenshot(path=str(OUT/f"life-{person}-desktop-1440.png"),full_page=False)
  page.set_viewport_size({"width":390,"height":844})
  mobile=page.evaluate("""() => ({viewport:[innerWidth,innerHeight],documentWidth:document.documentElement.scrollWidth,bodyWidth:document.body.scrollWidth,mainWidth:document.querySelector('main').getBoundingClientRect().width,imageWidth:document.querySelector('.portrait img').getBoundingClientRect().width})""")
  page.screenshot(path=str(OUT/f"life-{person}-mobile-390.png"),full_page=False)
  page.locator('a[href="#sources"]').first.click()
  source_nav=page.evaluate("()=>location.hash==='#sources'")
  page.emulate_media(media="print")
  print_style=page.evaluate("""() => ({active:matchMedia('print').matches,htmlBackground:getComputedStyle(document.documentElement).backgroundColor,bodyBackground:getComputedStyle(document.body).backgroundColor,documentWidth:document.documentElement.scrollWidth})""")
  pdf=OUT/f"life-{person}-print-letter.pdf"
  page.pdf(path=str(pdf),format="Letter",print_background=True)
  doc=fitz.open(pdf);pages=[];sample=sorted(set([0,len(doc)//2,len(doc)-1]))
  for i,pdfpage in enumerate(doc):
   rect=pdfpage.rect;blocks=[b for b in pdfpage.get_text("blocks") if len(b)>=5 and str(b[4]).strip()]
   bounds=[(round(b[0],1),round(b[1],1),round(b[2],1),round(b[3],1)) for b in blocks]
   pages.append({"page":i+1,"width_pt":round(rect.width,1),"height_pt":round(rect.height,1),"text_blocks":len(blocks),"min_x_pt":min((b[0] for b in bounds),default=None),"max_x_pt":max((b[2] for b in bounds),default=None),"min_y_pt":min((b[1] for b in bounds),default=None),"max_y_pt":max((b[3] for b in bounds),default=None),"outside_18pt_safe_area":[b for b in bounds if b[0]<18 or b[1]<18 or b[2]>rect.width-18 or b[3]>rect.height-18]})
   if i in sample:pdfpage.get_pixmap(matrix=fitz.Matrix(1.25,1.25),alpha=False).save(OUT/f"life-{person}-print-page-{i+1}.png")
  result={"url":url,"http_status":response.status if response else None,"desktop_1440":desktop,"mobile_390":mobile,"source_navigation_works":source_nav,"print_mode":print_style,"pdf_bytes":pdf.stat().st_size,"pdf_pages":len(doc),"print_page_bounds":pages,"rendered_sample_pages":[i+1 for i in sample],"console_errors":errors,"page_errors":page_errors,"failed_requests":failed,"bad_responses":bad}
  (OUT/f"life-{person}-browser-check.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
  results.append(result);page.close()
 browser.close()
print(json.dumps(results,indent=2))
