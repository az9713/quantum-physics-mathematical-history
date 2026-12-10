"""Build documentary metadata; Bohr portrait prose is authored directly in HTML."""
import hashlib
import json
from pathlib import Path
from bs4 import BeautifulSoup

ROOT=Path(__file__).resolve().parents[1]
PAGE=ROOT/'lives/bohr.html'
soup=BeautifulSoup(PAGE.read_text(encoding='utf-8'),'html.parser')
sources=[dict(number=i,id=x['id'],citation=x.get_text(' ',strip=True),
    urls=[a['href'] for a in x.select('a[href]')])
    for i,x in enumerate(soup.select('.references > li'),1)]
rows=[
('1885','Birth, parents, and class position','childhood',[1,3],'later scholarly biography and Nobel biography','Biographical Sketch opening family paragraphs; Nobel opening','7 October Copenhagen; Christian physiologist, Ellen Adler; prosperous intellectual household','No causal inference from favorable upbringing to later discovery'),
('childhood','Jenny, Niels, and Harald','childhood',[1,4],'scholarly biographical reconstruction','MacTutor opening family paragraphs','Three siblings and university-connected home','No dialogue or mental state invented'),
('1886–1911','Home and laboratory access','childhood',[2],'institutional historical guide','Bredgade 62 entry, English paragraphs','Family home tied to father’s appointment; physiology laboratory behind house; student experiment','Access explained concretely, not as innate ingenuity'),
('student years / 1909','Surface-tension research and publication','childhood',[2],'institutional history with original-paper identification','Bredgade guide, experimental-work paragraph','Student work on oscillating liquid jets; 1909 journal publication','Guide 1907 prize vs MacTutor 1906 discrepancy; prize year omitted; Nobel biography 1908 publication not followed'),
('1903–1911','Education and teachers','childhood',[3,4],'later biographies','Nobel educational opening; MacTutor university paragraphs','Gammelholm, Copenhagen; masters1909 doctorate1911; Christiansen; Høffding discussions','Nobel commemorative genius wording is analyzed rather than adopted'),
('school and adult years','Harald relationship and football','childhood',[4],'biography quoting acquaintances and correspondence','MacTutor school/brothers paragraphs','Close brothers; both football players; Harald Olympic team','Niels not said to play for Denmark nationally'),
('February–May1911','Father death and thesis dedication','childhood',[4],'biography identifying thesis','MacTutor thesis paragraph','Father died before defense; thesis dedicated to him; classical metals limitations','No loss-caused-quantum-discovery claim'),
('1910–1912','Engagement and marriage','margrethe',[5],'letter-edition account in AIP','AIP Gignac article opening','1910 engagement; letters while in England; August1912 marriage','No imaginary Margrethe response to Bohr’s affectionate letter'),
('England correspondence','Literature and shared plans','margrethe',[5],'primary letter excerpt through edition discussion','Gignac paragraphs surrounding Goethe excerpt','Literature and appeal for shared active life','Excerpt exact date not supplied by AIP page; date not invented; no Goethe reproduction'),
('15January1911','Margrethe’s own report of transcription','margrethe',[6],'contemporary letter in scholarly edition','Formato p41 n7, Margrethe to Sophie Nørlund','Transcription for Niels and discussion of intelligibility with Harald','Not a claim that handwriting establishes authorship of equations'),
('career writing practices','Margrethe in drafts and revision','margrethe',[6],'scholarly manuscript and oral-history study','Formato pp38–43, especially p39','Reading, dictation, manuscript work; evidence from handwriting and later family accounts','Different evidential forms identified; no hidden-coauthor claim'),
('1963 remembering earlier work','Betty Schultz retyping','margrethe',[6],'oral history quoted by later scholarly study','Formato pp1–2 n3, interview17May1963','Repeated revision after manuscript seemed complete','Later recollection, not contemporary labor time sheet'),
('1911–1912','Carlsberg grant, Cambridge, Manchester','england',[4],'biography and dated letters','MacTutor grant/Thomson/Manchester paragraphs','Travel grant; Cambridge arrangement not sustained; Manchester1912','No neat hindsight plan toward1913 trilogy'),
('1958/1961 remembering1911–1912','Rutherford dinner and experimental introduction','england',[7],'retrospective first-person memorial lecture','Bohr pp1083–1085','Dinner1911, subsequent arrangement, Geiger/Makower/Marsden course','Lecture1958 expanded1961, not contemporary journal'),
('June–July1912','Preliminary progress to Harald','england',[8],'contemporary letters excerpted in biography','12June19June13July1912 letters in MacTutor','Enthusiasm and incomplete calculations/manuscript delay','Not every1913 postulate presumed already present'),
('1913','Trilogy issue dates and scope','atom',[9],'original scientific publications','PartI1–25 July; PartII476–502 September; PartIII857–875 November; PartI closing','Atoms,molecules,spectra,nuclei,stability;5April closing vsJulyissue','C06 controls technical interpretation; no modern complete atom projected back'),
('1913','Acknowledgments and incompatible premises','atom',[9],'contemporary papers','PartI1–15 and PartsII/III','Rutherford Planck Einstein Nicholson; conditional mechanics plus quantum restrictions','Does not claim a self-consistent electrodynamic replacement'),
('20March1913','Rutherford letter','atom',[7],'contemporary letter reproduced in later memoir','Bohr1961 pp1090–1092','Spectral praise and objection to transition frequency','Publication communicator distinct from endorsement of assumptions'),
('1914–1916','Seeking chair and return to Manchester','atom',[10,4],'near-contemporary obituary and petition excerpt','Kemmer appointment paragraphs; MacTutor10March1914petition','Manchester then Copenhagen professor1916','Institutional work separate from scientific recognition'),
('1918–1921','Institute approval and opening','institute',[11],'institutional historical account','NBI opening/approval/dedication paragraphs','Approval1918, March1921opening; prior facilities inadequate','Administrative appointment1920 not conflated with1921opening'),
('1921 onward','Family accommodation','institute',[11],'institutional catalogue/history caption','NBI family photograph caption','Niels Margrethe sons in first-floor accommodation','No inference of particular conversation from photograph'),
('institute development','Foundation support','institute',[12],'funder institutional history','Carlsberg architecture article support paragraph','Foundation supported founding and ongoing research','Not presented as complete budget or sole funder'),
('1922','Nobel recognition and lecture','institute',[13],'official award record and primary lecture','1922award; lecture11December1922 opening pp7–8','Atomic structure and radiation recognition; survey within evolving program','Prize does not validate unsuccessful ring/molecular proposals'),
('1932–1962','Honorary residence and conditions','institute',[14],'specialized institutional history','NBI residence entry bequest/selection/upkeep paragraphs','Life occupancy; academy selection; foundation upkeep','Not property gift for Nobel;1932 preferred over conflicting generalNBI1931'),
('1924–1925','BKS hypothesis and experimental correction','conversation',[15,16],'contemporary theory and coauthor letter','BKS statistical conservation proposal; SlaterNature116p278','Exact individual conservation relaxed; coincidence/direction tests contradicted','No inference that all Bohr ideas failed or all later theory follows directly'),
('1927–1928','Como lecture and published paper','conversation',[17],'primary paper opening and footnote','Nature121580–590, opening and note1','September1927lecture, April1928paper; classical language and quantum phenomena','Complementarity not projected unchanged into1913'),
('1922–1923','Einstein regard and congratulations','conversation',[18],'contemporary letters in documentary edition','CPAE13docs386/421,11Nov1922/10Jan1923','Warm language; appreciation and regard','Not proof of quantum-interpretive agreement; no autograph collation'),
('1935','Bohr’s EPR response','conversation',[19],'primary paper abstract','PhysicalReview48p696abstract,15October1935','Contests EPR reality criterion; claims completeness within scope','Author’s argument, not editorial declaration that later debate settled'),
('working practice','Repeated drafts and time demands','conversation',[6],'scholarly archival reconstruction','Formato introduction1–2 and chapter2','Drafting cost time of family, secretary, and colleagues','No medical diagnosis, nor all revisions presumed improvements'),
('later recollection','Casimir on relaxation','family',[20],'retrospective participant testimony','MacTutor Casimir excerpt following complementarity','Crosswords,sport,light discussion','No universal account of every day'),
('family years','Six sons and Tisvilde setting','family',[3,21],'official biography and archive catalogue','Nobel family paragraph; NBA B930catalogue','Six sons; catalogue identifies Casimir,Niels,several sons,Tisvilde1930','No unviewed-image claims or imagined conversation; catalogue age conflict omitted'),
('5July1934','Schultz reports Christian’s death','family',[22],'contemporary typed letter in later published selection','Printed38–39 PDF40–41; signatureBettySchultz','Sailing accident; planned walking holiday; search; travel canceled; familyTisvilde','No later reconstruction, exact dialogue, age18 error, or theory-causing-grief claim'),
('1932–1938','Young Harald’s care and death','family',[23],'museum study of institutional records/family letters','VejleHaraldpage placement,Margrethe1932letter,illness/deathparagraphs','Child required extensive care; Brejning; died1938','Period dehumanizing classifications not adopted; doctor’s mind-reading not treated as fact'),
('1934','Hilde Levi arrival','occupation',[24],'historical account using oral histories and papers','Mähring, APS, arrival paragraph','Doctorate completed; Federation of University Women arranged with Bohr; research with Franck and Hevesy','Levi and organization credited as agents, not passive rescue'),
('Copenhagen work','Levi research and gendered labor','occupation',[24],'oral-history-based scholarly account','APS research and secretary/helper paragraphs','Research plus typing, calls, and serving; later varied career','Opportunity did not remove unequal expectations'),
('1941 / 1957–1962 / 2002','Heisenberg visit and later records','occupation',[25],'archival documentary edition','NBA introduction paragraphs 1–15; cover descriptions','September 1941 visit; unsent drafts later; released 2002','No contemporary transcript claimed; no archive quotations or images reused'),
('1957/1958 recalling 1941','Bohr disputes Jungk/Heisenberg account','occupation',[26],'unsent retrospective draft in assistant’s hand','Document 1, English translation, pp. 1–2','Understood serious German weapons work; distinguishes feasibility knowledge from reaction to race','Bohr’s vivid-memory assertion not proof of exact recollection'),
('1961 contacts','Later greeting and response','occupation',[25],'documentary catalogue and transmitted letter','Cover documents 2–5; introduction birthday discussion','Birthday drafts and Heisenberg response; continuing contact','Contact does not resolve 1941 disagreement or establish secret pact'),
('1943–1945','Escape and weapons consultancy','weapons',[27],'institutional historical profile','Nuclear Museum opening war paragraphs','Sweden, Britain, US; British connection; Los Alamos, Nicholas Baker','No invented escape dialogue, oxygen-mask anecdote, or exact contested dates'),
('1939','Bohr–Wheeler fission paper','weapons',[28],'primary scientific paper abstract','Physical Review 56, 426–450, 1 September 1939, abstract','Joint theoretical mechanism account','Not credited with sole discovery; no technical rederivation claimed'),
('wartime; 1984 recollection','Technical contribution at Los Alamos','weapons',[29],'historian synthesis of wartime documents and later interview','Wellerstein technical discussion and notes 4–8; Bacher, 30 July 1984','Consultation including neutron initiator; laboratory history and colloquium records','No counterfactual indispensability or purely moral role'),
('22 May 1944','Letter to Churchill','weapons',[30],'contemporary letter transcription','Nuclear Museum letter, 22 May 1944','Anglo-American work and international consequences','Concern before public bomb use did not cancel participation'),
('September 1944','Hyde Park policy and suspicions','weapons',[31],'contemporary state policy record','FRUS, Quebec, document 299, paragraphs 1–3, note 2','Secrecy continued; inquiries about Bohr leakage risk','Not proof he actually leaked; 18/19 date discrepancy retained'),
('9 June 1950','Open Letter','open-world',[32],'primary public letter','Opening, self-account, final openness appeal','Reciprocal information and security; international-order argument','Not proof of feasibility or unanimous reception'),
('21/26 June 1950','Diplomatic reception','open-world',[33],'contemporary conversation memorandum and annex','FRUS 1950 I, document 25, pp. 76–79','Initiative without prior consultation; Danish cabinet support; US practical reservations','Speakers distinguished; not all politicians assigned one position'),
('June 1950, reported','Stockholm Appeal position','open-world',[33],'diplomat’s contemporary report','Arneson memorandum, Stockholm paragraph','Ambassador reports Bohr refused to sign','Not direct Bohr letter, nor all peace campaigns equated'),
('1952–1957','CERN Copenhagen theory group','later',[34],'official institutional timeline','CERN closure entry, 1 October 1957','Began 1952; Bohr led until September 1954; Møller succession; staged move to Geneva','No sole CERN founder claim'),
('1957','Atoms for Peace Award','later',[35],'contemporary official remarks','Eisenhower, 24 October 1957; UN selection statement, 13 March','First award presentation and ceremonial values','Honor is not universal ethical verdict'),
('18 November 1962','Death','later',[3],'official Nobel biographical record, later addition','Nobel final death sentence','Died in Copenhagen','No clinical cause or fictional last conversation'),
('1963; 1985','Margrethe interviews and archive gift','later',[36],'archive institutional report and interview catalogue','Annual Report 2005, general remarks; AIP family archives article','1963 interview; deed of gift secured independent archive in 1985','Direct oral history blocked; not claimed fully read'),
('surviving holdings','Family correspondence breadth','later',[37],'archival finding aid','AIP ICOS 3840, scope','Margrethe, Ellen, Jenny, and other relatives represented','Holdings do not establish unread letter contents')
]
events=[dict(id=f'B{i:02d}',date=r[0],claim=r[1],section=r[2],sources=r[3],evidence_type=r[4],exact_locator=r[5],passage_support=r[6],limits=r[7]) for i,r in enumerate(rows,1)]
relations=[
('Christian Bohr and Ellen Adler','parents; laboratory/educational access',[1,2,3,4],['B01','B03','B05','B07']),
('Jenny and Harald Bohr','siblings; Harald correspondent and mathematician',[1,4,8],['B02','B06','B15']),
('Margrethe Nørlund Bohr','partner, writer, reader, manuscript worker, mother, later archival donor',[5,6,23,25,36],['B08','B09','B10','B11','B21','B31','B33','B50']),
('Sophie Nørlund','Margrethe’s mother and letter recipient',[6],['B10']),
('Betty Schultz','secretary, manuscript worker, author of letter to Nishina',[6,22],['B12','B32']),
('Christian Christiansen and Harald Høffding','teacher and family intellectual circle',[3,4],['B05']),
('J. J. Thomson','Cambridge supervisor whose setting did not become sustained apprenticeship',[3,4],['B13']),
('Ernest Rutherford','Manchester mentor, critic, publication communicator, later remembered friend',[7,9,10],['B14','B16','B18','B19']),
('Geiger, Makower, Marsden','radioactivity methods instructors in later recollection',[7],['B14']),
('Kramers and Slater','coauthors of radiation proposal; Slater later records experimental conflict',[15,16],['B25']),
('Albert Einstein','warm contemporary correspondence and substantive disagreement',[18,19],['B27','B28']),
('Hendrik Casimir','colleague, later witness, and summer-house catalogue identification',[20,21],['B30','B31']),
('Six sons, especially Christian and young Harald','family members with distinct lives, plans, and care needs',[3,21,22,23],['B31','B32','B33']),
('Yoshio Nishina','recipient of Schultz’s contemporary report; international network contact',[22],['B32']),
('Hilde Levi, Franck, Hevesy, Federation of University Women','refugee assistance and separately credited scientific work',[24],['B34','B35']),
('Heisenberg and Weizsäcker','former collaborators visiting occupied country; later disagreement',[25,26],['B36','B37','B38']),
('John Wheeler','joint fission theory author',[28],['B40']),
('Aage Bohr and Los Alamos colleagues','technical consultation context; Aage also handwriting in laterdrafts',[25,29],['B36','B41']),
('Churchill, Roosevelt, Danish and US diplomats','political addressees and constrained reception',[30,31,33],['B42','B43','B45','B46']),
('Christian Møller and CERN colleagues','postwar institutional cooperation',[34],['B47'])]
images=[
dict(id='B-image-1941-drafts',record='https://nba-old.nbi.dk/papers/docs/cover.html',identity='Archive describes original draft pages, hands, transcriptions, translations',rights='Archive explicitly requires written permission to publish quotations; no image reuse license established',visual_check='Transcriptions and catalogue only, no facsimile collation',embedded=False,crop=None,alt=None,transcription=None,translation=None),
dict(id='B-image-Nishina-letter',record='https://www.nishina-mf.or.jp/wp/wp-content/uploads/2020/03/OCR_nkz-20.pdf',local_master='book/research/life-bohr-nishina-letters.pdf',identity='Typed Schultz letter5July1934 printed38–39; extraction/signaturechecked',rights='No facsimile reuse license established',visual_check='Text extraction only; no claimedvisualinspection',embedded=False,crop=None,alt=None,transcription=None,translation=None),
dict(id='B-image-Tisvilde',record='https://arkiv.dk/en/vis/6013392',identity='NBAB930 catalogue1930summerhouse',rights='Catalogue access does not grant photo reproduction',visual_check='Catalogue only; age conflict recorded',embedded=False,crop=None,alt=None,transcription=None,translation=None)]
for x in images:
    if 'local_master'in x:
        p=ROOT.parent/x['local_master'];x['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
result=dict(person='Niels Bohr',manuscript='book/lives/bohr.html',
    status='full_author_draft_frozen_for_independent_historical_review',
    scope='Full-life portrait; C06 remains technical authority for1913trilogy',
    source_access_limits=['C05/C06 manuscripts and ledgers consulted; source scope retained',
        'Margrethe oral-history endpoints blocked with HTTP 403; claims rely on identified scholarly publication and letter passages, not unread transcript',
        'Collected Works biographical opening, Nature Slater abstract, and fission abstract inspected through publicly indexed text',
        'Formato 2016 PDF acquired; pp. 1–2 and 38–43 read; transcription quoted in scholarly study, originals not collated',
        'Nobel biography full text acquired and read; includes later additions and date errors not adopted',
        'Nobel 1922 lecture PDF acquired; opening and relevant classical-theory discussion text checked',
        'Nishina 73-page PDF acquired; printed pp. 38–39 read by text extraction; no image collation',
        '1941 archive introduction, draft translation, and cover descriptions read; no verbatim archive quotation or image reuse',
        'No embedded image or falsevisualverificationclaim'],
    sources=sources,life_events=events,
    relationships=[dict(person=x[0],documented_role=x[1],sources=x[2],events=x[3],limit='No intimacy or motive inferred merely from coauthorship or common address')for x in relations],
    document_images=images,
    source_conflicts=['Surface-tension prize 1906/1907 and Nobel biography publication 1908 vs 1909: prize year omitted; specialized site publication 1909 retained',
        'Residence 1931 in general NBI page vs 1932 in specialized entry and foundation account: 1932 retained',
        'Christian catalogue age 18 vs 1916 birth and July 1934 accident: age omitted',
        'Hyde Park 18/19 September 1944 distinguished',
        'Retrospective 1941 draft misdates later escape; manuscript does not adopt that detail'],
    author_checks='book/research/life-bohr-validation.json',
    unresolved=['Different-model historical review pending','Private-document facsimile identity, rights, and visual checks incomplete; image condition does not block text'],
    manuscript_sha256=hashlib.sha256(PAGE.read_bytes()).hexdigest())
(ROOT/'research/life-bohr-plan.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(dict(sources=len(sources),events=len(events),relationships=len(relations),image_leads=len(images))))
