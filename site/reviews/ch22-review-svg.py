"""Decode saved SVG coordinates using its tick marks; test independent physics."""
import xml.etree.ElementTree as ET
from pathlib import Path
import re,json,math,runpy
import numpy as np
from playwright.sync_api import sync_playwright
BASE=Path(__file__).resolve().parents[1]
func=runpy.run_path(str(BASE/'reviews/ch22-review-check.py'))
ns={'s':'http://www.w3.org/2000/svg'}
def ticks(ax,which):
    axis=[g for g in ax.findall('./s:g',ns) if g.attrib.get('id','').startswith('matplotlib.axis')][which]
    pts=[]; islog=False
    for g in axis.findall('./s:g',ns):
        if not g.attrib.get('id','').startswith(('xtick','ytick')):continue
        texts=g.findall('.//s:text',ns)
        if not texts:continue
        ts=texts[0].findall('s:tspan',ns)
        try:
            if ts:
                mant=ts[0].text.replace('×10','')
                val=(1 if mant=='10' else float(mant))*10**float(ts[1].text.replace('−','-'));islog=True
            else:val=float(texts[0].text.replace('−','-'))
        except (ValueError,TypeError,IndexError):continue
        use=g.find('.//s:use',ns)
        if use is not None:pts.append((float(use.attrib['x' if which==0 else 'y']),val))
    pix=np.array([a for a,b in pts]);val=np.array([b for a,b in pts]); val=np.log10(val) if islog else val
    fit=np.polyfit(pix,val,1)
    return lambda x:10**np.polyval(fit,x) if islog else np.polyval(fit,x)
out={}
for name in ['occupation','trap','eos','virial']:
    path=BASE/f'figures/ch22-{name}.svg';root=ET.parse(path).getroot(); curves=[]
    axes=[g for g in root.findall('.//s:g',ns) if g.attrib.get('id','').startswith('axes_')]
    for ai,ax in enumerate(axes):
        fx,fy=ticks(ax,0),ticks(ax,1)
        for g in ax.findall('./s:g',ns):
            if not g.attrib.get('id','').startswith('line2d_'):continue
            p=g.find('./s:path',ns);us=g.findall('.//s:use',ns)
            if p is not None and 'clip-path' in p.attrib:
                nums=[float(x) for x in re.findall(r'-?\d+(?:\.\d+)?(?:e[+-]?\d+)?',p.attrib['d'])]
                pts=np.array(nums).reshape(-1,2)
            elif len(us)>2:pts=np.array([[float(u.attrib['x']),float(u.attrib['y'])] for u in us])
            else:continue
            x,y=fx(pts[:,0]),fy(pts[:,1]);curves.append({'axis':ai,'points':len(x),'first':[x[0],y[0]],'last':[x[-1],y[-1]]})
            ci=sum(c['axis']==ai for c in curves)-1
            expected=None
            if name=='occupation':expected=1/(1+np.exp((x-1)/[.03,.1,.3][ci])) if ai==0 else (x*(1-x) if ci==0 else x)
            if name=='trap':expected=((x+1)*(x+2)/2 if ci==0 else x*x/2) if ai==0 else ((x+1)*(x+2)*(x+3)/6 if ci==0 else x**3/6)
            if expected is not None:curves[-1]['max_absolute_data_error']=float(np.max(abs(y-expected)))
            if name=='eos' and ai<2 and ci==0:
                diffs=[]
                for j in [0,len(x)//2,len(x)-1]:
                    q=func['root'](x[j]);want=q if ai==0 else func['moment'](1.5,q,x[j]);diffs.append(float(abs(y[j]-want)))
                curves[-1]['three_independent_vertex_errors']=diffs
            if name=='virial' and ai==0 and ci in [0,2]:
                eta=1 if ci==0 else -1;xx=float(x[-1]);z=func['bisect'](lambda z:func['fs'](1.5,z,eta)-xx,1e-8,.25,xtol=1e-14)
                curves[-1]['independent_last_vertex_error']=abs(float(y[-1])-func['fs'](2.5,z,eta)/xx)
    out[name]=curves
(BASE/'reviews/ch22-review-svg-results.json').write_text(json.dumps(out,indent=2))
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    page=browser.new_page(viewport={'width':1450,'height':640},device_scale_factor=1)
    for name in out:
        page.set_content('<meta charset="utf-8"><body style="margin:0;background:#11161c">'+(BASE/f'figures/ch22-{name}.svg').read_text(encoding='utf-8').split('<svg',1)[1].join(['<svg',''])+'</body>')
        page.screenshot(path=str(BASE/f'reviews/ch22-review-final-svg-{name}.png'),full_page=True,animations='disabled',timeout=10000)
    browser.close()
(BASE/'reviews/ch22-review-svg-results.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
