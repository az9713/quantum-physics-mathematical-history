"""Index actual chapter reference notes without inventing bibliographic metadata.

Run from any directory. Source citations remain authored in the chapter files.
This does not classify inspection, resolve missing citations, or certify coverage.
"""
from pathlib import Path
import json
import posixpath
import re
from html import escape
from urllib.parse import urlsplit, urlunsplit
from bs4 import BeautifulSoup

BOOK = Path(__file__).resolve().parents[1]
KINDS = {
    'ch01': {'oct':'Original paper', 'dec':'Original paper', '1901':'Original paper',
             'rk':'Contemporary English publication', 'heat':'Book, English translation',
             'einstein':'Original paper, translation cited', 'ehrenfest':'Historical scholarship',
             'wien':'Original paper, paginated transcription'},
    'ch02': {'einstein':'Original paper', 'translation':'Translation', 'millikan':'Original experimental paper',
             'nomination':'Contemporary document, transcription', 'nomination-mpi':'Archival description',
             'si':'Modern reference standard'},
    'ch03': {'brownian':'Original paper and translation', 'specific':'Original paper',
             'correction':'Original correction', 'perrin':'Retrospective first-person lecture',
             'debye':'Original paper', 'si':'Modern reference standard',
             'perrin-1908a':'Contemporary original paper, bibliographic trail',
             'perrin-1908b':'Contemporary original paper, bibliographic trail',
             'perrin-dabrowski':'Coauthored original paper, bibliographic trail',
             'solovine-letter':'Contemporary letter, facsimile detail'},
    'ch04': {'einstein':'Original publications, translation inspected', 'bibliography':'Scholarly bibliographical register',
             'archive':'Archival catalogue', 'earlier-1916':'Distinct earlier original paper, bibliographic trail'},
    'ch08': {'einstein':'Original paper and translation', 'minkowski':'Original published address and translation',
             'eth':'Institutional historical source', 'si':'Modern reference standard',
             'massenergy':'Distinct original mass–energy paper'},
    'ch05': {**{k:'Original paper' for k in ['rs1','rs2','rs3','royds','gm09','r11','gm13','r19','bateman']},
             'soddy-life':'Archival catalogue', 'rutherford-life':'Institutional historical exhibition',
             'constants':'Modern reference standard', 'gold':'Modern reference data'},
    'ch06': {**{k:'Original paper' for k in ['part1','part2','part3','helium','fowler']},
             'memorial':'Retrospective first-person address', 'constants':'Modern reference standard',
             'transcription':'Later transcription of original papers', 'ionization':'Modern reference data'},
    'ch07': {'sommerfeld':'Original two-part paper', 'wilson':'Original paper, metadata verified',
             'ehrenfest':'Original publications with edition distinctions', 'bohr':'Original memoir, later retypesetting inspected',
             'bks':'Original joint paper', 'slater':'Original note, preview inspected',
             'bothe':'Original experimental publications, abstract inspected',
             'compton-simon':'Original experimental publications, abstract inspected',
             'compton-solvay':'Retrospective first-person conference report'},
    'ch10': {**{k:'Original paper' for k in ['bose','e1','e2','e3']}, 'letters':'Contemporary correspondence, reproductions linked with rights limits', 'life':'Scholarly biographical volume', 'history':'Scholarly historical analysis', 'si':'Modern reference standard'},
    'ch11': {'heisenberg':'Original paper', 'letter':'Contemporary letter, catalogue/facsimile link with reproduction restriction', 'reconstruction':'Scholarly reconstruction', 'dispersion':'Original predecessor publications, metadata/preview inspection', 'sumrule':'Original antecedent papers, metadata/abstract inspection', 'predecessors':'Original predecessor publications and unresolved sequel byline'},
    'ch11-s01': {'may':'Original paper, page images inspected', 'august':'Original competing letters and reply, page images inspected', 'joint':'Original joint paper, metadata verified; full collation open', 'sumrule':'Original antecedent papers, metadata/abstract inspection', 'dirac':'Original subsequent papers, bibliographic trail'},
    'ch13': {**{k:'Original paper, selected source passages inspected' for k in ['i','ii','iii','iv','equivalence']}, 'bibliography':'Scholarly bibliography and publication register', 'archive':'Institutional primary-source collection'},
    'ch09': {**{k:'Original publication; inspection limits in source note' for k in
                  ['a','b','c','thesis','nature','1927','dg-note','dg-full','tr','correspondence','thomson-full','precursors','return']},
             'nye':'Scholarly historical study', 'biography':'Scholarly biography',
             'einstein-edition':'Scholarly documentary edition'},
}

def relocate(href, folder):
    u = urlsplit(href)
    if u.scheme or u.netloc or not u.path:
        return href
    if not u.path:
        return href
    return urlunsplit(('', '', posixpath.normpath(folder + '/' + u.path), u.query, u.fragment))

def build():
    records, sections = [], []
    paths = sorted(p for p in (BOOK/'chapters').glob('ch[0-9][0-9]*.html')
                   if re.fullmatch(r'ch\d{2}(?:-s\d{2})?\.html', p.name))
    paths += [BOOK/item['path'] for item in json.loads((BOOK/'production/reviewed-lives.json').read_text(encoding='utf-8'))['portraits']]
    paths += sorted((BOOK/'bridges').glob('*.html'))
    if (BOOK/'prologue.html').exists():
        paths.append(BOOK/'prologue.html')
    for path in paths:
        relative = path.relative_to(BOOK).as_posix()
        folder = posixpath.dirname(relative) or '.'
        soup = BeautifulSoup(path.read_text(encoding='utf-8'), 'html.parser')
        title = soup.h1.get_text(' ', strip=True) if soup.h1 else path.stem
        items = []
        reference_items = soup.select('ol.references > li[id], li[id^="ref-"]')
        fallback_anchor = None
        if not reference_items:
            # Later manuscripts use ordinary, unnumbered source lists. Preserve
            # their notes without inventing paragraph anchors in author files.
            source_heading = soup.find(['h2', 'h3'], id=lambda x: x in {'sources', 'chapter-references'})
            if source_heading:
                fallback_anchor = source_heading.get('id')
                for sibling in source_heading.next_siblings:
                    if not getattr(sibling, 'name', None):
                        continue
                    if sibling.name in {'h1', 'h2'}:
                        break
                    if sibling.name in {'ol', 'ul'}:
                        reference_items.extend(sibling.find_all('li', recursive=False))
                    elif sibling.name == 'p' and sibling.select('a[href]'):
                        reference_items.append(sibling)
            # C40's source trail is a run of paragraphs, starting at an
            # existing, real reference anchor rather than a source heading.
            if not reference_items:
                first = soup.find('p', id=lambda x: x and x.startswith('ref-'))
                if first:
                    fallback_anchor = first['id']
                    reference_items.append(first)
                    for sibling in first.next_siblings:
                        if not getattr(sibling, 'name', None):
                            continue
                        if sibling.name in {'h1', 'h2'}:
                            break
                        if sibling.name == 'p':
                            if sibling.get_text(' ', strip=True).startswith('Limits and open work'):
                                break
                            reference_items.append(sibling)
            # Bose's companion keeps its original bibliography as explicitly
            # labeled paragraphs in the notation/source section.
            if not reference_items:
                reference_items = [p for p in soup.find_all('p')
                    if p.find('strong') and p.find('strong').get_text(' ', strip=True)
                    in {'Primary source.', 'Referenced context in the original.'}]
                if reference_items:
                    fallback_anchor = 'notation'
        for number, original in enumerate(reference_items, 1):
            original_id = original.get('id')
            target_id = original_id or fallback_anchor
            note_id = original_id or f'unnumbered-source-{number:02}'
            # Work only on the parsed copy. Chapter bytes and their review
            # hashes remain untouched.
            if original.name == 'li':
                li = original
            else:
                li = soup.new_tag('li')
                original.attrs.pop('id', None)
                li.append(original)
            original_id = note_id
            record_id = f'{folder if folder != "." else "frontmatter"}-{path.stem}-{original_id}'
            links = [{'label':a.get_text(' ', strip=True), 'url':relocate(a['href'],folder) if not a['href'].startswith('#') else relative+a['href']}
                     for a in li.select('a[href]')]
            kind = KINDS.get(path.stem, {}).get(original_id.removeprefix('ref-'),
                                              'Documentary or biographical source; type and inspection scope in source note' if folder=='lives' else 'Source type awaiting editorial classification')
            records.append({'id':record_id, 'chapter':path.stem, 'chapter_title':title,
                            'source_type':kind, 'citation_and_source_note':li.get_text(' ', strip=True),
                            'chapter_reference':relative+(f'#{target_id}' if target_id else ''), 'links':links,
                            'inspection_status':'See chapter source notes and bounded independent reviews; not inferred by this index'})
            for a in li.select('a[href]'):
                a['href'] = relocate(a['href'],folder) if not a['href'].startswith('#') else relative+a['href']
            li['id'] = record_id
            label = soup.new_tag('p', attrs={'class':'source-note'})
            label.string = kind + ' · '
            backlink = soup.new_tag('a', href=relative+(f'#{target_id}' if target_id else ''))
            backlink.string = 'Read in chapter' if folder=='chapters' else 'Read in prologue' if path.stem=='prologue' else 'Read in life portrait'
            label.append(backlink)
            li.insert(0, label)
            items.append(str(li))
        if items:
            sections.append(f'<section id="{path.stem}"><h2>{escape(title)}</h2><ol class="references">'
                            + '\n'.join(items) + '</ol></section>')
    catalog = {'status':'Index of authored chapter, prologue and life-portrait reference notes; individual review scopes and book-wide original-publication audit remain explicit',
               'source_of_truth':'Authored chapter reference notes', 'records':records}
    (BOOK/'research'/'primary-publications.json').write_text(
        json.dumps(catalog, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    page = BOOK/'bibliography.html'
    text = page.read_text(encoding='utf-8')
    wrap_style='<style id="bibliography-token-wrap">main code{white-space:normal}main code,main .references{overflow-wrap:anywhere;word-break:normal}</style>'
    if 'id="bibliography-token-wrap"' in text:
        text=re.sub(r'<style id="bibliography-token-wrap">.*?</style>',lambda _:wrap_style,text,count=1,flags=re.S)
    else:
        text=text.replace('</head>',wrap_style+'</head>',1)
    output = '<!-- BEGIN REFERENCE INDEX -->\n'+'\n'.join(sections)+'\n<!-- END REFERENCE INDEX -->'
    text, count = re.subn(r'<!-- BEGIN REFERENCE INDEX -->.*?<!-- END REFERENCE INDEX -->',
                         lambda _:output, text, flags=re.S)
    assert count == 1
    page.write_text(text, encoding='utf-8')
    print(json.dumps({'documents_indexed':len(sections), 'reference_notes_indexed':len(records),
                      'complete_corpus_claimed':False}))

if __name__ == '__main__':
    build()
