"""Record the actual C31 author freeze; independent review remains pending."""
from pathlib import Path
import hashlib,json,fitz
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,d):(ROOT/"research"/n).write_text(json.dumps(d,indent=2),encoding="utf-8")
html=ROOT/"chapters"/"ch31.html"
v=json.loads((ROOT/"research"/"ch31-validation.json").read_text())
assert v["sha256"]==sha(html)
r=json.loads((ROOT/"code"/"ch31-results.json").read_text())
fig=r["figures"]
details={
"ch31-dimer.svg":dict(formulas="Jexact=(sqrt(1+16x²)-1)/2; plot Jexact/(4x²),1-4x² and absoluteerror/16x4bound",parameters="U=1; x=0.001 to0.35,350samples",scales="leftlinear,rightlogerror"),
"ch31-ligand.svg":dict(formulas="Exact low eigenvalues of31.14/15 and31.19 divided by fourthorder31.17/20",parameters="t=0.01 to0.5,150samples;Delta3,Ud8,Up4;HundD0=8,K1",scales="linear"),
"ch31-spinwave.svg":dict(formulas="omega/(4JS)=sqrt(1-((1+cosq)/2)^2);delta=.5mean(1/sqrt(1-gamma²)-1)",parameters="q0..pi,400samples;d1L256..2048,d2L100..800,d3L40..160,midpoints",scales="rightxlog,leftlinear")
}
for name,x in fig.items():
 assert sha(ROOT/"figures"/name)==x["sha256"]
 x.update(details[name])
 x["visual_inspection"]="All three desktop renders, left/right mobile390 views and final SVG geometry inspected; legends above data, axes/units/captions checked"
 x["status"]="Author scientific/visual checks only; independent review pending"
save("ch31-figure-manifest.json",fig)
masters=[]
for p in sorted((ROOT/"sources"/"primary").glob("ch31*.pdf")):
 masters.append(dict(path=str(p.relative_to(ROOT)),sha256=sha(p),bytes=p.stat().st_size,pages=len(fitz.open(p)),reading_limit="See ch31-source-ledger.json; whole issues not all inspected; title reproduction is later partial source"))
save("ch31-source-masters.json",masters)
freeze=dict(chapter="C31",status="Frozen author manuscript for independent mathematical AND historical review; not accepted",
 html_sha256=sha(html),bytes=html.stat().st_size,equations=37,results=15,solutions=6,figures=3,
 math_segments=v["math_segments"],print_pages=len(fitz.open(ROOT/"research"/"ch31-print-check.pdf")),
 validation=v,figure_manifest_sha256=sha(ROOT/"research"/"ch31-figure-manifest.json"),
 ledger_sha256=sha(ROOT/"research"/"ch31-ledger.json"),
 source_ledger_sha256=sha(ROOT/"research"/"ch31-source-ledger.json"),
 remaining_sha256=sha(ROOT/"research"/"ch31-remaining-corpus-work.json"),
 mathematics="pending root routing to different model",history="pending root routing to different model",
 limitations=["Finite graph full-norm bound not uniform thermodynamic theorem","Exact quadratic model not proof of originalspin Neelorder","FiniteRVB theorem not triangularphase determination","1959originalfulltext gap;1973onlytitle/abstractreproduction","Full quantum-core doubleexchange/ferrite/review/latercorpus obligations retained","Authorcode/browser/print are not independent acceptance"])
save("ch31-freeze.json",freeze)
print(json.dumps({k:freeze[k] for k in ["status","html_sha256","bytes","equations","math_segments","print_pages"]},indent=2))
