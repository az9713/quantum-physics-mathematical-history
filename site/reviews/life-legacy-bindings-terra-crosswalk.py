from pathlib import Path
from bs4 import BeautifulSoup
import json,hashlib
maps={
'planck':{'opportunity':['LP01,LP02','LP03','LP04,LP05','LP05,LP06'],'work':['LP07','LP06','LP09','Einstein relationship, LP09 context'],'household':['LP08,LP10','LP12','LP13','LP11'],'music':['LP14','LP15','LP14','LP16'],'uncertainty':['LP17','LP18','LP17,LP18 interpretation'],'war':['LP20,LP21','LP22','LP23','LP24'],'institution':['LP25','LP26','LP26 interpretation','LP27','LP28','LP29'],'choices':['LP30','LP30 scholarly interpretation','LP31','LP25–LP31 interpretation'],'last-years':['LP32','LP33,LP34','LP33–LP34 interpretation','LP35,LP36','LP32–LP36 interpretation'],'documents':['source methodology','source methodology','LP37','LP37']},
'rutherford':{'family':['R01,R02','R03','R04','R05'],'cambridge':['R06','R07','R08','R09'],'mary':['R10','R11,R12','R13,R14'],'montreal':['R15','R16','R17','R18'],'women':['R19','R20,R21','R19–R21 interpretation'],'manchester':['R22','R23','R24,R25','R26','R25'],'war':['R27','R27 context','R28','R29'],'cavendish':['R30,R31','R30–R32 interpretation','R32','R33','R34'],'pleasures':['R35','R36','R37','R38,R39'],'politics':['R40','R41','R42','R43','R44','R45'],'last':['R46,R47','R48','R01–R48 synthesis']},
'bohr':{'childhood':['B01,B02','B03,B04','B05','B06,B07'],'margrethe':['B08,B09','B10,B11','B10–B11 interpretation','B12'],'england':['B13','B14','B15'],'atom':['B16','B17','B18','B19'],'institute':['B20,B21','B22','B23','B24'],'conversation':['B25','B26','B27','B28','B29'],'family':['B30','B31','B32','B33','B31–B33 interpretation'],'occupation':['B34','B35','B36','B37','B38'],'weapons':['B39','B40','B41','B42','B43'],'open-world':['B44','B45','B46','B44–B46 interpretation'],'later':['B47','B48','B49,B50','B51','B01–B51 synthesis']},
'einstein':{'childhood':['LE01,LE02,LE03','LE03, Talmey citation repair','LE04','LE05'],'education':['LE06','LE07','LE08','LE09'],'bern':['LE10,LE11','LE12','LE13','LE14','LE15,LE47'],'mileva':['LE16','LE17','LE09,LE17 interpretation','LE18,LE19','LE20','LE21'],'career':['LE15,scientific chapters','LE22','LE23','LE23','LE28','LE29,LE30','LE29'],'separation':['LE25','LE24,LE25,LE27','LE26','LE19,LE26 interpretation','LE27,LE39'],'pleasures':['LE26','LE31','LE32'],'public':['LE33','LE33,LE38 Zionism references','LE34','LE35'],'exile':['LE36','LE37','LE38','LE39','LE40'],'responsibility':['LE41','LE42','LE43','LE44','LE45','LE46'],'last':['LE27,quantum context','LE47','LE48','LE49'],'documents':['source methodology','image access methodology','LE50']}}
for name,sections in maps.items():
 path=Path('book/lives/'+name+'.html');s=BeautifulSoup(path.read_text(encoding='utf-8'),'html.parser');src={x.get('id') for x in s.select('ol.references li[id]')};rows=[]
 for section,events in sections.items():
  h=s.find(id=section)
  if not h:raise ValueError((name,section,'missing section'))
  paras=[];el=h.find_next_sibling()
  while el and el.name not in ('h2','footer'):
   if el.name=='p':paras.append(el)
   el=el.find_next_sibling()
  if len(paras)!=len(events):raise ValueError((name,section,len(paras),len(events)))
  for i,(p,event) in enumerate(zip(paras,events),1):
   cites=[a['href'][1:] for a in p.select('a[href^="#"]') if a['href'][1:] in src]
   rows.append({'id':section+':'+str(i),'current_text':p.get_text(' ',strip=True),'review_crosswalk':event,'source_ids':cites})
 refs=[{'id':e['id'],'text':e.get_text(' ',strip=True),'urls':[a['href'] for a in e.select('a[href]')]} for e in s.select('ol.references li[id]')]
 out={'portrait':name,'html_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'prior_history_review':f'book/reviews/life-{name}-history.md','paragraphs':rows,'references':refs,'status':'crosswalk for source review; no verdict until checked','source_limits':'Use cited review and ledger; original primary material inspected only as specifically recorded.'}
 Path(f'book/reviews/life-legacy-bindings-terra-{name}-claim-crosswalk.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(name,'paragraphs',len(rows),'refs',len(refs),'no-source',sum(not x['source_ids'] for x in rows))
