from pathlib import Path
from bs4 import BeautifulSoup
import json
out={}
for name in ('einstein','bohr','rutherford'):
 path=Path('book/research/life-'+name+('-events.json' if name=='einstein' else '-plan.json')); d=json.loads(path.read_text(encoding='utf-8'));s=BeautifulSoup(Path('book/lives/'+name+'.html').read_text(encoding='utf-8'),'html.parser');bad=[]
 for x in d['sources']:
  n=s.find(id=x['id']);text=n.get_text(' ',strip=True) if n else ''; urls=[a['href'] for a in n.select('a[href]')] if n else []
  expected=x['description'] if name=='einstein' else x['citation']
  if text!=expected or urls!=x['urls']:bad.append({'id':x['id'],'text_matches':text==expected,'links_match':urls==x['urls']})
 out[name]={'source_count':len(d['sources']),'mismatches':bad}
Path('book/reviews/life-legacy-bindings-terra-sources.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,ensure_ascii=False,indent=2))
