"""Build the Rutherford documentary ledger; manuscript prose is authored in HTML."""
import hashlib
import json
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "lives/rutherford.html"
soup = BeautifulSoup(PAGE.read_text(encoding="utf-8"), "html.parser")
sources = []
for number, item in enumerate(soup.select(".references > li"), 1):
    sources.append({"number": number, "id": item["id"],
        "citation": item.get_text(" ", strip=True),
        "urls": [a["href"] for a in item.select("a[href]")],
        "access": "Text passages or indexed text specified in citation inspected; no image collation claimed"})

# Each locator names the bounded passage used, rather than treating a whole book
# or a catalogue entry as evidence for unspecified personal relationships.
rows = [
("1871", "Birth, parents, fourth of twelve", "family", [1,3], "modern scholarly biography", "DNZB opening paragraphs 1–2; DCB opening and first career paragraph", "Spring Grove, 30 August; parents' occupations and Martha's teaching", "No invented inner life or claim that rural childhood caused discovery"),
("1876–1883", "Family moves and schooling", "family", [1], "modern biography", "DNZB Foxhill/Havelock paragraphs", "Moves tied to James's employment; Martha prepared children for school", "No reconstruction of household scenes"),
("1887–1894", "Scholarships and college activities", "family", [1,2], "institutional historical exhibit and biography", "DNZB Nelson and Canterbury paragraphs; AIP education section", "Scholarship route; rugby, societies, languages, mathematics, Bickerton", "Degree-date disagreement between DCB and DNZB avoided"),
("1894–1895", "Teaching applications and overseas scholarship contingency", "family", [1], "modern biography", "DNZB relieving-teacher and Maclaurin paragraphs", "Unsuccessful permanent applications; initial scholarship nominee did not accept conditions", "No implication that ability alone determined selection"),
("1895", "Prepared researcher enters Cambridge", "family", [3], "scholarly biography", "DCB early magnetic research and Cambridge regulations paragraphs", "Prior experimental work and new research-degree route", "No farmboy-to-discovery myth"),
("1895–1896", "Thomson supervision and X-ray work", "cambridge", [3], "scholarly biography with joint-paper identification", "DCB Cambridge/X-ray paragraphs", "Move from radio waves to gas conduction; joint paper 1896", "Technical results not reconstructed from biography"),
("October 1895", "Thomson household hospitality", "cambridge", [4], "contemporary letters in retrospective lecture", "G. P. Thomson lecture, 3 October letter, Eve p. 15", "Invitations and family introduction", "1965 publication is not the letter's date"),
("21 February 1896", "Ambition linked to marriage prospects", "cambridge", [5], "contemporary letter excerpt in exhibit", "AIP Cambridge section; Eve p. 27", "Rutherford writes that his fortunes concern Mary too", "Statement to correspondent; no proof of every private motive"),
("1898", "McGill recommendation and appointment", "cambridge", [6], "contemporary recommendation quoted in exhibit", "AIP Exploring Radioactivity opening", "Thomson praises ability and prospective research school", "Recommendation distinguished from later fame"),
("1890s–1900", "Mary Newton mother and daughter distinguished", "mary", [1], "modern scholarly biography", "DNZB boarding-house paragraph and marriage paragraph", "Suffrage-active landlady is spouse's mother", "No transfer of mother's activities to daughter"),
("May 1938 recalling 1900", "Loan repayment, saving, marriage", "mary", [7], "retrospective first-person memorandum", "Cohen/Hobbins printed p. 5, May 1938 memorandum", "Mary's sequence of financial prerequisites; 28 June wedding", "Later memory, not contemporaneous financial accounts"),
("1939 / editorial study 2010", "Mary's words used in Eve biography", "mary", [7], "editorial textual comparison", "Cohen/Hobbins p. 5 immediately following memorandum", "Editors identify unattributed wording", "Possible private agreement is not asserted"),
("30 March 1901", "Eileen's birth", "mary", [5], "letter-based historical exhibit", "AIP family section, letter to mother", "Only child born in Montreal", "No unrecorded childbirth scene"),
("1907; 1919", "Household moves", "mary", [5], "historical exhibit", "AIP family section", "Manchester then Cambridge moves", "Mary's domestic work not converted into unrecorded laboratory authorship"),
("1898", "Salary and laboratory funding", "montreal", [8], "institutional museum history", "McGill appointment/building paragraphs", "2500-dollar annual salary; Macdonald's tobacco-derived funding", "Contemporary purchasing-power conversion not attempted"),
("1902–1903", "Rutherford–Soddy collaboration", "montreal", [9], "contemporary scientific papers", "1902 Part I pp. 370–396, Part II 569–585; 1903 pp. 576–591", "Joint authorship, separations and radioactive-change interpretation", "C05 controls and early irregularities retained"),
("McGill years", "Multiple research roles", "montreal", [8,10], "institutional history and scholarly biography", "McGill collaborators list; Rayner-Canhams pp. 30–31", "Barnes, McClung, Brooks, Eve, and visitors; Brooks's specific work", "No assumption every colleague was a close friend"),
("1904–1924 holdings", "Boltwood correspondence survives", "montreal", [11], "archival finding aids", "Yale Series I folders 84–89; APS collection description", "Ernest and Mary letters; APS copies vs Yale originals", "Catalogue used only for holdings, not unread letter contents"),
("1906–1907", "Brooks's employment and marriage constraints", "women", [12], "scholarly biography using correspondence", "DCB Brooks, Barnard and engagements paragraphs", "Marriage pressure, professional defense, broken Davis engagement, later Pitcher marriage", "Not presented as her simple preference to abandon science"),
("Brooks correspondence", "Rutherford's scientific encouragement", "women", [10], "scholarly letter-based reconstruction", "Rayner-Canhams p. 31, letter to Hahn and recoil discussion", "Ability supported and earlier observation acknowledged", "Encouragement did not remove institutional barriers"),
("1907 context", "Mary encouraged Brooks's marriage", "women", [10], "scholarly family-correspondence reconstruction", "Rayner-Canhams p. 31, Pitcher proposal paragraph", "Mary encouraged acceptance", "Prestonia Martin's eugenic argument is not attributed to Mary"),
("6 January 1907", "Move nearer scientific center and unresolved alpha problem", "manchester", [6], "contemporary letter excerpt", "AIP Exploring Radioactivity, Hahn letter; Eve pp. 153–154", "Professional geography and need for new method", "No claim Montreal lacked adequate resources"),
("1908", "Chemistry Nobel and Soddy consideration", "manchester", [13], "scholarly archival committee history", "Jarlskog nomination and 1908 committee discussion", "Award preceded 1911; physics/chemistry classification and sharing considered", "Not a Nobel for the nuclear atom"),
("1909", "Royds and glassmaker credit", "manchester", [14], "contemporary paper", "pp. 282–283 apparatus description", "Collection and helium spectroscopy; Baumbach credited", "Not all credit assigned to laboratory director"),
("1909–1911", "Scattering experiment and nuclear interpretation", "manchester", [15,17], "contemporary papers", "1909 author/communicator lines; 1911 closing pp. 687–688", "Geiger/Marsden authorship; Rutherford communicator; later interpretation", "1911 scattering argument did not determine charge sign"),
("20 March 1913", "Rutherford criticism and support of Bohr", "manchester", [16], "contemporary letter reproduced in later memoir", "Bohr 1961 pp. 1090–1092", "Specific transition-frequency objection and appreciation of spectral result", "Bohr's lecture delivered 1958, elaboration published 1961"),
("First World War", "Anti-submarine apparatus", "war", [18], "peer-reviewed technical history", "Katzir abstract and pp. 141–157", "Rutherford's piezoelectric measuring device distinguished from Langevin sonar", "No invention-of-sonar claim; full PDF fetch failed, abstract inspected"),
("10 August / September 1915", "Moseley death and Rutherford obituary", "war", [19,20], "contemporary obituary excerpt; museum document context", "Nature 96 pp. 33–34 excerpt in NIST; Oxford aftermath/diary entries", "Killed at Gallipoli; criticism of use of scientific manpower", "No claim this alone changed government policy"),
("1919", "Nitrogen inference and Kay credit", "war", [21], "contemporary scientific paper", "pp. 581–587, conclusion and acknowledgment", "Probably hydrogen from nitrogen; Kay's assistance", "Full residual oxygen reaction not established in paper"),
("1919", "Cavendish succession and Chadwick", "cavendish", [22], "institutional historical exhibit", "AIP appointment/duties sections", "Authority negotiated with Thomson retaining rooms; Chadwick joins", "No ceremonial seamless succession invented"),
("1925–1930", "Royal Society presidency", "cavendish", [22], "institutional historical exhibit", "AIP duties paragraph", "Presidency and government advisory burdens", "DNZB's later 1926 start is not followed"),
("1920s–1930s", "Independent Cavendish groups and larger equipment", "cavendish", [22], "institutional history", "Research groups and instrumentation sections", "Aston, Blackett, Kapitza, electronics, radio, Cockcroft/Walton", "Shared address does not establish one unified project"),
("1935 recalling 1920–1932", "Chadwick neutron history", "cavendish", [23], "first-person retrospective scientific lecture", "Nobel lecture pp. 339–343", "Failed searches, Joliot-Curies, proton-electron hypothesis limitation", "1932 original bibliographic route included, not visual collation claimed"),
("later oral history", "Unsuccessful experiments recalled", "cavendish", [24], "oral-history retrospective excerpt", "AIP Chadwick transcript under Life and Work", "Short speculative trials with Rutherford", "Not used to date specific experiments"),
("Cambridge student years", "Townsend companionship", "pleasures", [5], "contemporary letter excerpt", "AIP Cambridge section; Eve pp. 15–16", "Rutherford describes spending time together", "Friendship not inferred merely from colleagues list"),
("11 March 1938 recalling earlier years", "Golf and walking", "pleasures", [7], "retrospective Fowler letter", "Cohen/Hobbins pp. 5–7", "Sunday group and conversation; Mary/Eileen sometimes walked", "Fowler explicitly uncertain about dates"),
("Manchester and Cambridge, later memories", "Tea and domestic labor", "pleasures", [25], "retrospective Andrade and Oliphant accounts", "AIP social-life section, Andrade 124 and Oliphant 52–53", "Different-period tea recollections; Mary providing tea", "Not fused into one contemporaneous scene"),
("1921–1930", "Eileen's marriage, four children, death", "pleasures", [26], "scholarly biographies", "DCB family paragraphs; DNZB Eileen paragraph", "Fowler marriage 1921; death December 1930 after fourth birth", "No clinical diagnosis or invented Eileen voice"),
("1931", "Peerage", "pleasures", [26], "scholarly biographies", "DNZB paragraph following Eileen's death", "Baron Rutherford of Nelson", "No claim honor compensated for bereavement"),
("1933", "AAC presidency and collective organization", "politics", [27], "scholarly institutional history", "Cox origins, appeal, organizing staff paragraphs", "Beveridge, Szilard, Hill, Adams, Simpson roles", "No sole-founder or individual-rescuer claim"),
("3 October 1933", "Royal Albert Hall meeting", "politics", [28], "contemporary press report", "JAMA London report 28 October, pp. 1402–1403", "Rutherford chairs; Einstein speaks; multiple organizations", "Not a verbatim speech transcript"),
("1933 campaign", "Nonpolitical rhetoric and donor constraints", "politics", [29], "later historical lecture", "Kohn printed pp. 12–13 / PDF 15–16", "Caution over criticism of German government and presentation as Jewish relief", "Organization's debates not all assigned as Rutherford's personal beliefs"),
("16 / 24 November 1934", "AAC placements and financial limits", "politics", [30], "contemporary notice of report", "Nature 134 p. 804 indexed full notice", "200 permanent; 325 temporary facilities outside Germany; funding shortfall", "Reported collective totals, not Rutherford's individual rescues"),
("23 October 1934", "Kapitza's enforced absence and lab concerns", "politics", [31], "translated contemporary letter with editorial context", "Physics Uspekhi 40 p. 1250 item 3; introduction p. 1249", "Thanks for attention to laboratory; Milner and Shoenberg named", "Detention is editorial context; no uninspected later sale story"),
("September 1933", "Atomic-power skepticism", "politics", [32], "contemporary newspaper reported speech", "Rotorua Morning Post 13 September p. 5, London 12 September dispatch", "Moonshine assessment of obtaining power", "No impossibility theorem; no adoption of newspaper's speculative atom figures"),
("16–19 October 1937", "Illness and death", "last", [7,33], "contemporary Mary letters; institutional commemoration", "Cohen/Hobbins pp. 3–4; Abbey death date", "Operation, hopes for recovery, death 19 October", "No diagnosis of malpractice or peerage-delayed surgeon myth"),
("25 October 1937", "Abbey interment", "last", [33], "official commemoration record", "Abbey opening and date fields", "Ashes interred near Newton and Kelvin", "Interment not conflated with date of death"),
("undated, after death", "Mary's household and archival work", "last", [34], "primary letter with tentative editorial dating", "Cohen/Hobbins pp. 7–8", "Moving, books/furniture, correspondence extracts", "No exact date supplied from editorial conjecture")
]
events = [dict(id=f"R{i:02d}", date=r[0], claim=r[1], section=r[2], sources=r[3],
    evidence_type=r[4], exact_locator=r[5], passage_support=r[6], limits=r[7])
    for i,r in enumerate(rows,1)]
relationships = [
("James and Martha Rutherford", "parents, practical and educational support", [1,3], ["R01","R02","R11"]),
("Mary Georgina Newton Rutherford", "partner, correspondent, household organizer, memoir author", [5,7,34], ["R08","R10","R11","R12","R14","R36","R46","R48"]),
("Eileen Rutherford Fowler", "daughter; family member with sparsely surviving voice", [5,26], ["R13","R36","R38"]),
("J. J. Thomson and Rose Thomson", "supervision, recommendation, and hospitality", [3,4,6], ["R06","R07","R09","R30"]),
("John Sealy Townsend", "documented companion in Cambridge", [5], ["R35"]),
("Frederick Soddy", "scientific collaborator with joint authorship", [9,13], ["R16","R23"]),
("Harriet Brooks", "researcher encouraged by Rutherford; unequal career conditions", [10,12], ["R17","R19","R20","R21"]),
("Bertram Boltwood", "research correspondent; holdings establish letters", [11], ["R18"]),
("Royds, Baumbach, Geiger, Marsden", "specific experimental and craft contributions", [14,15], ["R24","R25"]),
("Niels Bohr", "mentorship, criticism, later reported friendship", [16], ["R26"]),
("Henry Moseley", "former Manchester researcher mourned in public obituary", [19,20], ["R28"]),
("James Chadwick and Cavendish groups", "collaborators and separately credited researchers", [22,23,24], ["R30","R32","R33","R34"]),
("Ralph Fowler", "son-in-law, physicist, golf companion, later witness", [7,26], ["R36","R38"]),
("Beveridge, Szilard, Hill, Adams, Simpson", "collective refugee-assistance work", [27,28,29,30], ["R40","R41","R42","R43"]),
("Pyotr Kapitza", "colleague separated by state restriction; contemporary practical correspondence", [31], ["R44"])
]
images = [
{"id":"R-image-1913-letter", "record":"https://library.si.edu/es/digital-library/book/letters00ruth", "existing_master":"book/research/ch05-rutherford1913-letters.pdf", "author_preview":"book/research/life-rutherford-1913-letter-preview.png", "identity":"Six-page Smithsonian letter group; first letter dated 1913 per C05 ledger; handwriting not collated in this author session", "rights":"C05 catalogue lead reports Smithsonian/Internet Archive status; author has not independently settled exact page reuse", "visual_check":"Attempted local view returned discarded output due cumulative image-output limit", "embedded":False, "crop":None, "alt":None, "transcription":None, "translation":None},
{"id":"R-image-Mary-letters", "record":"https://fontanus.library.mcgill.ca/article/download/188/212", "local_master":"book/research/life-rutherford-fontanus2010.pdf", "identity":"Printed documentary edition contains letter material", "rights":"2010 journal; no image reuse license established", "visual_check":"Text extraction inspected, no facsimile collation", "embedded":False, "crop":None, "alt":None, "transcription":None, "translation":None},
{"id":"R-image-Moseley-diary", "record":"https://www.hsm.ox.ac.uk/moseleys-x-ray-spectrometer-and-pocket-diary", "identity":"Oxford catalogue identifies mother's pocket diary", "rights":"No reuse rights settled", "visual_check":"Catalogue text only", "embedded":False, "crop":None, "alt":None, "transcription":None, "translation":None}
]
result = {"person":"Ernest Rutherford", "manuscript":"book/lives/rutherford.html",
    "status":"full_author_draft_frozen_for_independent_historical_review",
    "author_checks":"book/research/life-rutherford-validation.json",
    "source_access_limits":["PapersPast/DOI direct opens sometimes failed; indexed excerpts distinguished from full original access", "Katzir full PDF failed; inspected abstract supports bounded technical distinction", "Kapitza PDF download timed out; indexed item 3 and editorial opening inspected", "Chadwick 1935 Nobel PDF downloaded and text pp. 339–343 read; no image collation claimed", "No embedded image or visual-verification claim"],
    "scope":"Full-life human portrait; C05/C06 retain authority for technical derivations",
    "chapter_alignment":["C05 original papers and source ledger consulted", "1911 sign remains undetermined by specified deduction", "Geiger/Marsden author vs Rutherford communicator distinction", "1919 inference bounded; Kay credited", "C06 contemporary 20 March 1913 letter separated from Bohr's 1958/1961 reminiscence"],
    "sources":sources, "life_events":events,
    "relationships":[dict(person=x[0], documented_role=x[1], sources=x[2], events=x[3], limit="No additional intimacy, motive, or belief inferred from shared employment") for x in relationships],
    "document_images":images,
    "unresolved":["Different-model historical review pending", "No independently visually verified reusable private-document image; conditional image request does not block text", "Some source dates conflict: exact degree dates omitted; Royal Society presidency follows 1925–1930 institutional account"],
    "manuscript_sha256":hashlib.sha256(PAGE.read_bytes()).hexdigest()}
for lead in images:
    for key in ("author_preview","local_master","existing_master"):
        path = ROOT.parent / lead.get(key, "missing")
        if path.is_file():
            lead[key+"_sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
(ROOT/"research/life-rutherford-plan.json").write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps({"sources":len(sources),"events":len(events),"relationships":len(relationships),"image_leads":len(images)}))
