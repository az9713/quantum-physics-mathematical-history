"""Record the actual C38 freeze and checks; preserve bounded independent-review scope."""
from pathlib import Path
import hashlib,json,fitz
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,x):(ROOT/"research"/n).write_text(json.dumps(x,indent=2,ensure_ascii=False),encoding="utf-8")
html=ROOT/"chapters/ch38.html";h=sha(html)
v=json.loads((ROOT/"research/ch38-validation.json").read_text());assert v["sha256"]==h
r=json.loads((ROOT/"research/ch38-computed-results.json").read_text())
ledger=json.loads((ROOT/"research/ch38-ledger.json").read_text());assert ledger["html_sha256"]==h
details={
"ch38-time.svg":dict(formulas="Exactsin²(0.2t) and0.04t²; Gaussian-testedKt exact integral/(2pi)",parameters="t0..10,600samples; kernel t0.1..50,500log samples",scales="leftlinear probability/weight; rightlogtime"),
"ch38-spectrum.svg":dict(formulas="Selectedchiral allowed pEF0 epsilon sqrt(epsilon²-mu²), normalizedunitarea; explicitGammafactor24",parameters="m1,E04,R.02; leftg0/.25,mu0/.3; rightg.1/.3/.6; declaredgrids",scales="leftlinear; rightlogfactor"),
"ch38-endpoint.svg":dict(formulas="K=sqrt(eps sqrt(eps²-mu²)) onphysicalsupport; branchsqrt(.7eps²+.3max(eps-.35,0)²)",parameters="m1,E04,mu0/.2/.35; E3.2..4.05,700samples",scales="linear"),
"ch38-original-shape.svg":dict(formulas="x^1.6 exp(pi eta)|Gamma(.8+i eta)|² vs4.5x+1.6x²; percentageerror",parameters="gC.6,gamma.8; x.03..10,650samples",scales="linear")
}
figs=r["figures"]
for name,x in figs.items():
 assert sha(ROOT/"figures"/name)==x["sha256"]
 x.update(details[name])
 x["actual_visual_inspection"]="All4desktop figure renders, all4mobileleft/right panels, print source-integral figure and proof/solution pages inspected. Axes/scales/units/captions/glyphs checked; legends above data."
 x["review_scope"]="Author scientific/visual execution plus separately reported bounded independent review; no corpus acceptance"
save("ch38-figure-manifest.json",figs)
code=[dict(path=str(p.relative_to(ROOT)),sha256=sha(p)) for p in sorted((ROOT/"code").glob("ch38*.py"))]
known="18d24e4b491f381fdb4e1ee0369edd44b24666de8638998ef1adc754732deaa1"
mathematics=dict(status="Bounded independent PASS" if h==known else "Pending independent final recheck",reviewer="review_ch26_math",reviewed_html_sha256=known,authority="Actual independent reviewer confirmation in this team chat; root owns review report")
prior={}
f=ROOT/"research/ch38-freeze.json"
if f.exists():
 prior=json.loads(f.read_text())
history=prior.get("history",dict(status="Bounded independent historical PASS" if h==known else "Final independent review pending",reviewer="history_wave3",reviewed_html_sha256=known))
if prior and prior.get("html_sha256")!=h and history.get("status")!="Final independent review pending":
 history=dict(status="Final independent review pending on changed hash",reviewer="history_wave3")
freeze=dict(chapter="C38",status="Frozen selected-scope manuscript with bounded independent reviews; root integration acceptance separate, no complete-corpus claim",html_sha256=h,bytes=html.stat().st_size,numbered_equations=38,substantive_results=len(ledger["results"]),solutions=6,figures=4,math_segments=v["math_segments"],local_links=v["local_links"],print_pages=len(fitz.open(ROOT/"research/ch38-print-check.pdf")),validation=v,mathematics=mathematics,history=history,full_corpus_complete=False,remaining_obligations=15,artifacts={
"ledger_sha256":sha(ROOT/"research/ch38-ledger.json"),
"source_ledger_sha256":sha(ROOT/"research/ch38-source-ledger.json"),
"equation_ledger_sha256":sha(ROOT/"research/ch38-equation-claims.json"),
"remaining_ledger_sha256":sha(ROOT/"research/ch38-remaining-corpus-work.json"),
"figure_manifest_sha256":sha(ROOT/"research/ch38-figure-manifest.json"),
"computed_results_sha256":sha(ROOT/"research/ch38-computed-results.json"),
"coulomb_results_sha256":sha(ROOT/"research/ch38-coulomb-results.json"),
"print_pdf_sha256":sha(ROOT/"research/ch38-print-check.pdf")},
code=code,limits=["Exactfinitecutoff dynamics and controlled finite-time error; golden-rule coefficient is not exactdecay","Subcritical point radial model and exact chargedshell; no arbitrary-chargeprofile universality or thresholduniform scattering theorem","Modern vector/chiral spinors explicitly differ from literal original conventions; unresolved massiveoriginaldictionary retained","1933fullcollectedreprint plus originalfirstleaf; complete originalissue glyphcollation open","Sourceimages actualscopes explicit; no underlying letterreuse assumed","OriginalHulme/KRP/GT/Sargentselectedscopes and uninspected laterpapers preserved","WiderPauli/Fermi contribution and lifedossiers remain separate"])
freeze["artifacts"]["inspection_evidence_sha256"]=sha(ROOT/"research/ch38-inspection-evidence.json")
freeze["review_reports"]={name:sha(ROOT/"reviews"/name) for name in ["ch38-mathematics.md","ch38-history.md"]}
save("ch38-freeze.json",freeze)
print(json.dumps({k:freeze[k] for k in ["html_sha256","bytes","numbered_equations","substantive_results","solutions","figures","math_segments","print_pages","mathematics","history"]},indent=2))
