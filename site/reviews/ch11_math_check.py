"""Independent C11 checks. Does not import the author's generator."""
from pathlib import Path
import json, hashlib
import re
import xml.etree.ElementTree as ET
import numpy as np
import sympy as S
from scipy.linalg import eigvalsh

BASE = Path(__file__).resolve().parents[1]
checks = 0
def ok(condition):
    global checks
    assert bool(condition)
    checks += 1

# Construct four-step coefficients by repeated nearest-neighbour action, rather
# than the printed Q^4 table. Exact finite calculations are padded beyond paths.
size = 24
Q = S.zeros(size)
for j in range(size-1):
    Q[j,j+1] = Q[j+1,j] = S.sqrt(j+1)
W = Q**4 / 16
us, vs = {}, {}
for n in range(13):
    E1 = W[n,n]
    u = S.zeros(size,1)
    for k in range(size):
        if k != n:
            u[k] = W[k,n]/(n-k)
    E2 = (W*u)[n]
    ok(S.simplify(E1 - S.Rational(3,8)*(n*n+n+S.Rational(1,2))) == 0)
    ok(S.simplify(E2 + S.Rational(1,128)*(34*n**3+51*n*n+59*n+21)) == 0)
    v = S.zeros(size,1)
    Wu = W*u
    for k in range(size):
        if k != n:
            v[k] = (Wu[k]-E1*u[k])/(n-k)
    v[n] = -(u.T*u)[0]/2
    us[n],vs[n] = u,v
    # Direct eigen-equation residual and unit norm through order two.
    ok((u.T*u)[0]+2*v[n] == 0)
    for k in range(size):
        ok(S.simplify((k-n)*v[k]+Wu[k]-E1*u[k]-(E2 if k==n else 0)) == 0)
for n in range(1,13):
    k = n-1
    first = (us[n].T*Q[:,k])[0]+(Q[n,:]*us[k])[0]
    ok(S.simplify(first + S.Rational(3,8)*n*S.sqrt(n)) == 0)
for n in range(3,13):
    k = n-3
    first = (us[n].T*Q[:,k])[0]+(Q[n,:]*us[k])[0]
    second = (vs[n].T*Q[:,k])[0]+(us[n].T*Q*us[k])[0]+(Q[n,:]*vs[k])[0]
    F=S.sqrt(n*(n-1)*(n-2))
    ok(S.simplify(first-F/16) == 0)
    ok(S.simplify(second+39*(n-1)*F/256) == 0)
for n in range(5,13):
    ok(S.simplify((us[n].T*Q[:,n-5])[0]+(Q[n,:]*us[n-5])[0]) == 0)

# Source-critical rotor substitutions, including every shifted label.
n,u=S.symbols('n u', integer=True)
A=lambda j,v:(j+v+1)*(j-v)/(j*(j+S.Rational(1,2)))
Bp=lambda j,v:(j+v+1)*(j+v)/(4*j*(j+S.Rational(1,2)))
Bm=lambda j,v:(j-v)*(j-v+1)/(4*j*(j+S.Rational(1,2)))
norm=(A(n,u)/2+Bp(n,u)+Bm(n,u+1)+A(n+1,u)/2+Bm(n+1,u)+Bp(n+1,u+1))/2
ok(S.factor(norm-(2*n+3)/(2*(n+1))) == 0)
ok(S.factor(Bp(n,u)-Bm(n,u)-u/n) == 0)
ok(S.factor(A(n,u)*A(n-1,u)/16-Bm(n,u+1)*Bp(n-1,u+1)) == 0)
ok(S.factor(A(n,u)*A(n-1,u)/16-Bp(n,u)*Bm(n-1,u)) == 0)
ok([A(2,0),Bp(2,0),Bm(2,1),A(3,0),Bm(3,0),Bp(3,1)] ==
   [S.Rational(6,5),S.Rational(3,10),S.Rational(1,10),S.Rational(8,7),S.Rational(2,7),S.Rational(10,21)])

# Independent finite-band canonical representation; all checked states stay
# away from the artificial upper boundary. Product-rule conservation monomials.
aa=S.zeros(size)
for j in range(1,size): aa[j-1,j]=S.sqrt(j)
X=(aa+aa.T)/S.sqrt(2)
P=S.I*(aa.T-aa)/S.sqrt(2)
ok((X*P-P*X)[:18,:18] == S.I*S.eye(18))
H=(P*P+X*X)/2
ok(H[:18,:18] == S.diag(*[S.Rational(2*j+1,2) for j in range(18)]))
for r in range(1,8):
    chain=sum([X**j*P*X**(r-1-j) for j in range(r)], S.zeros(size))
    symm=S.Rational(r,2)*(P*X**(r-1)+X**(r-1)*P)
    ok((chain-symm)[:12,:12] == S.zeros(12))

# Causal finite-level response: solve scalar linearized density equations;
# compare dipole contraction and high-frequency remainder bound numerically.
energies=np.array([0.,1.3,3.1,6.4])
xc=np.array([[.1,.4+.2j,.2j,.1],[.4-.2j,.2,.7,.3j],[-.2j,.7,-.1,.6],[.1,-.3j,.6,.0]])
for state in range(4):
    rho=np.zeros((4,4),complex);rho[state,state]=1
    comm=xc@rho-rho@xc
    for z in [1.8+.3j,9+.4j,20+3j]:
        dr=np.zeros((4,4),complex)
        for j in range(4):
            for k in range(4):
                dr[j,k]=comm[j,k]/(energies[j]-energies[k]-z)
        omega=energies-energies[state]
        coeff=np.abs(xc[state])**2
        alpha=np.sum(2*omega*coeff/(omega*omega-z*z))
        ok(abs(np.trace(dr@xc)-alpha)<1e-14)
        if abs(z)>max(abs(omega)):
            leading=-2*np.sum(omega*coeff)/(z*z)
            bound=2*np.sum(abs(omega)**3*coeff)/(abs(z)**4*(1-max(abs(omega))**2/abs(z)**2))
            ok(abs(alpha-leading)<=bound*(1+1e-13))

data=json.loads((BASE/'code/ch11-results.json').read_text())
ggrid=np.asarray(data['quartic']['g'])
saved=np.asarray(data['quartic']['energy_N100'])
max_energy_error=0.
max_projection_change=0.
def independent_spectrum(g,N):
    # Infinite nearest-neighbour Q paths remain inside the padded representation.
    q=np.diag(np.sqrt(np.arange(1,N+5)),1)
    q=q+q.T
    q4=np.linalg.matrix_power(q,4)[:N+1,:N+1]
    return eigvalsh(np.diag(np.arange(N+1)+.5)+g*q4/16,subset_by_index=[0,2])
for j,g in enumerate(ggrid):
    e=independent_spectrum(g,100)
    max_energy_error=max(max_energy_error,float(max(abs(e-saved[j]))))
    max_projection_change=max(max_projection_change,float(max(abs(e-independent_spectrum(g,60)))))
    poly=np.array([k+.5+3*g*(k*k+k+.5)/8-g*g*(34*k**3+51*k*k+59*k+21)/128 for k in range(3)])
    ok(np.max(abs(abs(e-poly)-np.asarray(data['quartic']['perturbation_absolute_differences'])[j]))<3e-12)
ok(max_energy_error<3e-12)
ok(max_projection_change<3e-12)
ns=np.asarray(data['rotator']['n'])
ok(np.max(abs(np.asarray(data['rotator']['relative_normalization_residual'])-.5/(ns+1))) == 0)
ok(np.array_equal(np.asarray(data['products']['A'])@np.asarray(data['products']['B']),data['products']['AB']))
ok(np.array_equal(np.asarray(data['products']['B'])@np.asarray(data['products']['A']),data['products']['BA']))

# Inspect actual saved SVG data paths. Infer the affine plotting map from its
# endpoints, then test every interior vertex against independently checked data.
NS={'s':'http://www.w3.org/2000/svg'}
geometry_error=0.
geometry_vertices=0
def svg_path(filename, ident, xx, yy, logx=False, logy=False):
    global geometry_error, geometry_vertices
    root=ET.parse(BASE/'figures'/filename).getroot()
    group=next(g for g in root.iter() if g.get('id')==ident)
    path=group.find('s:path',NS)
    coords=np.array([float(v) for v in re.findall(r'[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?',path.get('d'))]).reshape(-1,2)
    xx=np.log10(xx) if logx else np.asarray(xx)
    yy=np.log10(yy) if logy else np.asarray(yy)
    ok(len(coords)==len(xx)==len(yy))
    for axis,values in enumerate([xx,yy]):
        expected=coords[0,axis]+(values-values[0])*(coords[-1,axis]-coords[0,axis])/(values[-1]-values[0])
        geometry_error=max(geometry_error,float(max(abs(expected-coords[:,axis]))))
    geometry_vertices+=len(coords)
poly0=.5+3*ggrid/16-21*ggrid*ggrid/128
svg_path('ch11-quartic.svg','line2d_35',ggrid,saved[:,0])
svg_path('ch11-quartic.svg','line2d_36',ggrid,poly0)
errors=np.asarray(data['quartic']['perturbation_absolute_differences'])
for k,ident in enumerate(['line2d_140','line2d_141','line2d_142']):
    svg_path('ch11-quartic.svg',ident,ggrid,errors[:,k],True,True)
svg_path('ch11-rotator-residual.svg','line2d_25',ns,1+.5/(ns+1))
svg_path('ch11-rotator-residual.svg','line2d_71',ns,.5/(ns+1),True,True)
ok(geometry_error<2e-6)
print(json.dumps({'assertions':checks,'max_independent_energy_difference':max_energy_error,
 'max_independent_N60_N100_difference':max_projection_change,
 'actual_SVG_vertices_checked':geometry_vertices,'max_SVG_affine_coordinate_residual_points':geometry_error,
 'html_sha256':hashlib.sha256((BASE/'chapters/ch11.html').read_bytes()).hexdigest()},indent=2))
