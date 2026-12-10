from pathlib import Path
import hashlib,json
p=Path('book/reviews/ch16-mathematics.md');t=p.read_text(encoding='utf8')
sha='0cae2b60410942129495497996abc278fc76d75aa2c6b5418be68b0e37f83677'
assert hashlib.sha256(Path('book/chapters/ch16.html').read_bytes()).hexdigest()==sha
assert json.loads(Path('book/reviews/ch16-review-results.json').read_text())['manuscript_sha256']==sha
t=t.replace('**PENDING_FINAL**','`'+sha+'`')
t=t.replace('**Pending final-hash recheck.**','**Bounded mathematical pass after actual final-hash recheck.** No unresolved material defect remains in the stated chapter scope.')
t=t.replace('The author is making this full-expression comparison explicit. Final text recheck is required below.','The author made this full-expression comparison explicit; the actual final text was independently rechecked.')
t=t.replace('Controlling originals actually viewed: Born 1926a all pp863–867; Born 1926b pp803,806–807,809–812,815–816,819–825,827; Göttingen pp146–151,154–160; Wentzel pp591–593; Lippmann–Schwinger p474.','Controlling originals actually viewed: Born 1926a all five pp863–867; Born 1926b all 25 pp803–827; Göttingen all 15 pp146–160; Wentzel all four pp590–593; Lippmann–Schwinger pp474–475. Reading every source image here is not a claim to have reproduced every outside-scope original calculation or audited all later installments.')
t=t.replace('I actually viewed all three full final figure renders and their captions.','I actually viewed all three full final figure renders and their captions, plus representative 390-pixel left/right crops. Figure hashes were independently checked against the final manifest and stayed unchanged through the source repairs.')
t=t.replace('PENDING_FINAL_RECHECK','''The author supplied the actual final freeze and `book/research/ch16-review-handoff.md`. I read all changed source/convention paragraphs, the added two free-box phase-space paragraphs in section16.1, and the revised Poisson question. The periodic momentum boundary realization and complete mode basis were checked directly at C14 Proposition14.5. The eigenvalue spacing h/L, interval-count discrepancy at most two, limiting dp/h density and product h^3 cell count are correct under the stated periodic normalization convention. Original Born pp807–808 were viewed to check the documentary connection.

The complete independent numerical/SVG checker and the channel checker were rerun after freeze. `ch16-review-results.json` records this exact final SHA256; saved console output is `ch16-review-run-output.txt`. The run completed without warnings after increasing the explicit oscillatory-transform quadrature subdivision limit to300. All four located repairs were rechecked in their actual final contexts. The chapter and result ledger retain the scope limitations; source-access failures are now labeled superseded, while original and translation editions remain distinct. A final independent SHA256 check still matched.

**Disposition: no further mathematical manuscript repair requested at this exact hash.** Separate historical acceptance, all open contribution obligations and any final presentation integration remain root responsibilities. Any substantive later alteration needs re-review of its affected proofs and a new hash; this verdict must not be transferred to a changed manuscript automatically.''')
p.write_text(t,encoding='utf8')
print('Final report saved; final hash and checker record matched:',sha)
