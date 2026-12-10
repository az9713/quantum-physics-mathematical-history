from pathlib import Path
import hashlib,json,platform,importlib.metadata as im,re
from bs4 import BeautifulSoup
b=Path(__file__).resolve().parents[1];r=b/'research'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
html=b/'chapters/ch28.html'
text=html.read_text(encoding='utf-8');doc=BeautifulSoup(text,'html.parser')
src=json.loads((r/'ch28-sources.json').read_text())
sources={}
for k,v,yr,read,contents in [
 ('h1',38,1926,'411–426, lower 411 obscured by unrelated correction slip','V'),
 ('he',39,1926,'499–508','V–VI'),
 ('wigner',40,1927,'492,497,500 and contents for II only','VI, VIII'),
 ('h2',41,1927,'239–267','IV'),
 ('hl',44,1927,'455–472','V'),
 ('hferro',49,1928,'619–636, p624 faint, p623 and 626 enlarged','VI'),
 ('bloch',61,1930,'206–213 and 218–219','III–IV')]:
    label=f'zeitschrift-fuer-physik-a-atoms-and-nuclei_{yr}_{v}'
    p=b/f'sources/primary/ch28_paper{v}.pdf' if v!=40 else b/'sources/primary/ch17_zphys40_volume.pdf'
    sources[k]=dict(citation=doc.find(id=k).get_text(' ',strip=True),master_url='https://archive.org/details/'+label,local=str(p.relative_to(b)),sha256=sha(p),read=read,contents=contents,master=src.get(str(v)))
sources['bloch']['master']={'path':'reviews/history-review-28-z61.pdf','sha256':sha(b/'reviews/history-review-28-z61.pdf'),'offset':8,'pdfcontents':[3,4]}
p=b/'sources/primary/ch28_hubbard.pdf'
sources['hub']=dict(citation=doc.find(id='hub').get_text(' ',strip=True),master_url='https://www.huy.dev/Hubbard-ProcRSocA-1963.pdf',local=str(p.relative_to(b)),sha256=sha(p),read='238–245')
blocks=[
(1,2,'resonance','H1 1–5','exact oscillator, |lambda| < omega², spectral domain and probe parity'),
(3,6,'secular','H1 6–17','finite time average, isolated cluster bound for v < delta/2, exact two-state dynamics only'),
(7,8,'permutation','H1 18–21','orthogonal assignment compression, alternating sector and basis-independent exclusion converse'),
(9,11,'spin','C19 and C22','postulated antisymmetry, exact normalized products, spin swap and restricted Rayleigh energies'),
(12,13,'direct','He 4, 6, 9, 17–21','fixed orbitals, repulsive positivity, screened example approximate orbitals'),
(14,17,'hydrogen','HL 455–463','trial compression, exact overlap and Coulomb integrals in atomic units'),
(18,19,'two-center-integral','new derivation for HL trial functions','Poisson Green function, bounded decay, exact reduction and numerical values only'),
(20,22,'cycles','H2 1–23, Wigner I 497','cyclic orbit Fourier sectors and repeated labels, finite spectral resolution'),
(23,23,'physical','H2 24–33','normalized determinant and exact single-occupancy compression'),
(24,24,'addition','H2 34–38','orthogonal insertion, corrected cyclic sign and conditional rotor selection'),
(25,28,'dimer','Hu 10 and modern specialization','finite model with U>0, isolated dressed sector and norm bounds'),
(29,33,'graph','H2 30–31 and modern graph proof','spin half, finite graph, exact ladder count and positive-weight connected ferro theorem'),
(34,35,'magnon','Bloch 5–8, 10, 12, 14','one flip only, periodic grid L>=3, Taylor bound, no free many-wave claim'),
(36,39,'historical','HF 1–13','model and exact character traces, simple regular graphs N=2n>=4'),
(40,40,'historical','HF 14–17','uniform fixed-degree asymptotics of exact moments'),
(41,41,'historical','HF 18–19','finite trace before replacing spectral measure'),
(42,45,'historical','HF 19–24','uncontrolled Gaussian substitution, then exact surrogate limit and conditional unique peak'),
(46,48,'historical','HF 25–27 and p631','local tangent, analytic small branch and z=7 inequality only for printed equation'),
(49,49,'historical','HF 634–636','exact ratios in heuristic axial profile, no material sign theorem'),
(50,51,'limits','independent complete graph comparison','exact infinite-range thermodynamic limit along even sizes only')]
eq={f'28.{j}':dict(section=a,origin=o,status=t) for i,k,a,o,t in blocks for j in range(i,k+1)}
assert list(eq)==re.findall(r'\\tag\{(28\.\d+)\}',text)
results=json.loads((r/'ch28-results.json').read_text())
figures=[]
for i,(label,formula,domain) in enumerate([('dimer','28.26,28.28','401 samples 0<=|t|/U<=0.5, dimensionless'),('magnon','28.35','513 samples -pi<=ka<=pi, 16 exact momenta, dimensionless energy/F')]):
    p=b/f'figures/ch28-{label}.svg'
    figures.append(dict(path=str(p.relative_to(b)),sha256=sha(p),equations=formula,domain=domain,code='code/ch28_compute.py',test={k:v for k,v in results.items() if k.startswith(label+' ') and isinstance(v,dict)},visual=f'research/ch28-actual-{i}.png',inspection='PNG and actual browser SVG viewed, axes, legends, endpoints and marker count checked.'))
d=dict(chapter=28,sha256=sha(html),review='Author checks only. Independent history and mathematics reviews separate.',sources=sources,rights='Public scan access does not establish redistribution rights. Local research copies only. No facsimiles embedded.',equations=eq,notation={'energy':'hbar omega or energy units. Hartree and Bohr radius in atomic examples. Ry=half Hartree.','P':'particle slot, spatial or spin swap according to suffix. T swaps orbital names.','sigma':'orbital amplitude overlap, HL S=|sigma|². Bold sigma Pauli matrices.','K':'Coulomb exchange, distinct from crossed residual X.','s_i':'S_i/hbar dimensionless. M=sum, s,m quantum numbers.','J':'bond once, positive AF. Direct -2K if orthogonal. Jhop=Etriplet-Esinglet. HF -2J0, Bloch F=2J1.','u':'1/(kBT) in thermal sections. h field energy, alpha=uh. HF beta=b=uzJ0.','n':'half N in historical and complete graph sections. z degree. L period in 28.9, number of edges in 28.10.'},figures=figures,checks=results,software={k:im.version(k) for k in ['numpy','scipy','sympy','matplotlib','playwright','pymupdf','beautifulsoup4']}|{'python':platform.python_version()},methods='Double precision, absolute tolerance 2e-11 for matrix tests except normalized Abel error. Symbolic character checks exact. Quadrature crosscheck threshold 2e-10, not interval-certified. SVG reverse coordinate tolerance 1e-7.',remaining={'C31':'ligand mechanisms and antiferromagnetic waves, outside the isolated two-site proof','atomic spectra and molecular follow-up':'He 509–518 and other tables, relativistic splittings, HL multielectron and ionic quantitative predictions, H2 nuclear constitutions and empirical line intensities unresolved here','history corpus reconciliation':'Wigner II technical proof, Slater parallel result, broader Weiss, Ising and exchange corpus, archival letters and issue delivery dates not claimed','thermal and many-body follow-up':'Bloch full thermal calculation, short-range lattice critical and low-T theorems, Hubbard many-site correlations, material-specific exchange remain separate','foundations':'nonrelativistic antisymmetry input. No spin-statistics theorem claimed.'})
(r/'ch28-ledger.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
print(len(eq),len(sources),d['sha256'])
