from pathlib import Path
import json,re
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[1];B=R/'book';S=R/'site'
base='https://az9713.github.io/quantum-physics-mathematical-history/'
plan=json.loads((B/'plan/chapters.json').read_text(encoding='utf-8'))
rows=['# Quantum Physics: A Mathematical History','',
 '**[Read the live book]('+base+') · [Explore every chapter]('+base+'contents.html) · [Start with Planck]('+base+'chapters/ch01.html)**','',
 '[![Explore the live quantum-physics textbook](assets/book-preview.png)]('+base+')','',
 'An advanced mathematical and documentary textbook following quantum physics from around 1900 onward: the ideas, their derivations, the original publications, and the people who changed the subject.','',
 '**Work in progress.** All 72 main chapter drafts exist. The saved bounded review checkpoint is **66/72**; Chapters **43, 44, 46, 55, 60 and 61** remain pending. There are 23 supplementary manuscripts and 34 life portraits. These counts do not certify exhaustive source coverage, human peer review, formal verification or a completed book.','',
 '## Choose a reading route','',
 '| Explore | Live rendered pages |','| --- | --- |']
links=[
 ('Read the physics','Complete contents, with all chapters and supplements','contents.html'),
 ('Begin at the beginning','Chapter 1: Planck','chapters/ch01.html'),
 ('Read it as history','Chronological documentary narrative','historical-narrative.html'),
 ('Meet the scientists','Life stories, friendships, war and exile','history.html'),
 ('See the historical record','Portraits, families, conferences and Nobel occasions','illustrated-history.html'),
 ('Follow the relationships','Source-annotated scientist relationship atlas','scientist-relationships.html'),
 ('Look at the documents','Archival letters, notebooks and original records','archive-gallery.html'),
 ('Trace the mathematics','Chapter plan and mathematical dependency explorer','plan.html'),
 ('Find the original publications','Source bibliography with inspection limits','bibliography.html'),
 ('Inspect unfinished work','Whole-book completion audit and searchable evidence','incomplete-work.html'),
 ('Understand the edition','Publication scope, provenance and source-material policy','publication-notes.html')]
rows.extend('| '+a+' | ['+b+']('+base+c+') |' for a,b,c in links)
rows.extend(['',
 'The links above open **rendered GitHub Pages readers**, not raw HTML source. Click the preview image to open the live book.','',
 '[![Explore portraits, families and historical occasions](assets/historical-gallery-preview.png)]('+base+'illustrated-history.html)','',
 '## What is inside','',
 '- Research-level mathematical arguments, explicit assumptions and worked solutions.',
 '- Quantum foundations, atoms, quantum statistics, many-body physics, relativistic fields and particle physics.',
 '- Documentary history and 34 individual life portraits, with source-backed relationships and evidence limits.',
 '- Scientific figures, executable calculations, source/version notes and a transparent unfinished-work register.',
 '- Bundled mathematical typesetting, responsive readers, chapter navigation and print styles.','',
 'The core roster contains 31 quantum scientists. Minkowski, Grossmann and Schwarzschild supply relativity support; seven classical predecessors receive brief historical context.','',
 '## All 72 main chapters','',
 'Use the [searchable contents page]('+base+'contents.html) for the simplest route. Every chapter below opens its live HTML reader.',''])
current=None
for c in plan['chapters']:
 if c['part']!=current:
  if current is not None:rows.extend(['','</details>',''])
  current=c['part'];part=plan['parts'].get(current,'Chapters')
  rows.extend(['<details>','<summary>Part '+str(current)+' · '+str(part)+'</summary>',''])
 rows.append('- **'+c['id']+'** — ['+c['title']+']('+base+f'chapters/ch{c["number"]:02}.html)')
if current is not None:rows.extend(['','</details>',''])
rows.extend(['## Supplements and proof companions','',
 '<details>','<summary>Browse all 23 supplementary chapters</summary>',''])
for p in sorted((S/'chapters').glob('ch*-s*.html')):
 if not re.fullmatch(r'ch\d{2}-s\d{2}\.html',p.name):continue
 d=BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser')
 rows.append('- ['+d.find('h1').get_text(' ',strip=True)+']('+base+'chapters/'+p.name+')')
rows.extend(['','</details>','',
 '- [Mathematical bridge catalogue]('+base+'contents.html#entries)',
 '- [Massive scalar forest proof]('+base+'bridges/b12-forest-proof.html)',
 '- [Chapter 61: causal Ward identities and renormalization proof notes]('+base+'bridges/ch61-causal-proof.html)','',
 '## Read locally','',
 'Clone the repository and serve only the public reader directory:','',
 '    git clone https://github.com/az9713/quantum-physics-mathematical-history.git',
 '    cd quantum-physics-mathematical-history',
 '    python -m http.server 8000 --directory site','',
 'Then open http://localhost:8000/. No build step or account is needed to read the committed edition.','',
 '## Publication and evidence','',
 'GitHub Actions checks the public artifact and deploys the committed site/ directory to GitHub Pages. The authoring/research workspace, bulk source-paper downloads, browser profiles and private session material are not included. Original papers remain cited through publisher, institutional and archival links.','',
 '- [Public-edition notes]('+base+'publication-notes.html)',
 '- [Public file manifest]('+base+'publication-manifest.json)',
 '- [Unfinished-work report]('+base+'incomplete-work.html)',
 '- [Publication workflow](.github/workflows/pages.yml)',
 '- [Asset attribution and rights notes](ATTRIBUTIONS.md)','',
 '### Publication verification records','',
 '- [Anonymous live-page and served-byte checks](release/live-publication.json)',
 '- [Live desktop/mobile reader checks](release/live-reader-validation.json)',
 '- [Mathematical content and figure preservation](release/source-preservation.json)','',
 'A successful deployment checks publication, not mathematical completeness. Existing bounded scientific and historical reviews retain their stated scope. No blanket open license is asserted for third-party material.',''])
(R/'README.md').write_text('\n'.join(rows),encoding='utf-8')
print('Built README with live Pages links to all 72 chapters and 23 supplements.')
