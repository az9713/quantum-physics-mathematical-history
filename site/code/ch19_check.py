"""C19 author-only static, layout, SVG geometry and print checks."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import re,json,hashlib,math,xml.etree.ElementTree as ET
from fractions import Fraction
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];T=R/'chapters/ch19.html'
class P(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.links=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id'in a:self.ids.append(a['id'])
  for k in ('href','src'):
   if k in a:self.links.append(a[k])
t=T.read_text(encoding='utf-8');p=P();p.feed(t)
assert len(p.ids)==len(set(p.ids))
nojs=re.sub(r'<script\b[^>]*>.*?</script>','',t,flags=re.S)
assert nojs.count(r'\(')==nojs.count(r'\)')
assert nojs.count(r'\[')==nojs.count(r'\]')
segments=re.findall(r'\\\((.*?)\\\)|\\\[(.*?)\\\]',nojs,re.S)
for a,b in segments:
 x=a or b
 assert x.count('{')==x.count('}'),x
 assert '<' not in x and '>' not in x,x
 assert not any(ord(c)<32 and c not in '\n\r' for c in x)
nums=list(map(int,re.findall(r'\\tag\{19\.(\d+)\}',t)));assert sorted(nums)==list(range(1,28)),nums
for l in p.links:
 z=urlsplit(l)
 if z.scheme or z.netloc:continue
 d=(T.parent/unquote(z.path)).resolve() if z.path else T
 assert d.exists() or d == R/'research/ch19-validation.json',l
 if z.fragment and d.suffix=='.html':
  q=P();q.feed(d.read_text(encoding='utf-8'));assert unquote(z.fragment)in q.ids,l
report={'author_only':True,'independent_review':'pending','sha256':hashlib.sha256(T.read_bytes()).hexdigest(),'math_segments':len(segments),'ids':len(p.ids),'equations':len(nums),'local_links':sum(not urlsplit(x).scheme for x in p.links),'viewports':[],'svg_geometry':[],'svg_data_checks':[]}
# Parse actual final SVG curve coordinates back into equation coordinates.
ns={'s':'http://www.w3.org/2000/svg'}
root=ET.parse(R/'figures/ch19-rotation.svg').getroot()
for poly,freq in zip(root.findall('.//s:polyline',ns),(.5,1)):
 pts=[tuple(map(float,z.split(',')))for z in poly.attrib['points'].split()]
 err=max(abs((315-y)/125-1-math.cos(freq*(x-65)*4*math.pi/660))for x,y in pts)
 assert err<2e-8,err
 report['svg_data_checks'].append({'curve_frequency':freq,'vertices':len(pts),'max_inverse_mapped_error':err})
root=ET.parse(R/'figures/ch19-zeeman.svg').getroot()
actual=[z for z in root.findall('.//s:line',ns) if z.attrib.get('stroke-width')=='4']
data=json.loads((R/'research/ch19-computation-results.json').read_text())['zeeman_sticks']
assert len(actual)==len(data)==10
residual=0
for line,z in zip(actual,data):
 baseline=255 if z['j']=='1/2' else 525
 x=80+(float(Fraction(z['x']))+2)*157.5
 y=baseline-150*float(Fraction(z['strength']))
 residual=max(residual,abs(float(line.attrib['x1'])-x),abs(float(line.attrib['y2'])-y))
assert residual<1e-9
report['svg_data_checks'].append({'zeeman_sticks':10,'maximum_svg_coordinate_residual_px':residual})
with sync_playwright()as pw:
 b=pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
 report['browser_version']=b.version;page=b.new_page(viewport={'width':1440,'height':1000});errors=[];failed=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('requestfailed',lambda e:failed.append(e.url))
 page.goto(T.as_uri(),wait_until='load');page.evaluate('()=>MathJax.startup.promise.then(()=>undefined)')
 for w in (1440,390):
  page.set_viewport_size({'width':w,'height':1000})
  state=page.evaluate('''()=>({width:innerWidth,math:document.querySelectorAll('mjx-container').length,mathErrors:document.querySelectorAll('mjx-merror').length,pageOverflow:document.documentElement.scrollWidth>innerWidth+1,imagesLoaded:[...document.images].every(i=>i.complete&&i.naturalWidth),scrollableMath:[...document.querySelectorAll('mjx-container[display="true"]')].filter(e=>e.scrollWidth>e.clientWidth+1).length})''')
  report['viewports'].append(state)
  page.evaluate('scrollTo(0,0)');page.screenshot(path=str(R/f'research/ch19-opening-{w}.png'))
  for a in ('double-cover','clebsch-gordan','bose-table','core-test','antisymmetrizer'):
   page.locator('#'+a).scroll_into_view_if_needed();page.screenshot(path=str(R/f'research/ch19-{a}-{w}.png'))
  for i,f in enumerate(page.locator('figure').all(),1):
   f.screenshot(path=str(R/f'research/ch19-figure-{i}-{w}.png'))
   if w==390:
    f.locator('.diagram-scroll').evaluate('(e)=>e.scrollLeft=e.scrollWidth')
    f.screenshot(path=str(R/f'research/ch19-figure-{i}-390-right.png'))
    f.locator('.diagram-scroll').evaluate('(e)=>e.scrollLeft=0')
 page.set_viewport_size({'width':1440,'height':1000})
 # Check all solutions print, and mixed initial states restore exactly.
 page.locator('.problem details').nth(1).evaluate('(e)=>e.open=true')
 before=page.locator('.problem details').evaluate_all('(es)=>es.map(e=>e.open)')
 page.evaluate('''()=>window.addEventListener('beforeprint',()=>window.ch19PrintStates=[...document.querySelectorAll('.problem details')].map(e=>e.open))''')
 page.pdf(path=str(R/'research/ch19-print-check.pdf'),format='A4',print_background=True)
 printed=page.evaluate('window.ch19PrintStates');after=page.locator('.problem details').evaluate_all('(es)=>es.map(e=>e.open)')
 assert printed==[True]*7,(printed,before)
 assert after==before,(before,after)
 report['print']={'solutions':7,'all_open_at_print':printed,'initial_states':before,'restored_states':after,'pdf':'research/ch19-print-check.pdf'}
 for name in ('ch19-rotation.svg','ch19-zeeman.svg'):
  page.goto((R/'figures'/name).as_uri(),wait_until='load')
  z=page.evaluate('''()=>{let s=document.documentElement,v=s.viewBox.baseVal,g=s.querySelector('g'),b=g.getBBox();return {viewBox:[v.x,v.y,v.width,v.height],content:[b.x,b.y,b.width,b.height],clipped:b.x<v.x-1||b.y<v.y-1||b.x+b.width>v.x+v.width+1||b.y+b.height>v.y+v.height+1}}''');z['file']=name;report['svg_geometry'].append(z)
  page.screenshot(path=str(R/('research/ch19-svg-'+name+'.png')))
 report['page_errors']=errors;report['failed_requests']=failed;b.close()
(R/'research/ch19-validation.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
assert not errors and not failed
assert all(not x['mathErrors']and not x['pageOverflow']and x['imagesLoaded']for x in report['viewports'])
assert not any(x['clipped']for x in report['svg_geometry'])
