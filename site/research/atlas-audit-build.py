from pathlib import Path
import json, re, hashlib

ROOT=Path('book')
people=[
('planck','Max Planck'),('einstein','Albert Einstein'),('rutherford','Ernest Rutherford'),('bohr','Niels Bohr'),('de-broglie','Louis de Broglie'),('heisenberg','Werner Heisenberg'),('born','Max Born'),('jordan','Pascual Jordan'),('schrodinger','Erwin Schrödinger'),('pauli','Wolfgang Pauli'),('dirac','Paul Dirac'),('carl-anderson','Carl David Anderson'),('fermi','Enrico Fermi'),('bose','Satyendra Nath Bose'),('yang','Chen Ning Yang'),('mills','Robert L. Mills'),('lee','Tsung-Dao Lee'),('wu','Chien-Shiung Wu'),('higgs','Peter Higgs'),('englert','François Englert'),('brout','Robert Brout'),('philip-anderson','Philip W. Anderson'),('goldstone','Jeffrey Goldstone'),('nambu','Yoichiro Nambu'),('weinberg','Steven Weinberg'),('salam','Abdus Salam'),('wilczek','Frank Wilczek'),('gross','David J. Gross'),('politzer','H. David Politzer'),('gell-mann','Murray Gell-Mann'),('zweig','George Zweig'),('minkowski','Hermann Minkowski'),('grossmann','Marcel Grossmann'),('schwarzschild','Karl Schwarzschild'),('newton','Isaac Newton'),('galileo','Galileo Galilei'),('kepler','Johannes Kepler'),('huygens','Christiaan Huygens'),('hooke','Robert Hooke'),('wren','Christopher Wren'),('halley','Edmond Halley')]

def src(title,url,locator,kind): return {'title':title,'url':url,'locator':locator,'source_kind':kind}
S={
'roster':src('Historical roster and source review','https://bigthink.com/series/full-interview/physics-of-the-universe/','Overlapping 5:13–8:00 transcript; book/reviews/historical-roster-review.md','publisher transcript'),
'dirac':src('P. A. M. Dirac papers, AIP archive catalogue','https://history.aip.org/history/catalog/icos/1383.html','Collection description and named correspondents; individual letters not examined','archive catalogue'),
'schr':src('Erwin Schrödinger selected correspondence, AIP archive catalogue','https://history.aip.org/history/catalog/icos/5852.html','Collection description and named correspondents; individual letters not examined','archive catalogue'),
'bohr':src('Niels Bohr scientific correspondence, AIP archive catalogue','https://history.aip.org/catalog/icos/3834.html','Supplement collection and named correspondents; individual letters not examined','archive catalogue'),
'bohrpauli':src('Wolfgang Pauli correspondence with Niels Bohr','https://history.aip.org/history/catalog/icos/1490.html','Catalogue description, 1922–1956','archive catalogue'),
'planckein':src('Albert Einstein collection, AIP archive catalogue','https://history.aip.org/catalog/icos/1394.html','Collection description: Planck is a correspondent','archive catalogue'),
'bornletters':src('Max Born correspondence with Albert Einstein','https://history.aip.org/history/catalog/icos/1356.html','Archive catalogue, circa 1916–1954; individual letters not inspected','archive catalogue'),
'einbohr':src('Einstein and Bohr: letters of 1922 and 1923','https://www.einstein.caltech.edu/documents/27041/nobel-ae-bohr.pdf','11 November 1922 and 10 January 1923, facsimiles and translations','contemporary letters in edited collection'),
'epr':src('Einstein, Podolsky and Rosen, Can Quantum-Mechanical Description of Physical Reality Be Considered Complete?','https://doi.org/10.1103/PhysRev.47.777','1935 article and author list','original paper / publisher record'),
'bohr1935':src('Bohr, Can Quantum-Mechanical Description of Physical Reality Be Considered Complete?','https://doi.org/10.1103/PhysRev.48.696','1935 reply to EPR','original paper / publisher record'),
'entwurf':src('Einstein and Grossmann, Entwurf einer verallgemeinerten Relativitätstheorie','https://zenodo.org/records/7092832','1913 work: physical and mathematical parts and credited authors','archival publication record'),
'grossmann':src('Marcel Grossmann biography and correspondence','https://mathshistory.st-andrews.ac.uk/Biographies/Grossmann/','Einstein dedication, 1912 letter and collaboration','scholarly biography with quoted documents'),
'mink':src('Hermann Minkowski, ETH library and university archive','https://library.ethz.ch/sammlungen-und-archive/kurzportraets/hermann-minkowski-1864-1909.html','Einstein student record and spacetime work','university archive'),
'schwarz':src('The First Solutions and the Challenge of Their Interpretation','https://www.degruyterbrill.com/document/doi/10.1515/9781400888689-008/html','Scholarly edition quotes Einstein to Schwarzschild, 9 January 1916','scholarly edition quoting contemporary letter'),
'bose':src('Bose, Einstein and the origins of quantum statistics','https://doi.org/10.1063/1.2387088','1924 Einstein postcard, translation and publication; historical account','scholarly history quoting correspondence'),
'ein1925':src('Collected Papers of Albert Einstein, Volume 15 introduction','https://assets.press.princeton.edu/chapters/i11327.pdf','Introduction, matter-wave and ideal-gas discussion','scholarly edition introduction'),
'bohrruth':src('Rutherford’s Nuclear World, AIP','https://history.aip.org/exhibits/rutherford/sections/alpha-particles-atom.html','Bohr first worked with Rutherford in Manchester in 1912','institutional history'),
'three':src('Born, Heisenberg and Jordan, Zur Quantenmechanik II','https://uni-tuebingen.de/fileadmin/Uni_Tuebingen/Fakultaeten/MathePhysik/Institute/IAP/Forschung/MOettel/Geburt_QM/born_jordan_heisenberg_ZPhys_35_557_1926.pdf','Opening page and three-author byline; received 16 Nov 1925','original paper scan'),
'bj':src('Born and Jordan, Zur Quantenmechanik','https://doi.org/10.1007/BF01328531','1925 paper and author list','original paper / publisher metadata'),
'hp':src('Heisenberg and Pauli, Zur Quantendynamik der Wellenfelder','https://doi.org/10.1007/BF01340129','1929 paper and author list','original paper / bibliographic record'),
'schreq':src('Schrödinger, On the Relation of Heisenberg-Born-Jordan Quantum Mechanics to Mine','https://strangepaths.com/wp-content/uploads/2008/01/schrodinger1926c.pdf','1926 original paper, title and first page','original paper scan'),
'paulineutrino':src('Pauli letter proposing a neutral particle','https://cds.cern.ch/record/83282','4 December 1930 letter, CERN document record','contemporary letter / archive'),
'fermistat':src('Fermi–Dirac statistics and their independent routes','https://link.springer.com/article/10.1140/epjh/s13129-021-00033-6','Historical analysis of 1926 papers and Pauli correspondence','scholarly historical analysis'),
'fermipaper':src('Fermi, Zur Quantelung des idealen einatomigen Gases','https://doi.org/10.1007/BF01400221','1926 quantum-gas paper, Zeitschrift für Physik 36, 902–912','original paper / publisher metadata'),
'diracpaper':src('Dirac, On the Theory of Quantum Mechanics','https://ethw-images.s3.us-east-va.perf.cloud.ovh.us/ethw/0/06/P2_Proc._R._Soc._Lond._A-1926-Dirac-661-77.pdf','1926 paper, identical-particle symmetry treatment','original paper scan'),
'positron':src('Anderson, The Positive Electron','https://doi.org/10.1103/PhysRev.43.491','1933 experimental paper, positron observations','original paper / publisher record'),
'dirachole':src('Dirac, Quantised Singularities in the Electromagnetic Field','https://www.physics.mcgill.ca/~keshav/551III/dirac1931.pdf','1931 paper, prediction of an antielectron','original paper / publisher record'),
'andersondirac':src('Carl Anderson Nobel lecture','https://www.nobelprize.org/uploads/2018/06/anderson-lecture.pdf','Experimental positive-electron account and theoretical context','participant lecture'),
'fermiyang':src('Fermi and Yang, Are Mesons Elementary Particles?','https://doi.org/10.1103/PhysRev.76.1739','1949 article byline and nucleon–antinucleon model','original paper / publisher record'),
'yangmills':src('Yang and Mills, Conservation of Isotopic Spin and Isotopic Gauge Invariance','https://journals.aps.org/pr/abstract/10.1103/PhysRev.96.191','1954 byline and references 1, 6, 9 and 10','original paper / publisher record'),
'leeyang':src('Lee and Yang, Question of Parity Conservation in Weak Interactions','https://doi.org/10.1103/PhysRev.104.254','1956 proposal and byline','original paper / publisher record'),
'wu':src('Wu et al., Experimental Test of Parity Conservation in Beta Decay','https://journals.aps.org/pr/pdf/10.1103/PhysRev.105.1413','1957 opening, authors and citation to Lee and Yang','original paper scan'),
'goldstone':src('Goldstone, Salam and Weinberg, Broken Symmetries','https://journals.aps.org/pr/abstract/10.1103/PhysRev.127.965','1962 byline and theorem','original paper / publisher record'),
'eb':src('Englert and Brout, Broken Symmetry and the Mass of Gauge Vector Mesons','https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.13.321','1964 byline and references 4–5 (Nambu), 7 (Goldstone–Salam–Weinberg)','original paper / publisher reference list'),
'higgs':src('Higgs, Broken Symmetries and the Masses of Gauge Bosons','https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.13.508','1964 byline and references to Goldstone','original paper / publisher record'),
'higgs1966':src('Higgs, Spontaneous Symmetry Breakdown without Massless Bosons','https://journals.aps.org/pr/pdf/10.1103/PhysRev.145.1156','1966 discussion explicitly citing Englert and Brout','original paper scan'),
'anderson':src('P. W. Anderson, Plasmons, Gauge Invariance, and Mass','https://journals.aps.org/pr/abstract/10.1103/PhysRev.130.439','1963 abstract explicitly invokes Yang–Mills vector bosons','original paper / publisher record'),
'gell':src('Gell-Mann, A Schematic Model of Baryons and Mesons','https://doi.org/10.1016/S0031-9163(64)92001-3','1964 quark-model article','original paper / publisher metadata'),
'zweig':src('Zweig, An SU(3) Model for Strong Interaction Symmetry','https://cds.cern.ch/record/352337','1964 CERN report, ace model','original report / CERN record'),
'quarkhist':src('Who invented quarks? CERN','https://home.cern/who-invented-quarks/','Separate Gell-Mann paper and Zweig report and their dates','institutional historical summary'),
'gw':src('Gross and Wilczek, Ultraviolet Behavior of Non-Abelian Gauge Theories','https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.30.1343','1973 coauthored paper','original paper / publisher record'),
'politzer':src('Politzer, Reliable Perturbative Results for Strong Interactions?','https://doi.org/10.1103/PhysRevLett.30.1346','1973 independent paper','original paper / publisher metadata'),
'qcdhist':src('Physics Today, 2004 Nobel and asymptotic freedom','https://physicstoday.aip.org/news/physics-nobel-prize-goes-to-gross-politzer-and-wilczek-for-their-discovery-of-asymptotic-freedom','Accounts of the two 25 June 1973 papers','scholarly historical reporting'),
'newtonhalley':src('Newton to Halley, 20 June 1686','https://newtonproject.ox.ac.uk/view/texts/normalized/NATP00325','Letter discusses Hooke, Wren and priority; Newton is one witness','contemporary letter / edited archive'),
'halley1687':src('Newton to Halley, corrections to Principia','https://www.newtonproject.ox.ac.uk/view/texts/diplomatic/NATP00329','13 February 1686/7 letter on printing and corrections','contemporary letter / edited archive'),
'royal':src('Newton Project, introduction to texts','https://www.newtonproject.ox.ac.uk/texts/introduction','1684 Halley–Hooke–Wren discussion and 1686 disagreement','scholarly archive introduction'),
'huygens':src('Newton to Oldenburg, 23 June 1673','https://catalogues.royalsociety.org/calmview/Record.aspx?id=EL%2FN1%2F47&src=CalmView.Catalog','Catalogue describes Newton response to Huygens on optics and motion','archive catalogue'),
'galkepler':src('Galileo archive chronology, 1597','https://galileoteca.museogalileo.it/GTArchivi/QCrono?anno=1597&lang=it','4 August 1597 Galileo letter acknowledges Kepler’s book','museum archive chronology'),
'kepler':src('Newton’s Principia and Kepler’s planetary findings','https://plato.stanford.edu/archives/win2019/entries/newton-principia/','Historical discussion of the Principia and Keplerian rules','scholarly reference'),
}

edges=[]
def add(a,b,typ,label,yr,desc,refs,end=None):
    key=f'{a}-{b}-{typ}-{label}'.lower(); key=re.sub(r'[^a-z0-9]+','-',key).strip('-')
    if any(x['id']==key for x in edges): raise ValueError(key)
    edges.append({'id':key,'source':a,'target':b,'type':typ,'label':label,'year_start':yr,'year_end':end,'description':desc,'evidence':[S[x] for x in refs],'confidence':'documented' if all(S[x]['source_kind'].startswith(('original','contemporary')) for x in refs) else 'documented, scope limited to cited record','read_scope':'; '.join(S[x]['locator'] for x in refs),'chapter_links':[]})

# Coauthorship and article-to-article relations are explicit, not assumed friendships.
for a,b in [('born','heisenberg'),('born','jordan'),('heisenberg','jordan')]:
 add(a,b,'coauthorship','1925–26 matrix mechanics',1925,'They are coauthors of the three-author sequel received in 1925 and published in 1926.',['three'],1926)
add('born','jordan','coauthorship','Born–Jordan paper',1925,'Born and Jordan published the earlier two-author matrix-mechanics paper.',['bj'])
add('heisenberg','pauli','coauthorship','Quantum field theory',1929,'They coauthored a paper on the quantum dynamics of wave fields.',['hp'])
add('fermi','yang','coauthorship','Composite meson model',1949,'They proposed a nucleon–antinucleon composite model for mesons.',['fermiyang'])
add('yang','mills','coauthorship','Isotopic gauge theory',1954,'Their joint paper developed a local isotopic gauge principle.',['yangmills'])
add('lee','yang','coauthorship','Parity proposal',1956,'They jointly examined whether parity conservation held in weak interactions.',['leeyang'])
for a in ('lee','yang'): add(a,'wu','scientific-response','Parity test',1957,'Wu and collaborators tested beta-decay parity and cited the Lee–Yang proposal; this is a theory–experiment link, not an assertion of a private exchange.',['leeyang','wu'])
for a,b in [('goldstone','salam'),('goldstone','weinberg'),('salam','weinberg')]: add(a,b,'coauthorship','Broken symmetries',1962,'They coauthored the 1962 paper proving forms of Goldstone’s conjecture.',['goldstone'])
add('englert','brout','coauthorship','Gauge-boson mass',1964,'They jointly published their gauge-vector-meson mass paper.',['eb'])
for a in ('englert','brout'):
 add(a,'higgs','parallel-work','1964 gauge-mass papers',1964,'Their 1964 papers are separate author groups; this link does not claim an unverified private exchange or specific priority judgment.',['eb','higgs'])
 add(a,'nambu','publication-citation','Nambu’s symmetry work',1964,'The Englert–Brout paper explicitly cites Nambu’s 1960 and Nambu–Jona-Lasinio 1961 papers.',['eb'])
 for b in ('goldstone','salam','weinberg'): add(a,b,'publication-citation','Cited broken-symmetry theorem',1964,'The Englert–Brout paper explicitly refers to the theorem of Goldstone, Salam and Weinberg.',['eb','goldstone'])
add('higgs','goldstone','publication-citation','Goldstone model',1964,'Higgs’s gauge-boson paper explicitly references Goldstone’s model.',['higgs'])
for b in ('englert','brout'): add('higgs',b,'publication-citation','1966 retrospective citation',1966,'Higgs’s later paper explicitly cites Englert and Brout alongside his own earlier work.',['higgs1966'])
for b in ('yang','mills'): add('philip-anderson',b,'publication-citation','Yang–Mills context',1963,'Anderson’s plasmons paper explicitly discusses Yang–Mills vector bosons.',['anderson','yangmills'])
add('gross','wilczek','coauthorship','Asymptotic freedom',1973,'They jointly published one of the 1973 non-Abelian gauge-theory papers.',['gw'])
for b in ('gross','wilczek'): add('politzer',b,'parallel-independent','Asymptotic freedom',1973,'Politzer’s separate paper and the Gross–Wilczek paper appeared in the same issue; the cited historical account identifies independent calculations.',['politzer','gw','qcdhist'])
add('gell-mann','zweig','parallel-work','Quark and ace models',1964,'They put forward separate quark and ace schemes; this does not claim personal collaboration.',['gell','zweig','quarkhist'])
for a in ('yang','mills'):
 for b,ref in [('heisenberg','1 and 9'),('pauli','6 and 9'),('gell-mann','10')]: add(a,b,'publication-citation','1954 references',1954,f'The joint Yang–Mills paper explicitly cites {b.replace("-"," ")} in reference {ref}; citation alone does not establish a private relationship.',['yangmills'])

# Named correspondence records are narrower than claims about individual letters.
for b in ('bohr','born','schrodinger','heisenberg','pauli'): add('dirac',b,'correspondence','Archive correspondence',None,'The Dirac papers catalogue names this scientist among correspondents; individual letters and exact dates were not inspected.',['dirac'])
for b in ('einstein','born','pauli','planck'): add('schrodinger',b,'correspondence','Archive correspondence',None,'The Schrödinger correspondence catalogue names this scientist; individual letters and exact dates were not inspected.',['schr'])
for b in ('einstein','heisenberg','pauli','dirac'): add('bohr',b,'correspondence','Bohr correspondence',None,'The Bohr archive supplement lists this scientist among correspondents; individual letters and their dates were not inspected for this edge.',['bohr'])
add('bohr','pauli','correspondence-record','1922–1956 letters',1922,'A separate archival catalogue specifically identifies Pauli–Bohr correspondence.',['bohrpauli'],1956)
add('planck','einstein','correspondence','Einstein archive',None,'The Einstein collection identifies Planck among correspondents; individual letters and exact dates were not inspected.',['planckein'])
add('born','einstein','correspondence','Born–Einstein correspondence',None,'The Born archive contains scientific and family correspondence, including Einstein.',['bornletters'])
add('einstein','bohr','friendship','Affection in letters',1922,'Their published 1922–23 letters express mutual affection and admiration; the claim is bounded to those letters.',['einbohr'],1923)
add('einstein','bohr','scientific-debate','EPR and Bohr’s reply',1935,'Einstein, Podolsky and Rosen argued about completeness; Bohr replied to that paper.',['epr','bohr1935'])
add('einstein','grossmann','coauthorship','Entwurf theory',1913,'Their joint Entwurf assigns physical and mathematical parts to Einstein and Grossmann.',['entwurf'])
add('einstein','grossmann','friendship','Dissertation dedication',1905,'Einstein’s dissertation dedication identifies Grossmann as a friend; the 1912 letter documents mathematical help.',['grossmann'],1912)
add('minkowski','einstein','teaching','ETH teacher',None,'The ETH archive identifies Minkowski as Einstein’s former teacher; no private dialogue is reconstructed.',['mink'])
add('einstein','schwarzschild','correspondence','1916 gravitation letter',1916,'Einstein’s 9 January letter discusses Schwarzschild’s solution and its presentation; the cited scholarly edition quotes it.',['schwarz'])
add('bose','einstein','publication-facilitation','Translation and submission',1924,'Einstein translated Bose’s paper and arranged its submission, as recorded in the cited postcard and historical study.',['bose'])
add('bose','einstein','scientific-development','Quantum statistics',1924,'Einstein extended Bose’s radiation counting to material gases; the cited source distinguishes their contributions.',['bose'])
add('de-broglie','einstein','intellectual-citation','Matter waves and gases',1925,'The Einstein Papers introduction documents Einstein’s use of de Broglie’s matter-wave ideas in the gas work.',['ein1925'])
add('einstein','schrodinger','scientific-discussion','Gas statistics and wave mechanics',1925,'The scholarly edition discusses Einstein–Schrödinger exchanges about statistics and matter waves, cautiously as partial inspiration.',['ein1925'],1926)
add('rutherford','bohr','scientific-association','Manchester work',1912,'Bohr worked with Rutherford at Manchester; the cited institutional history dates the association.',['bohrruth'])
for b in ('heisenberg','born','jordan'): add('schrodinger',b,'scientific-response','Equivalence of mechanics',1926,'Schrödinger’s paper explicitly compares his wave mechanics with the Heisenberg–Born–Jordan formulation.',['schreq','three'])
add('fermi','dirac','parallel-independent','Quantum statistics',1926,'Fermi and Dirac reached related exclusion-based statistics by distinct routes; the two original publications and historical analysis are cited.',['fermipaper','diracpaper','fermistat'])
add('dirac','carl-anderson','theory-experiment','Positron history',1931,'Dirac’s theory and Anderson’s later positive-electron observations are distinct contributions; the participant lecture discusses their connection.',['dirachole','positron','andersondirac'],1933)

# The brief classical portion keeps sources and priority claims distinct.
add('galileo','kepler','correspondence','1597 book exchange',1597,'The Museo Galileo archive records Galileo’s letter acknowledging Kepler’s book.',['galkepler'])
add('kepler','newton','scientific-development','Planetary motion',1687,'Newton’s Principia treated the astronomical rules associated with Kepler; the cited history discusses their approximate status.',['kepler'])
add('newton','huygens','scientific-debate','1673 scientific response',1673,'The Royal Society catalogue describes Newton responding to Huygens on optical and dynamical questions through Oldenburg.',['huygens'])
add('newton','halley','publication-facilitation','Principia publication',1686,'Newton’s letters discuss corrections and thank Halley for helping move the printing forward.',['newtonhalley','halley1687'],1687)
add('newton','hooke','priority-dispute','Inverse-square priority',1686,'Newton’s letter disputes Hooke’s priority claims; it is Newton’s account and must not be treated as an impartial verdict.',['newtonhalley'])
for a,b in [('halley','hooke'),('halley','wren'),('hooke','wren')]: add(a,b,'scientific-discussion','Orbital dynamics discussion',1684,'The Newton Project introduction records their discussion of orbital dynamics in early 1684.',['royal'])

# The manuscript link map is descriptive and derived from the reviewed plan, not a relationship inference.
plan=json.loads((ROOT/'plan/chapters.json').read_text(encoding='utf8'))
aliases={'de-broglie':'de_broglie','carl-anderson':'carl_anderson','philip-anderson':'philip_anderson','gell-mann':'gell_mann'}
nodes=[]
for i,(pid,name) in enumerate(people):
    group='quantum' if i<31 else ('relativity' if i<34 else 'classical')
    links=['prologue.html'] if group=='classical' and (ROOT/'prologue.html').is_file() else []
    for c in plan['chapters']:
        ids=c.get('scientists',[]); canonical=aliases.get(pid,pid)
        if canonical in ids and c.get('written_manuscript') and (ROOT/c['written_manuscript']).is_file(): links.append(c['written_manuscript'])
    portrait=ROOT/'lives'/f'{pid}.html'
    node={'id':pid,'name':name,'short':name.split()[-1] if pid not in ('carl-anderson','philip-anderson') else ('C. Anderson' if pid=='carl-anderson' else 'P. Anderson'),'group':group,'role':{'quantum':'Quantum core','relativity':'Relativity support','classical':'Brief classical background'}[group],'chapter_links':links[:5]}
    if portrait.is_file(): node['portrait_link']=f'lives/{pid}.html'
    nodes.append(node)
for e in edges:
    a=next(n for n in nodes if n['id']==e['source']); b=next(n for n in nodes if n['id']==e['target'])
    e['chapter_links']=[link for link in a['chapter_links'] if link in b['chapter_links']]
ids={n['id'] for n in nodes}; assert len(ids)==41 and len(edges)==len({e['id'] for e in edges})
assert all(e['source'] in ids and e['target'] in ids and e['evidence'] for e in edges)
degree={i:0 for i in ids}
for e in edges: degree[e['source']]+=1;degree[e['target']]+=1
out={'schema_version':'1.0','scope':'41-name historical index; edges are documented relationship claims, not an exhaustive network','nodes':nodes,'edges':edges,'coverage':{'node_count':len(nodes),'edge_count':len(edges),'unconnected_nodes':[n['id'] for n in nodes if not degree[n['id']]],'group_counts':{g:sum(n['group']==g for n in nodes) for g in ('quantum','relativity','classical')}},'notes':['Correspondence catalogues establish an archival relationship, not its content or an exact date.','Parallel work and publication citations are separate from claims of friendship, private communication or priority.','Node positions and absent edges do not imply social distance or lack of a relationship.','No C49/C50 draft is used as evidence.']}
dest=ROOT/'research/relationship-atlas-verified-edges.json';dest.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(out['coverage'],ensure_ascii=True))
