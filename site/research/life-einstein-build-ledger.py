"""Build research metadata only; manuscript prose is authored directly in HTML."""
import json
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'research'
soup = BeautifulSoup((ROOT / 'lives/einstein.html').read_text(encoding='utf-8'), 'html.parser')
records = [
('1879-03-14','Birth in Ulm to Hermann and Pauline Koch Einstein.','s-aip-timeline','1879 entry','institutional chronology','No childhood psychology inferred.'),
('1881','Maja born in Munich.','s-aip-timeline','1881 entry','institutional chronology','Name Maria/Maja distinguished.'),
('1880s–1894','Family electrical enterprise and migration to Italy.','s-electrical','final panel','institutional history','No reconstructed household budget.'),
('childhood, recalled later','Compass and geometry remembered as formative.','s-chronology','printed 176–177, PDF 2–3','retrospective statements in scholarly chronology','Not contemporaneously recorded epiphany.'),
('1896-03-31','Aarau musical examination praised Beethoven performance.','s-music-child','final panel; Staatsarchiv Aargau','description of contemporary school record','Image uncollated; birthday error excluded.'),
('1895–1896','Aarau schooling and Winteler household.','s-swiss','opening paragraphs','later history','Family network distinguished from imagined mental states.'),
('1896–1901','Stateless after renunciation, then Swiss citizen.','s-swiss','citizenship paragraph','later history','Legal status distinguished from residence.'),
('1896–1900','Polytechnic study, Grossmann notebooks, reprimand and diploma.','s-eth-student','main text and linked records','archive history','Linked images not visually collated.'),
('1896 onwards','Marić sole woman in physics cohort and later principal domestic work.','s-eth-namesake','education section','retrospective institutional assessment','Not a time diary or hidden coauthorship proof.'),
('1900–1902','Temporary teaching and unsuccessful assistantship applications.','s-eth-patent','first paragraphs','archive history','No total intellectual isolation inferred.'),
('1902-06','Patent-office appointment and starting work.','s-chronology','printed 182, PDF 8','scholarly chronology','16 June appointment, 23 June start; ETH summary gives 19 June selection.'),
('1902–1909','Technical expert class III assessing patentability.','s-ipi','opening paragraphs','institutional employment history','Specific likely inventions omitted.'),
('Bern years','Olympia Academy with Habicht and Solovine.','s-aip-bern','Bern group paragraph','historical exhibition','Exact starting date not asserted.'),
('1905-05-18 or 25','Humorous greeting to Habicht.','s-habicht','opening excerpt; ETH Hs 1457:20','contemporary letter with edited dating','Full handwriting not read; dating ambiguity retained.'),
('1905','Besso acknowledged for suggestions.','s-relativity','original printed 921','contemporary publication','No specific unrecorded mathematical contribution assigned.'),
('1902–1910','Lieserl, marriage, and sons.','s-aip-timeline','1903 entry and sons dates','institutional chronology','Lieserl ultimate fate unresolved; adoption conjecture excluded.'),
('1901','Shared relative-motion aspiration and disputed scientific participation.','s-maric-evidence','printed 50–52','scholarly analysis of correspondence','Vague plural expression does not establish 1905 coauthorship.'),
('1932–1933','Eduard clinic admissions and historical schizophrenia diagnosis.','s-eduard','biographical paragraphs','archive secondary account','No independent diagnosis; patient file unavailable.'),
('1936-04-21','Marić seeks Jung advice and reports financial limitation.','s-eduard','letter Hs 1056:4368','contemporary letter in transcription','Autograph uncollated; treatment outcomes not inferred.'),
('1926; corrected 2021','Eduard poem predates illness.','s-eduard','Wolff correction citing 11 August 1927 letter','archival correction','Not testimony about hospitalization.'),
('1938–1947','Hans Albert migration, USDA and California appointments.','s-hans','collection biography','repository description','Independent sediment research career; notebooks unread.'),
('1909–1912','Zurich appointment, Prague offer, ETH return.','s-eth-professor','main text; AIP chronology 1911–12','institutional histories','Nominal Swiss-franc salaries, no purchasing-power conversion.'),
('1912–1914','Grossmann gravitation collaboration and Berlin recruitment.','s-berlin-offer','Beck pp. 105–110; AIP early4','archive edition and exhibition','Special and general relativity distinguished.'),
('1912-04-30','Einstein expresses love for Elsa.','s-conditions','CPAE 5 document 389 quoted by catalogue','contemporary letter via later transcription','Einstein hostile descriptions of Marić not treated as objective fact.'),
('1914-07','Unequal proposed household conditions and separation.','s-conditions','Details transcription','contemporary manuscript via catalogue','Image uncollated; catalogue psychology excluded.'),
('1915','Hans Albert letters discuss music, science, geometry, and visits.','s-son-letters','25 January, undated, 4 November [1915?], 23 December','contemporary letter excerpts','Uncertain November dating and achievement identification retained.'),
('1919','Divorce settlement anticipates possible Nobel money; Elsa marriage.','s-conditions','settlement paragraph; AIP early4','catalogue narrative and institutional history','Not admission of scientific coauthorship.'),
('1919-11','Eclipse news increases public prominence.','s-fame','main paragraph','historical exhibition','Not first scientific recognition.'),
('1922-11; 1923-01','Nobel notification and affectionate Bohr exchange.','s-nobel-history','CPAE 13 documents 386/421; 8 073/89 896','contemporary edited letters','Text inspected, images uncollated; unification claim not established solution.'),
('1923-07-11','Gothenburg relativity lecture.','s-nobel-lecture','heading and note 1','published lecture transcription','Distinct from 1921 prize and 1922 award.'),
('1929–1934','Caputh boat gift, pleasure, confiscation, sale.','s-boat','Elsa August 1929; thanks 21 March; sale narrative','letter excerpts and later history','No autograph reading or psychological metaphor.'),
('c. 1930; interview 2004','Irene Stern/Salinger sailing friendship.','s-irene','opening interview and photograph caption','retrospective testimony and museum description','No image visual verification claimed.'),
('1914 onwards','Counter-appeal, Weimar and international cooperation.','s-public1','war and Weimar paragraphs','historical exhibition','No publication date assigned to initial counter-appeal.'),
('1922–1923','Racist diary passages.','s-diary','Rosenkranz essay examples','editor quoting contemporary diary','Interpretation attributed; full diary unread.'),
('1949-05','Socialist essay and warning about bureaucracy.','s-socialism','concluding paragraphs and first-issue record','contemporary essay in reprint','Political argument, not physical theorem.'),
('1933-03-28','Resignation from Prussian Academy.','s-resignation','dated item; 7 April acknowledgement','contemporary document description/transcription','Contradicts modern claim of 1934 expulsion.'),
('1933-04-06','Planck letter combines protest and friendship.','s-planck-letter','6 April transcription','contemporary letter in later edition','Surrounding chronology errors excluded; autograph uncollated.'),
('1933-10 onwards','IAS settlement and refugee assistance.','s-refuge','printed 18–25; AIP public3','institutional archive-based history','IAS separate from university; recruitment limits retained.'),
('1936–1951','Elsa death, Dukas/Margot household, Maja residence and death.','s-princeton-house','112 Mercer Street and Family sections','local museum narrative','AMNH compressed Maja chronology not adopted.'),
('1928 onwards','Dukas secretarial, archival and literary-estate work.','s-dukas','biographical and acquisition notes','repository finding aid','Not proof of each listed letter content.'),
('1939-08-02','Roosevelt warning, delivered 11 October.','s-roosevelt','NARA 16608874 description','primary-document repository record','Signature distinguished from bomb design and later program.'),
('1947-11-29','Emergency Committee control and public-education letter.','s-committee','NARA 7873451','primary-document catalogue record','Enclosure not independently read.'),
('1946-01','Published opposition to racism and exploitation.','s-race-essay','Pageant 1(12), 36–37, Sigma Xi transcription','contemporary published essay','Original layout uncollated.'),
('1946-05-03','Lincoln University degree and lecture.','s-lincoln','dated exhibition item','institutional event description','No uncollated speech quotation.'),
('1953-05-16','Frauenglass resistance advice and loss of job.','s-refuge','printed 14–15','archive-based history quoting letters','Teacher employment cost retained.'),
('1952-11','Israeli presidency offer and refusal.','s-presidency','17 November offer and refusal transcription','contemporary correspondence in reprint','Stated reasons not replaced with guessed motives.'),
('1955-03-21','Besso condolence, marriage self-assessment.','s-besso','no. 215, pp. 537–539','contemporary condolence with retrospective content','Recipients son/sister, not widow; reflection on time not proof grief unreal.'),
('1955-04-11','Agreement to Russell statement.','s-russell','Box 5.15, document 049705','contemporary letter transcription','9 July release and 1957 Pugwash posthumous.'),
('1955-04-18','Death in Princeton.','s-aip-timeline','1955 entry','institutional chronology','No invented last words or deathbed scene.'),
('2026-12','Digital papers redirect to new Portal.','s-access','Caltech and publisher pages','direct access observation','Access may change; unavailable scans not assumed read.')]
events = [dict(id=f'LE{i:02d}', date=d, claim=c, source_id=s, source_location=l,
               evidence_type=e, limits=n, independent_history_review='pending')
          for i, (d,c,s,l,e,n) in enumerate(records, 1)]
relations = [
('Pauline and Hermann','parents','s-childhood'),('Maja','sister, later household','s-princeton-house'),
('Winteler family','school hosts and kinship network','s-swiss'),('Marcel Grossmann','classmate, recommendation, collaborator','s-eth-student'),
('Mileva Marić','student companion, first wife, principal daily childcare','s-eduard'),('Michele Besso','musical friend, engineer, interlocutor','s-besso'),
('Habicht and Solovine','Olympia Academy companions','s-aip-bern'),('Hans Albert','son, independent engineer','s-hans'),
('Eduard','son, poet, medical student, later patient','s-eduard'),('Elsa, Ilse, Margot','second marriage and household','s-amnh-family'),
('Planck','supporter and politically disagreeing friend','s-planck-letter'),('Bohr','affectionate colleague and scientific disputant','s-nobel-history'),
('Irene Stern/Salinger','neighbor and sailing companion','s-irene'),('Helen Dukas','secretary, household, archive','s-dukas'),
('Szilárd and Sachs','nuclear-warning collaborators','s-roosevelt'),('William Frauenglass','teacher seeking support','s-refuge'),
('Russell','anti-nuclear collaborator','s-russell')]
sources = [dict(id=li['id'], description=li.get_text(' ',strip=True),
                urls=[a['href'] for a in li.select('a[href]')]) for li in soup.select('.references > li')]
data = dict(person='Albert Einstein', manuscript='../lives/einstein.html',
            status='full_author_draft_frozen_for_independent_review', access_date='2026-12-08',
            events=events, relationships=[dict(person=p, relationship=t, source_id=r, review='pending') for p,t,r in relations],
            sources=sources, scientific_authority='Scientific proofs remain in their chapters.',
            images='No new image embedded or visually collated.')
(OUT/'life-einstein-events.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('events',len(events),'relationships',len(relations),'references',len(sources))
