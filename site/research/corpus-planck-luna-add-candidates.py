"""Add late interpretive/causality candidates to the Planck worklist.

This is idempotent and only edits the Luna-owned matrix. It stages, validates,
and atomically replaces the CSV; no source log or chapter is touched.
"""
from __future__ import annotations

import csv
import os
import tempfile
from pathlib import Path

MATRIX = Path(__file__).with_name("corpus-planck-luna-matrix.csv")

def row(i, title, year, evidence, relation, relevance, group, status, task):
    return {
        "record_id": i,
        "publication_or_version": title,
        "year": str(year),
        "publication_evidence": evidence,
        "version_or_contribution_relation": relation,
        "quantum_relevance": relevance,
        "provisional_result_group": group,
        "destination": "C01 context or scoped Planck supplement; scope adjudication pending",
        "source_status": status,
        "required_original_source_work": task,
    }

meta = "BBAW *Verzeichnis von Max Plancks sämtlichen Schriften*, PDF pp.12–18 (catalogue; not critical bibliography)"
status = "Catalogue-level discovery only; publication text and versions not inspected; quantum-scope adjudication pending"
task = "Acquire lawful original title page and relevant passages; establish exact publication/lecture/reprint relation, inspect whether quantum mechanics is substantively discussed, and map claims to contemporaneous papers. Do not count as a distinct physical result without evidence."
new = [
    row("P-1929-WELTBILD-BOOK", "Das Weltbild der neuen Physik", 1929,
        f"{meta} p.12: Leipzig, 2nd unchanged edition, 52 pp.; catalogue also lists 1929 periodical manifestation",
        "Popular/synthetic account; later unchanged editions are versions, not new contributions",
        "Potential quantum interpretation/context", "interpretation and physics worldview", status, task),
    row("P-1929-WELTBILD-FF", "Das Weltbild der neuen Physik (Forschungen und Fortschritte manifestation)", 1929,
        f"{meta} p.13: *Forschungen und Fortschritte* 5, pp.210–211",
        "Likely short version/notice related to the book; relation unverified",
        "Potential quantum interpretation/context", "interpretation and physics worldview", status, task),
    row("P-1930-POSITIVISMUS-FF", "Positivismus und reale Außenwelt (short periodical manifestation)", 1930,
        f"{meta} p.14: *Forschungen und Fortschritte* 6, p.448",
        "A short periodical manifestation associated by title with the 12 November 1930 lecture and 1931 pamphlet; text relation unverified",
        "Potential realism/quantum interpretation", "realism and causality", status, task),
    row("P-1931-POSITIVISMUS-LECTURE", "Positivismus und reale Außenwelt: Vortrag, gehalten am 12. November 1930", 1931,
        f"{meta} p.14: Leipzig 1931, 35 pp.; lecture delivered at Harnack-Haus on 12 November 1930",
        "Published lecture/pamphlet; relation to 1930 short manifestation unverified",
        "Potential realism/quantum interpretation", "realism and causality", status, task),
    row("P-1932-CAUSAL-AKADEMIE", "Über den Kausalbegriff in der Physik", 1932,
        f"{meta} p.14: *Sitzungsberichte der Preussischen Akademie der Wissenschaften*, Phys.-math. Kl. 1932, pp.18–19",
        "Short Academy communication; other catalogues disagree on pagination; original issue needed",
        "Potential quantum causality/indeterminism context", "causality and quantum interpretation", status + "; BBAW pagination 18–19 conflicts with secondary BibNet records and a Google Books snippet suggesting 1–2", task),
    row("P-1932-CAUSAL-PPS", "The Concept of Causality", 1932,
        f"{meta} p.14: *Proceedings of the Physical Society* 44 (issue 235/5), pp.529–539; BibNet identifies Guthrie Lecture and 1 September 1932",
        "English lecture publication; relation/translation against German Academy and pamphlet texts uncollated",
        "Potential quantum causality/indeterminism context", "causality and quantum interpretation", status, task),
    row("P-1932-CAUSAL-BOOK", "Der Kausalbegriff in der Physik", 1932,
        f"BBAW catalogue p.15 lists Berlin manifestation; BibNet lists J. A. Barth, Leipzig, 26 pp.; exact edition/title-page reconciliation pending",
        "German pamphlet/collected manifestation; relation to Academy and English text uncollated",
        "Potential quantum causality/indeterminism context", "causality and quantum interpretation", status + "; publisher/place discrepancy requires title-page evidence", task),
    row("P-1932-CAUSAL-FF", "Der Kausalbegriff in der Physik (Forschungen und Fortschritte manifestation)", 1932,
        f"{meta} p.15: *Forschungen und Fortschritte* 8, pp.123–124",
        "Short German manifestation; relation to other 1932 texts unverified",
        "Potential quantum causality/indeterminism context", "causality and quantum interpretation", status, task),
    row("P-1933-CAUSAL-FR", "De la Causalité des phénomènes naturels (Die Kausalität im Naturgeschehen)", 1933,
        f"{meta} p.15: *Scientia*, March 1933, pp.53–62; BBAW labels as German-title equivalent",
        "French-language manifestation/translation; translator and exact source text not established",
        "Potential quantum causality/indeterminism context", "causality and quantum interpretation", status, task),
    row("P-1935-PHYSIK-WELTANSCHAUUNG", "Die Physik im Kampf um die Weltanschauung", 1935,
        f"{meta} p.15: lecture at Harnack-Haus, 6 March 1935; Leipzig 1935, 2nd unchanged edition, 32 pp.; later editions catalogued",
        "Published public lecture; 1937/1939 etc. editions require version checking",
        "Potential quantum interpretation and determinism context", "physics, causality, and worldview", status, task),
    row("P-1935-QUANTITAETS", "Bemerkungen über Quantitätsparameter, Intensitätsparameter und stabiles Gleichgewicht", 1935,
        f"{meta} p.15: *Physica* II, 9, pp.1029–1032",
        "Technical short paper; whether it bears directly on quantum theory is unresolved",
        "Possible physical/statistical foundations; scope unclear", "quantities and equilibrium", status, "Acquire original paper, reconstruct definitions/equations and determine whether it is quantum-relevant or should be screened out; do not infer quantum relevance from title alone."),
    row("P-1936-PHYSICAL-SCIENCE", "Physical Science und Weltanschauung", 1936,
        f"{meta} p.16: *Research and Progress* 2(1), pp.3–8",
        "English-language periodical manifestation plausibly related to the 1935 lecture; title/translation relation unverified",
        "Potential quantum interpretation/context", "physics and worldview", status, task),
    row("P-1938-DETERMINISM", "Determinismus oder Indeterminismus?", 1938,
        f"{meta} p.16: Leipzig 1938, 32 pp.; later 1948 second edition also listed",
        "Lecture/pamphlet; relation to Planck's quantum-mechanical position and 1935/1936 works requires direct comparison",
        "Potential quantum interpretation and indeterminism", "causality and quantum interpretation", status, task),
    row("P-1940-REAL-WORLD", "Naturwissenschaft und reale Außenwelt", 1940,
        "*Die Naturwissenschaften* 28 (1940), pp.778–779; Springer response item identifies a later note as Planck's response, citing this page; exact title/pages corroboration needed from original issue",
        "Brief scientific-worldview intervention; possible quantum-relevant realism, but scope unresolved",
        "Potential realism/quantum interpretation", "realism and quantum interpretation", status, task),
    row("P-1941-EXACT-SCIENCE-LECTURE", "Sinn und Grenzen der exakten Wissenschaft (lecture first delivered November 1941)", 1941,
        f"{meta} p.18 lists 1947 second revised edition and specifies lecture held November 1941; secondary bibliography identifies 1942 journal manifestation",
        "Lecture and later book/article manifestations; first edition and publication chronology need primary title-page/issues",
        "Potential limits-of-science and quantum interpretation", "interpretation and epistemic limits", status, task),
    row("P-1942-EXACT-SCIENCE-NA", "Sinn und Grenzen der exakten Wissenschaft", 1942,
        "*Die Naturwissenschaften* 30 (1942), pp.125–133, supported by an academic bibliography and a catalogued 1942 offprint; BBAW lists later 1947 second revised edition",
        "Journal article/offprint and lecture version; compare against 1947 revised book; no equation-level physical result presumed",
        "Potential limits-of-science and quantum interpretation", "interpretation and epistemic limits", status, task),
    row("P-1946-SCHEINPROBLEME", "Scheinprobleme der Wissenschaft", 1946,
        f"{meta} p.18: lecture delivered Göttingen, 17 June 1946; Leipzig 1947, 31 pp.; later editions listed",
        "Postwar lecture/pamphlet; quantum relevance not yet established",
        "Potential quantum interpretation/context", "interpretation and epistemic limits", status, task),
    row("P-1933-CAUSAL-NATURE", "Die Kausalität in der Natur (expanded Guthrie Lecture)", 1933,
        "A 1933 contemporary review of *Wege zur physikalischen Erkenntnis* lists this exact essay in the collected volume; BBAW records the volume; later collected text labels the essay an expansion of the Guthrie Lecture delivered 17 June 1932. Pages 250–269 appear in a later-version citation and are not assigned to the 1933 edition without collation",
        "Expanded German lecture text, distinct in scope from the shorter 1932 Academy/periodical/pamphlet versions; exact first-publication/edition history not reconciled",
        "Directly discusses the limits of classical causal law in atomic physics; interpretive source, not new quantitative theory", "causality and quantum interpretation", "Collected reprint passage inspected; 1933 first-edition pages, title page, and exact collation against English/German 1932 versions remain unread", "Acquire 1933 first edition and compare the complete passage with the 1932 English Guthrie lecture, German Academy communication, pamphlet, and any periodical texts; establish authorial expansions and exact date/page data."),
    row("P-1936-PHILOSOPHY-TRANSLATION", "The Philosophy of Physics (W. H. Johnston translation)", 1936,
        f"{meta} p.16: London 1936, 118 pp., translated by W. H. Johnston",
        "English translation/collection; contents and mapping to German lecture essays have not been verified",
        "Potential quantum interpretation and causal argument", "physics and worldview; causality", status, "Inspect title page, contents, and relevant translated essays; identify which German originals are included, compare versions and translator interventions, and do not count translation as a distinct result."),
    row("P-1937-WILLENSFREIHEIT", "Vom Wesen der Willensfreiheit", 1937,
        f"{meta} p.16: Leipzig 1937 second edition with additions of a lecture to German Philosophical Society, Leipzig group, 27 November 1936; 34 pp.; first periodical manifestation 1936 is also listed",
        "Philosophical lecture/essay with possible relation to Planck’s defense of strict causality; exact relation to 1923 Kausalgesetz und Willensfreiheit and 1938 Determinismus pamphlet not established",
        "Potential quantum/causal interpretation; scope pending", "causality, determinism, and free will", status, task),
    row("P-1942-EXACT-SCIENCE-BOOK", "Sinn und Grenzen der exakten Wissenschaft (first book edition)", 1942,
        "Original book-cover image transcribed in e-periodica scan: Johann Ambrosius Barth, Leipzig, 1942; lecture held first in November 1941 at Goethe-Saal, Harnack-Haus; 1942 journal/offprint manifestation is separately catalogued",
        "First pamphlet/book edition and journal manifestation; exact line-by-line collation unknown",
        "Quantum theory and action quantum appear as historical examples in the argument; primarily epistemological/interpretive, not a new physical result", "interpretation and epistemic limits", "Title-page evidence viewed in secondary periodical's embedded image; full 1942 original pamphlet not inspected. A public text transcription of a later collected edition was sampled at relevant quantum passages; edition correspondence unverified", "Acquire the complete 1942 pamphlet or issue and inspect all pages; compare with 1942 Naturwissenschaften pages and later revisions; identify the version behind the public collected-text transcription."),
    row("P-1929-AUS-NEUE-PHYSIK-VDI", "Aus der neuen Physik", 1929,
        "*Zeitschrift des Vereines deutscher Ingenieure* 73 (1929), pp.353–355; serial contents index records author M. Planck and page 353",
        "Short article/lecture with same title as a 1929 *Forschungen und Fortschritte* item; relation and overlap unverified",
        "Potential quantum/modern-physics interpretation", "new physics and worldview", status, task),
    row("P-1933-WEGE-COLLECTION", "Wege zur physikalischen Erkenntnis: Reden und Vorträge", 1933,
        "S. Hirzel, Leipzig 1933, IX + 280 pp.; contemporary publisher/reviewer record enumerates included lectures, including quantum-theory history, *Das Weltbild der neuen Physik*, *Positivismus und reale Außenwelt*, and *Die Kausalität in der Natur*. BBAW lists a 1934 second edition; BibNet labels a 1933 edition fourth, a discrepancy that needs title-page evidence",
        "Author's collected lectures; contents are not independent new contributions. Edition numbering and relation to separately published texts require collation",
        "Multiple quantum-relevant historical and interpretive passages", "interpretation, causality, and quantum history", "Contents corroborated by 1933 contemporary book review; book pages not inspected", "Acquire first edition; inspect title page, contents and each quantum-relevant essay; compare against independent first publications, later German editions, and English translations, recording revisions and pagination."),
    row("P-1932-WHERE-SCIENCE-GOING", "Where Is Science Going? (James Murphy translation, with Einstein prologue)", 1932,
        "W. W. Norton, New York, 1932, 221 pp.; title/contents verified through Google Books and a contemporary 1933 AMS review; 1933 Allen & Unwin English edition separately catalogued",
        "English translation/collection, likely related to *Wege zur physikalischen Erkenntnis*; contents include Einstein's prologue and a Murphy introduction, which are not Planck-authored; precise mapping/version relation pending",
        "Potential quantum interpretation, causality, and realism; distinguish Planck text from editorial matter and Einstein's contribution", "interpretation and modern physics", status, "Inspect title page and contents, identify translator's source edition, compare Planck-authored chapters with the German collected volume, and mark Einstein/Murphy-authored material separately."),
    row("P-1933-WHERE-SCIENCE-GOING-UK", "Where Is Science Going? (Allen & Unwin edition)", 1933,
        "Allen & Unwin, London, 1933, 224 pp., translation by James Murphy; BibNet/Utah bibliography and Open Library list a separate UK edition",
        "Separate English-market edition/version of the 1932 Norton translation; no text collation or print-run relation established",
        "Potential quantum interpretation, causality and realism; Einstein prologue and Murphy matter are not Planck-authored", "interpretation and modern physics", status, "Inspect title page and compare with the 1932 Norton edition; record whether changes are only paratext/format or include wording/content; distinguish Einstein and Murphy contributions."),
    row("P-1935-PERSOENLICHE-ERINNERUNGEN", "Persönliche Erinnerungen", 1935,
        f"{meta} p.15: *Verhandlungen der Deutschen Physikalischen Gesellschaft*, 3rd series, vol.16, pp.11–16",
        "Autobiographical reminiscence; possible evidence about quantum-era work, but retrospective recollection must be checked against contemporary papers",
        "Historical source candidate, not a new scientific result", "quantum-history testimony", status, "Inspect the complete original issue and identify any passages about radiation theory/quantum work; compare every claim with dated contemporary sources; do not treat memory as contemporaneous evidence."),
    row("P-1946-PERSOENLICHE-ERINNERUNGEN", "Persönliche Erinnerungen aus alten Zeiten", 1946,
        "*Die Naturwissenschaften* 33(8), pp.230–235 (30 October 1946 according to independent HistCite / later scholarly citation)",
        "Late autobiographical essay; retrospective source potentially bearing on Planck's scientific development; not a new physical result",
        "Historical source candidate, quantum-history relevance pending text inspection", "quantum-history testimony", status, "Inspect the original issue pages and extract any quantum-related recollection; compare against Planck's contemporaneous 1899–1901 papers and 1943/1949 retrospective versions."),
    row("P-1948-ERINNERUNGEN", "Max Planck: Erinnerungen", 1948,
        f"{meta} p.18: Berlin 1948, 287 pp., illustrated, in Alfred Nobel series; BBAW also lists his *Wissenschaftliche Selbstbiographie* in 1948 pamphlet form",
        "Posthumous memoir/collected text with memorial materials; authorship/editorial scope and overlap with separate autobiography need title-page and contents inspection",
        "Historical testimony candidate, not a new scientific result", "quantum-history testimony", status, "Inspect title page, editor/author statement, contents and quantum-relevant passages; compare with manuscript and earlier published autobiography; distinguish Planck's words from editorial additions and memorial material."),
    row("P-1958-VORTRAEGE-REDEN", "Vorträge und Reden: Aus Anlass seines 100. Geburtstages (23. April 1958)", 1958,
        "De Gruyter publisher contents identify a posthumous collected edition and list *Der Kausalbegriff in der Physik* at pp.219–239 plus numerous earlier quantum-relevant lectures and papers across the volumes; distinct from the 1949 *Vorträge und Erinnerungen* edition",
        "Posthumous collected edition/reprint with editorial selection and arrangement; contents are versions, not new Planck results; some items may differ from their original publication texts",
        "Contains relevant interpretive and historical texts; use for version reconciliation only", "collected versions and source genealogy", status, "Use publisher volume contents to identify candidates; acquire title pages and original pages for each relevant item; inspect the editor's source note, compare reprints with originals, and identify any changed titles/texts. Do not treat collected-text pagination as original pagination."),
]

with MATRIX.open(newline="", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    fields = reader.fieldnames
    old = list(reader)
if not fields or len(fields) != 10 or any(set(r) != set(fields) for r in old):
    raise SystemExit("Existing matrix schema/rows are invalid; refusing to write")
known = {r["record_id"] for r in old}
new = [r for r in new if r["record_id"] not in known]
combined = old + new
if len({r["record_id"] for r in combined}) != len(combined):
    raise SystemExit("Duplicate record IDs; refusing to write")

def destination_for(r):
    i = r["record_id"]
    y = int(r["year"])
    g = r["provisional_result_group"].lower()
    title = r["publication_or_version"].lower()
    if y >= 1948 or "reprint" in r["version_or_contribution_relation"].lower() or "translation" in r["version_or_contribution_relation"].lower() or "collected edition" in r["version_or_contribution_relation"].lower():
        return "Source/version genealogy appendix; link to the underlying original-result destination; never count the edition as a new result."
    if 1895 <= y <= 1901:
        return "C01 covers the 1900 October/December and 1901 spectrum/counting core. Earlier radiation/entropy/resonator items are antecedent candidates; extend C01 only where original equations add a distinct step, otherwise cite as source history."
    if 1911 <= y <= 1919 and any(w in g for w in ("quantum", "phase-space", "old quantum", "statistical", "spectrum", "rotor", "gas", "radiation", "oscillator", "molecule")):
        return "Required Planck supplement: reconstruct the 1911–19 revised hypotheses, action/phase-space, statistical dynamics, rotor/spectra and molecular results. C01 is prerequisite; later chapters cover context or other authors, not these Planck derivations."
    if 1923 <= y <= 1927 and any(w in g for w in ("quantum", "statistic", "fluctuation", "light", "phase-space", "gas")):
        return "Required Planck supplement: source-read and derive Planck's 1923–27 fluctuation/statistics/light-quantum contributions. Coordinate with C09/C29/C30 on related wave and Bose–Einstein developments, but those are not substitutes for Planck's original derivations."
    if "causality" in g or "interpretation" in g or "worldview" in g or "realism" in g or "testimony" in g or "retrospective" in g or "epistemic" in g or "new physics" in g:
        return "Planck supplement source/history section, pending primary-text scope screen; use for Planck's interpretation or retrospective testimony, not as a new quantitative result."
    if "late synthesis" in g or "synthesis" in title:
        return "Required Planck supplement source/history section: assess the 1940–41 wave/corpuscle synthesis as Planck's distinct historical proposal; reconstruct technical claims only after all three originals are inspected."
    if "version" in g or "collected" in g:
        return "Source/version genealogy appendix; map to the underlying result only after primary-text collation; no independent result assumed."
    return "Scope-screen against Planck's quantum-relevant corpus; inspect original title page and relevant equations/passages before assigning a chapter or excluding it."

for r in combined:
    r["destination"] = destination_for(r)
if any(set(r) != set(fields) or any(not (r[k] or "").strip() for k in fields) for r in combined):
    raise SystemExit("Missing fields; refusing to write")
fd, tmp_name = tempfile.mkstemp(prefix=MATRIX.stem + ".", suffix=".tmp", dir=MATRIX.parent)
try:
    with os.fdopen(fd, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(combined)
    with open(tmp_name, newline="", encoding="utf-8-sig") as f:
        check = list(csv.DictReader(f))
    if len(check) != len(combined) or len({r["record_id"] for r in check}) != len(check):
        raise SystemExit("Staged matrix count/unique-ID validation failed")
    if any(set(r) != set(fields) or any(not (r[k] or "").strip() for k in fields) for r in check):
        raise SystemExit("Staged matrix field validation failed")
    for r in check:
        if r["record_id"] == "P-1931-POSITIVISM-LECTURE":
            r["source_status"] = "Public scan of the 1931 pamphlet inspected: title/publisher imprint and lecture date transcribed from original title page; opening pages and printed pp.24–30 (quantum measurement, action quantum, causal law/free will) text inspected via searchable facsimile extraction. Not a complete page-image proofread; relations to the 1930 short manifestation and other editions uncollated."
            r["required_original_source_work"] = "Inspect page images throughout the 1931 pamphlet; compare with the 1930 Forschungen und Fortschritte item and any later collected versions; check all physics/history claims against contemporaneous quantum papers."
        if r["record_id"] == "P-1942-EXACT-SCIENCE-NA":
            r["publication_evidence"] = "Die Naturwissenschaften 30, issue 9/10 (November 1942), pp.125–133; exact offprint cover/title visible in a catalogued scan; independently listed in a scholarly bibliography and Planck bibliographies. The 1942 book edition is separate candidate P-1942-EXACT-SCIENCE-BOOK."
            r["source_status"] = "Original journal article is metadata/title-page corroborated, but article pages unread; separate public text transcription from a later collected edition was sampled only and is not treated as the original 1942 text."
        if r["record_id"] == "P-1932-CAUSAL-PPS":
            r["publication_evidence"] = f"{meta} p.14: Proceedings of the Physical Society 44, pp.529–539; BibNet independently identifies vol.44, issue 5, pp.529–539, dated 1 September 1932, and labels it the Guthrie Lecture."
            r["source_status"] = "Bibliographic metadata only; BBAW and BibNet corroborate the English publication; text not acquired or read; relations to other 1932/1933 versions not collated."
        if r["record_id"] == "P-1933-CAUSAL-NATURE":
            r["publication_evidence"] = "A 1933 contemporary review of *Wege zur physikalischen Erkenntnis* lists this exact essay in the collected volume; BBAW records the volume; later collected text labels the essay an expansion of the Guthrie Lecture delivered 17 June 1932. Pages 250–269 appear in a later-version citation and are not assigned to the 1933 edition without collation."
            r["version_or_contribution_relation"] = "Expanded German lecture text, distinct in scope from the shorter 1932 Academy/periodical/pamphlet versions; exact first-publication/edition history not reconciled."
        if r["record_id"] == "P-1933-WEGE-COLLECTION":
            r["publication_evidence"] = "S. Hirzel, Leipzig 1933, IX + 280 pp.; contemporary publisher/reviewer record enumerates included lectures, including quantum-theory history, *Das Weltbild der neuen Physik*, *Positivismus und reale Außenwelt*, and *Die Kausalität in der Natur*. BBAW lists a 1934 second edition; BibNet labels a 1933 edition fourth, a discrepancy that needs title-page evidence."
            r["version_or_contribution_relation"] = "Author's collected lectures; contents are not independent new contributions. Edition numbering and relation to separately published texts require collation."
    with open(tmp_name, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(check)
    os.replace(tmp_name, MATRIX)
finally:
    if os.path.exists(tmp_name):
        os.unlink(tmp_name)
print(f"Added {len(new)} candidate rows; validated {len(combined)} total unique rows, {len(fields)} nonempty columns.")
