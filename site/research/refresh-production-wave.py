"""Refresh the root-owned integration definitions from verified review states."""
from pathlib import Path
B=Path(__file__).resolve().parents[1]
p=B/'research/root-sync-production.py';s=p.read_text(encoding='utf-8')
a=s.index("reviewed={");b=s.index("status={",a)
s=s[:a]+"""reviewed={*(f'C{i:02}' for i in range(1,43)),'C45','C47','C48','C49','C50','C51','C52','C56','C57','C58'}
full=set(reviewed)|{'C43','C44','C55','C59','C60'}
pending={
'C43':'full author manuscript; bounded history and selected mathematics reviews recorded, current reader/print gates blocked and original-normalization question unresolved',
'C44':'full author manuscript; bounded history/source pass, whole-chapter mathematics review pending and reader/print blocked',
'C55':'full author manuscript; independent mathematics/history review pending and reader/print blocked; model/source limits recorded',
'C59':'source-bounded author manuscript; independent mathematics/history review underway',
'C60':'full author manuscript; independent mathematics/history review underway and reader/print blocked; original convention questions explicit'
}
active={'C46':'root original-source/proof/reader obligations','C53':'source-limited author draft','C54':'source-limited author draft','C61':'author_ch39_luna','C62':'author_ch45_luna','C63':'author_ch48_terra','C64':'author_ch43_terra','C65':'author_ch44_terra'}
wave={
'C61_author_C57_repairs':'author_ch39_luna',
'Planck_corpus_C01_S01_author':'author_ch40_luna',
'C64_author_C43_C55_C60_repairs':'author_ch43_terra',
'C65_author_C44_repairs':'author_ch44_terra',
'C62_author_C58_repairs':'author_ch45_luna',
'C63_author_C56_C59_repairs':'author_ch48_terra',
'C59_independent_review':'history_ch36_luna',
'C60_independent_review':'history_s02_luna',
'Carl_Anderson_life_de_Broglie_repairs':'life_fermi_luna',
'de_Broglie_history_then_C61_review':'math_ch36_terra',
'C62_independent_review':'math_ch39_ch40_terra',
'C44_independent_mathematics':'math_s02_luna'}
""" + s[b:]
s=s.replace("q['next_independent_starts']=['C43','C44','C46','C53','C54','C55','C56','C57','C58','C07-S01','Jordan life']", "q['next_independent_starts']=['C44','C46','C53','C54','C55','C59','C60','C61','C62','C63','C64','C65','C01-S01','de Broglie life']")
s=s.replace('current_chapter: C35','current_chapter: C61')
s=s.replace('two reviewed mathematical supplements, and eleven reviewed life portraits','three reviewed mathematical supplements, and twelve reviewed life portraits')
s=s.replace('Jordan’s life portrait awaits independent review.', 'De Broglie’s life portrait awaits independent review; Carl David Anderson’s portrait is being researched.')
s=s.replace("('dirac','Paul Dirac')]", "('dirac','Paul Dirac'),('jordan','Pascual Jordan')]")
s=s.replace("'reviewed_full_lives':11","'reviewed_full_lives':12")
s=s.replace('original-paper companion in preparation; independent reviews pending.', 'original-paper companion with bounded independent mathematics/history review; source and model limits are recorded.')
# C56 uses one combined report that explicitly contains both review components.
s=s.replace("if 'math' in r.name or 'recheck' in r.name:math_reports.append", "if 'math' in r.name or 'recheck' in r.name or (cid=='C56' and r.name=='ch56-history.md'):math_reports.append")
p.write_text(s,encoding='utf-8')
print('Updated root-owned production integration definitions.')
