from ch36_fetch import run
from pathlib import Path
import requests,bs4
base='https://electronicsandbooks.com/edt/manual/Magazine/P/'
def raw(y,v,i,p,ser='PR',title='Physical Review',abb='PhysRev'):
 return f'{base}{title}/{title} {y}/root/data/{abb} {y}/pdf/{ser}/v{v}/i{i}/{ser}_v{v}_p{p}_1.pdf'
q={'fl67':raw(1967,161,1,179),'y68':raw(1968,168,5,1920),'ll63':raw(1963,130,4,1605),'l63':raw(1963,130,4,1616),'y67':raw(1967,19,23,1312,'PRL','Physical Review Letters','PhysRevLett'),'y67b':raw(1967,19,23,1312,'PRL'),'mc64':'https://jupiter.chem.uoa.gr/thanost/papers/Hon_thesis/JMP_5%281964%29622.pdf','yy66':raw(1966,150,1,321)}
run('access5',q)
for sub in ['','Physical Review/','Physical Review Letters/','Physical Review/Physical Review 1968/']:
 try:
  r=requests.get(base+sub,timeout=8);s=bs4.BeautifulSoup(r.content,'html.parser');print(r.status_code,sub,[(a.get('href')) for a in s.select('a') if any(key in str(a)for key in ['Review','196','root'])][:24]);Path('../research/ch36-dir'+sub.replace('/','-')+'.txt').write_text(str(s)[:50000],encoding='utf8')
 except Exception as e:print(str(e)[:80])
