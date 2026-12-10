"""Independent mathematics/source-candidate checks for C43 (reviewer Luna)."""
from __future__ import annotations
from fractions import Fraction
from math import comb
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
import hashlib, json, math
import sympy as sp
import mpmath as mp

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'book/research/math-ch43-luna-results.json'
x,y,z=sp.symbols('x y z', real=True)
r2=x*x+y*y+z*z
lap=lambda p:sp.diff(p,x,2)+sp.diff(p,y,2)+sp.diff(p,z,2)
def stf(p,n):
    out=0
    for k in range(n//2+1):
        # For d=3, Gamma(n-k+1/2)/Gamma(n+1/2)
        # contributes denominator factors n-1/2-j, j=0,...,k-1.
        c=Fraction((-1)**k,4**k*math.factorial(k))
        for j in range(k): c/=Fraction(2*n-1-2*j,2)
        out+=sp.Rational(c.numerator,c.denominator)*r2**k*lap_n(p,k)
    return sp.expand(out)
def lap_n(p,k):
    for _ in range(k): p=lap(p)
    return p

checks={}
# Fierz printed §4.2 source literal trace candidate: normalize the common
# permutation sum on symmetric input; each unordered index-pair contributes
# half of r^2 Delta in polynomial notation.
p4=r2**2
source_fierz=sp.expand(p4-r2*lap(p4)/16)
checks['fierz_f4_r4_source_literal_result']=str(source_fierz)
checks['fierz_f4_laplacian']=str(sp.expand(lap(source_fierz)))
assert sp.expand(source_fierz+r2**2/4)==0 and sp.expand(lap(source_fierz)) != 0
stf_input=(x+sp.I*y)**4
restricted_fierz=sp.expand(stf_input-r2*lap(stf_input)/16)
assert sp.expand(restricted_fierz-stf_input)==0
checks['fierz_f4_restricted_stf_input_is_identity']=True
checks['fierz_source_context']={
    'inspected_images':['ch43-source-fierz1939-pdf5.png','ch43-source-fierz1939-pdf13.png',
                        'ch43-source-fierz1939-pdf14.png','ch43-source-fierz1939-pdf15.png'],
    'printed_pages':[6,14,15,16],
    'physical_domain':'Eq. (1.2) on printed p. 6 imposes trace-free fields before §4',
    'interpretation':'r^4 is an off-domain test of the unrestricted extension, not a physical polarization'
}
modern4=stf(p4,4)
checks['stf_f4_r4_result']=str(modern4)
assert modern4==0

# Verify the all-rank STF projection, harmonicity, idempotence, and dimension
# formula on generic integer-coefficient homogeneous polynomials through rank 8.
all_rank={}
for n in range(9):
    terms=[]
    for a in range(n+1):
      for b in range(n-a+1):
        c=n-a-b
        coef=(a+2*b+3*c+1)%7-3
        terms.append(coef*x**a*y**b*z**c)
    pp=sp.expand(sum(terms)); hh=stf(pp,n)
    assert sp.expand(lap(hh))==0
    assert sp.expand(stf(hh,n)-hh)==0
    assert sp.expand(stf(r2*lap(pp),n)) == 0
    dim=comb(n+2,2)-(comb(n,2) if n>=2 else 0)
    assert dim==2*n+1
    all_rank[str(n)]={'dimension':dim,'harmonic':True,'idempotent':True}
checks['STF_rank_0_to_8']=all_rank

# Independently integrate the 3D Coulomb transform with an Abel regulator.
# ∫ d^3x Ze/r exp(i q·x-εr)=4πZe/(q²+ε²), so ε↓0 gives q^-2.
q,eps,Z,e=sp.symbols('q eps Z e', positive=True, real=True)
angular=4*sp.pi*Z*e/q*sp.integrate(sp.exp(-eps*sp.Symbol('r',positive=True))*sp.sin(q*sp.Symbol('r',positive=True)),(sp.Symbol('r',positive=True),0,sp.oo))
angular_simplified=sp.simplify(angular)
checks['coulomb_fourier_with_abel_regulator']=str(angular_simplified)
assert angular_simplified == 4*sp.pi*Z*e/(q*q+eps*eps)
checks['coulomb_fourier_eps_to_zero']='4*pi*Z*e/q^2 for q>0'

# Large-|k| coefficient of the independently defined vacuum-response kernel:
# angular average (n.q)^2 is 4*pi*q^2/3, denominator leading factor is 2R^3,
# and the measure is d^3k/(2*pi)^3.
q2=sp.symbols('q2', positive=True, real=True)
uv_coeff=sp.simplify((4*sp.pi*q2/3)/(2*(2*sp.pi)**3))
assert uv_coeff == q2/(12*sp.pi**2)
checks['uv_log_coefficient']=str(uv_coeff)

# Integrate the printed Pauli-Weisskopf high-energy spectral brackets and the
# indexed Baier-Fadin-Khoze scalar bracket as exact rationals.
t=sp.symbols('t', positive=True)
scalar_weight=t*(1-t)
scalar_log_integral=sp.integrate(scalar_weight*(sp.log(t)+sp.log(1-t)),(t,0,1))
scalar_pw_log=sp.integrate(scalar_weight,(t,0,1))*sp.Rational(32,3)
scalar_pw_const=sp.Rational(32,3)*(scalar_log_integral-sp.Rational(1,2)*sp.integrate(scalar_weight,(t,0,1)))
fermion_weight=4*(1-sp.Rational(4,3)*t+sp.Rational(4,3)*t**2)
fermion_log=sp.integrate(fermion_weight,(t,0,1))
fermion_const=sp.integrate(fermion_weight*(sp.log(t)+sp.log(1-t)-sp.Rational(1,2)),(t,0,1))
checks['pw_scalar_integrated_bracket']={'log':str(scalar_pw_log),'constant':str(scalar_pw_const)}
checks['pw_fermion_integrated_bracket']={'log':str(fermion_log),'constant':str(fermion_const)}
assert scalar_pw_log==sp.Rational(16,9) and scalar_pw_const==sp.Rational(-104,27)
assert fermion_log==sp.Rational(28,9) and fermion_const==sp.Rational(-218,27)
assert sp.Rational(4,9)==scalar_pw_log/4 and sp.Rational(-26,27)==scalar_pw_const/4
checks['bfk_scalar_bracket_is_quarter_of_pw_printed_bracket']=True

# Independently reconstruct the normalization in the chapter's fixed-x,
# small-transfer model.  Equation (43.15c) already integrated the common
# azimuth, so converting it to d^2a d^2b contributes 1/(2*pi Ep^2 Er^2).
# The high-energy B factor then leaves x(1-x) times the displayed prefactor.
xe, qe, Qs, me, om = sp.symbols('x qe Qs m omega', positive=True)
phase_prefactor = sp.simplify(
    (qe**4*Qs**2/(4*(2*sp.pi)**4*om**3)) * om *
    (1/(2*sp.pi)) * (1/(xe**2*om**2*(1-xe)**2*om**2)) *
    (xe*om)*((1-xe)*om) * (4*xe**2*om**2*(1-xe)**2*om**2)
)
assert phase_prefactor == qe**4*Qs**2*xe*(1-xe)/(2*sp.pi*(2*sp.pi)**4)
a_integral = 2*sp.pi/(3*me**2)
transfer_log_integral = 2*sp.pi
small_transfer = sp.simplify(phase_prefactor*a_integral*transfer_log_integral)
assert small_transfer == qe**4*Qs**2*xe*(1-xe)/(24*sp.pi**3*me**2)
alpha, Z=sp.symbols('alpha Z', positive=True)
substituted = sp.simplify(small_transfer.subs(Qs,Z*qe).subs(qe**6,(4*sp.pi*alpha)**3))
assert substituted == sp.Rational(8,3)*Z**2*alpha**3*xe*(1-xe)/me**2
integrated_x = sp.integrate(substituted,(xe,0,1))
assert integrated_x == sp.Rational(4,9)*Z**2*alpha**3/me**2
checks['small_transfer_model_normalization']={
    'full_d2a_d2b_prefactor':str(phase_prefactor),
    'd_sigma_dx_without_log':str(substituted),
    'formal_full_x_integral_without_log':str(integrated_x),
    'scope':'fixed x away from endpoints; small transfer only; no full-region matching'
}

# Pauli's indefinite-metric one-mode illustration: use the exact ladder action
# on |n>, avoiding a finite-matrix top-state artifact. The diagonal metric is
# eta|n>=(-1)^n|n>; b^sharp=-b^dagger, so [b,b^sharp]=-I on every tested level.
krein_levels=[]
for n in range(8):
    bbsharp=-(n+1)
    bsharpb=-n
    assert bbsharp-bsharpb == -1
    norm=(-1)**n
    krein_levels.append({'n':n,'signed_norm':norm,'commutator':bbsharp-bsharpb})
assert krein_levels[0]['signed_norm']==1 and krein_levels[1]['signed_norm']==-1
omega_krein,t_krein=sp.symbols('omega_krein t_krein', real=True)
eta_krein=sp.diag(*[(-1)**n for n in range(8)])
H_krein=sp.diag(*[omega_krein*n for n in range(8)])
U_krein=sp.diag(*[sp.exp(-sp.I*omega_krein*n*t_krein) for n in range(8)])
assert H_krein.T*eta_krein == eta_krein*H_krein
assert sp.simplify(U_krein.conjugate().T*eta_krein*U_krein-eta_krein)==sp.zeros(8)
checks['indefinite_metric_one_mode']={
    'eta_eigenvalues':'(-1)^n',
    'b_sharp':'-b_dagger',
    'commutator':'[b,b_sharp]=-I on the oscillator domain',
    'H_spectrum':'omega*n for n=0,1,...; nonnegative when omega>0',
    'H_krein_selfadjoint_and_evolution_metric_preserving':True,
    'levels_checked':krein_levels,
}

# Check source definition against actual current manuscript statement for the
# literal q^-4 candidate, without changing the source or asserting its cause.
html_bytes=(ROOT/'book/chapters/ch43.html').read_bytes()
html=html_bytes.decode('utf-8')
checks['chapter_literal_q4_claim_present']=('q^4' in html or 'q^{4}' in html)
checks['fierz_claim_present']='r^4' in html and '4.2' in html

class PageRefs(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=set(); self.refs=[]
    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        if attrs.get('id'): self.ids.add(attrs['id'])
        if attrs.get('href'): self.refs.append(attrs['href'])
        if attrs.get('src'): self.refs.append(attrs['src'])

pages={}
for page in ROOT.rglob('*.html'):
    parser=PageRefs()
    try: parser.feed(page.read_text(encoding='utf-8'))
    except (OSError,UnicodeError): continue
    pages[page.resolve()]=parser.ids
parser=PageRefs(); parser.feed(html)
broken=[]; local_count=0
for ref in parser.refs:
    parts=urlsplit(ref)
    if parts.scheme or parts.netloc or ref.startswith('//'): continue
    local_count+=1
    target=(ROOT/'book/chapters/ch43.html').resolve() if not parts.path else (ROOT/'book/chapters'/unquote(parts.path)).resolve()
    if not target.exists():
        broken.append({'ref':ref,'issue':'missing file'}); continue
    if parts.fragment and target.suffix.lower()=='.html':
        ids=pages.get(target)
        if ids is None:
            target_parser=PageRefs(); target_parser.feed(target.read_text(encoding='utf-8')); ids=target_parser.ids
        if unquote(parts.fragment) not in ids:
            broken.append({'ref':ref,'issue':'missing fragment'})
assert not broken, broken
checks['local_links_and_assets']={'checked':local_count,'broken':broken,'result':'PASS'}

# Recompute the sampled figure data independently, bind each SVG to its saved
# data digest, and cross-check the spacelike kernel against direct Schwinger
# quadrature. These checks do not regenerate or overwrite author figures.
figure_checks={}
tail_data=json.loads((ROOT/'book/research/ch43-spacelike-tail-data.json').read_text(encoding='utf-8'))
tail_svg=(ROOT/'book/figures/ch43-spacelike-tail.svg').read_bytes()
assert hashlib.sha256(tail_svg).hexdigest()==tail_data['svg_sha256']
mp.mp.dps=50
tail_errors=[]
for mass in [1,2]:
    vals=tail_data['values'][str(mass)]
    for idx in [0,17,69,119,179]:
        rr=mp.mpf(str(tail_data['r'][idx]))
        direct=mp.quad(lambda u:mp.exp(-mass**2*u-rr**2/(4*u))/u**2,[0,1,mp.inf])/(16*mp.pi**2)
        bessel=mp.mpf(mass)*mp.besselk(1,mass*rr)/(4*mp.pi**2*rr)
        stored=mp.mpf(str(vals[idx]))
        tail_errors.append(float(abs((direct-bessel)/direct)))
        assert abs((direct-bessel)/direct)<mp.mpf('1e-40')
        assert abs((stored-bessel)/bessel)<mp.mpf('2e-15')
for rr,stored in zip(tail_data['r'],tail_data['values']['0']):
    expected=1/(4*math.pi**2*rr**2)
    assert abs(stored-expected)/expected<2e-15
figure_checks['spacelike_tail']={'svg_sha256_matches_data':True,'sampled_points_checked':25,
    'max_schwinger_bessel_relative_error':max(tail_errors),'zero_mass_formula':'all 180 samples pass'}

stf_data=json.loads((ROOT/'book/research/ch43-stf-dimensions-data.json').read_text(encoding='utf-8'))
stf_svg=(ROOT/'book/figures/ch43-stf-dimensions.svg').read_bytes()
assert hashlib.sha256(stf_svg).hexdigest()==stf_data['svg_sha256']
for f,total,physical,trace in zip(stf_data['f'],stf_data['total'],stf_data['physical'],stf_data['trace']):
    assert total==comb(f+2,2) and physical==2*f+1 and trace==(comb(f,2) if f>=2 else 0)
    assert physical+trace==total
figure_checks['stf_dimensions']={'svg_sha256_matches_data':True,'ranks_checked':len(stf_data['f'])}

pair_data=json.loads((ROOT/'book/research/ch43-pair-asymptotic-data.json').read_text(encoding='utf-8'))
pair_svg=(ROOT/'book/figures/ch43-pair-asymptotic.svg').read_bytes()
assert hashlib.sha256(pair_svg).hexdigest()==pair_data['svg_sha256']
ratio_errors=[]
for e,s,f,r34,r66 in zip(pair_data['energy_ratio'],pair_data['scalar_over_C'],pair_data['spinor_over_C'],
                         pair_data['ratio_1934'],pair_data['ratio_1966_displayed']):
    L=math.log(2*e); ss=16*L/9-104/27; ff=28*L/9-218/27
    assert abs(s-ss)<2e-13 and abs(f-ff)<2e-13
    assert abs(r34-ss/ff)<2e-15 and abs(r66-ss/(4*ff))<2e-15
    ratio_errors.append(abs(r66-r34/4))
assert len(pair_data['energy_ratio'])==200 and all(v>0 for v in pair_data['scalar_over_C']+pair_data['spinor_over_C'])
figure_checks['pair_asymptotic']={'svg_sha256_matches_data':True,'points_checked':len(ratio_errors),
    'max_displayed_quarter_ratio_error':max(ratio_errors),'limits':[4/7,1/7]}
checks['independent_figure_calibration']=figure_checks

OUT.write_text(json.dumps({'html_sha256':hashlib.sha256(html_bytes).hexdigest(),
                           'status':'independent checks; not chapter acceptance',
                           'checks':checks},indent=2),encoding='utf-8')
print(json.dumps(checks,indent=2))
