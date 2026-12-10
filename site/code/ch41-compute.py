"""C41 author checks and equation-derived SVGs; no empirical data.

Dimensionless numerical examples m=R=1, Fourier box L=2*pi.
Exact SymPy rational checks; binary64 tolerance 2e-12.
These author checks do not replace analytical proofs or independent review.
"""
from pathlib import Path
from itertools import combinations
import hashlib
import json
import platform
import numpy as np
import sympy as s
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
FIG=ROOT/'figures'
checks={}
q=s.symbols('q1:4',real=True)
p=s.symbols('p1:4',real=True)
z=q+p
def pb(f,g):
    return sum(s.diff(f,q[i])*s.diff(g,p[i])-s.diff(f,p[i])*s.diff(g,q[i]) for i in range(3))
chi=[sum(x*x for x in q)/2,sum(a*b for a,b in zip(q,p))]
C=s.Matrix([[pb(f,g) for g in chi] for f in chi])
Ci=C.inv()
def db(f,g):
    return s.simplify(pb(f,g)-(s.Matrix([[pb(f,c) for c in chi]])*Ci*s.Matrix([pb(c,g) for c in chi]))[0])
r2=sum(x*x for x in q)
for i in range(3):
    for j in range(3):
        assert s.simplify(db(q[i],p[j])-(int(i==j)-q[i]*q[j]/r2))==0
        assert s.simplify(db(p[i],p[j])-(p[i]*q[j]-q[i]*p[j])/r2)==0
for f in z:
    for c in chi:
        assert db(f,c)==0
for a,b,c in combinations(z,3):
    assert s.simplify(db(a,db(b,c))+db(b,db(c,a))+db(c,db(a,b)))==0
checks['sphere_bracket_casimirs_and_20_coordinate_jacobi']='exact zero residual'

# Verify a nonlinear second-class example with nonconstant inverse matrix.
chi2=[q[1]-q[0]**2,p[1]-q[0]*p[0]]
C2=s.Matrix([[pb(f,g) for g in chi2] for f in chi2]); C2i=C2.inv()
def db2(f,g):
    return s.simplify(pb(f,g)-(s.Matrix([[pb(f,c) for c in chi2]])*C2i*s.Matrix([pb(c,g) for c in chi2]))[0])
for a,b,c in combinations((q[0],q[1],p[0],p[1]),3):
    assert s.simplify(db2(a,db2(b,c))+db2(b,db2(c,a))+db2(c,db2(a,b)))==0
checks['nonlinear_second_class_jacobi']={'C12':str(C2[0,1]),'residual':'exact zero'}

# Sphere differential operators, evaluated modulo n.n=1 by polynomial division.
n=s.symbols('n1:4',real=True); constraint=sum(x*x for x in n)-1
def D(i,f):
    return s.expand(sum((int(i==j)-n[i]*n[j])*s.diff(f,n[j]) for j in range(3)))
def A(i,f): return s.expand(D(i,f)-n[i]*f)
def on_sphere_zero(f):
    # Divide as polynomial in n3 (monic constraint); residual coefficients vanish.
    return s.simplify(s.div(s.expand(f),constraint,n[2])[1])==0
test_functions=[s.Integer(1),*n,n[0]*n[1],n[0]**2-n[1]**2,n[0]*n[1]*n[2]]
for f in test_functions:
    lap=sum(D(i,D(i,f)) for i in range(3))
    assert on_sphere_zero(sum(A(i,A(i,f)) for i in range(3))-lap+f)
    for i in range(3):
        for j in range(3):
            assert on_sphere_zero(A(i,A(j,f))-A(j,A(i,f))-(n[i]*D(j,f)-n[j]*D(i,f)))
checks['sphere_momentum_ordering']={'polynomials_checked':len(test_functions),'residual':'exact zero modulo n.n-1'}

# Recheck the actual inverse-Laplacian coefficient with exponent s+1.
primitive_cases=0
for degree in range(5):
    harmonic=s.re(s.expand((q[0]+s.I*q[1])**degree))
    assert s.simplify(sum(s.diff(harmonic,x,2) for x in q))==0
    for power in range(4):
        primitive=r2**(power+1)*harmonic/(2*(power+1)*(2*degree+2*power+3))
        assert s.simplify(sum(s.diff(primitive,x,2) for x in q)-r2**power*harmonic)==0
        primitive_cases+=1
checks['harmonic_decomposition_primitive']={'cases':primitive_cases,'coefficient':'2*(s+1)*(2*m+2*s+3)','residual':'exact zero'}

# K={0}, M=0 is legal: an energy-square weight does not force L2 membership.
checks['zero_mode_domain_counterexample']={'wave':'r^-2 for0<r<1; epsilon0=1','weighted_energy_square_integral':float(s.pi/3),'norm_squared_cutoffs':[{'lower_radius':v,'norm_squared':float(4*s.pi*(1/v-1))} for v in [1e-1,1e-2,1e-3]],'conclusion':'weighted integral finite, norm diverges; explicit Hilbert membership required'}

t=np.linspace(0,2*np.pi,721)
q0=np.array([1.,0,0]);p0=np.array([0.,.6,.8])
qt=np.cos(t)[:,None]*q0+np.sin(t)[:,None]*p0
pt=np.cos(t)[:,None]*p0-np.sin(t)[:,None]*q0
err=max(float(np.max(abs(np.sum(qt*qt,axis=1)-1))),float(np.max(abs(np.sum(qt*pt,axis=1)))),float(np.max(abs(np.sum(pt*pt,axis=1)-1))))
assert err<2e-12
checks['sphere_orbit_max_constraint_residual']=err

# Finite real Fourier matrices for two wavevector pairs.
wave=np.array([[1.,0,0],[1.,2,2]])
d=5
Ds=[]
for i in range(3):
    di=np.zeros((d,d))
    for a,k in enumerate(wave):
        di[1+2*a,2+2*a]=k[i];di[2+2*a,1+2*a]=-k[i]
    Ds.append(di)
div=np.concatenate(Ds,axis=1)[1:,:]
lap=sum(di@di for di in Ds)
PT=np.eye(3*d)[email omitted](div@div.T)@div
maxerr=max(float(np.max(abs(PT@PT-PT))),float(np.max(abs(PT-PT.T))),float(np.max(abs(div@PT))))
assert maxerr<2e-12
assert abs(np.trace(PT)-(4*len(wave)+3))<2e-12
checks['maxwell_projector']={'max_residual':maxerr,'rank':round(np.trace(PT)),'scalar_dimension':d,'physical_phase_dimension':2*round(np.trace(PT))}
ks=np.array([1.,2,2]);trans=np.eye(3)-np.outer(ks,ks)/np.dot(ks,ks)
assert np.max(abs(trans-np.array([[8,-2,-2],[-2,5,-4],[-2,-4,5]])/9))<2e-12

# Discrete Fourier quadrature is exact for these band products: N=7>2*kmax.
xx=np.arange(7)*2*np.pi/7
grid=np.array(np.meshgrid(xx,xx,xx,indexing='ij')).reshape(3,-1).T
vol=(2*np.pi)**3
basis=[np.ones(len(grid))/np.sqrt(vol)]
for k in wave:
    basis += [np.sqrt(2/vol)*np.cos(grid@k),np.sqrt(2/vol)*np.sin(grid@k)]
ev=np.array(basis).T
orth=ev.T@ev*vol/len(grid)
e=float(np.max(abs(orth-np.eye(d))))
assert e<2e-12
checks['finite_fourier_orthonormality_quadrature_error']=e

plt.rcParams.update({'figure.facecolor':'#111820','axes.facecolor':'#111820','text.color':'#e6edf3','axes.labelcolor':'#e6edf3','xtick.color':'#c5d0dc','ytick.color':'#c5d0dc','axes.edgecolor':'#8293a6','grid.color':'#425061','font.size':11,'svg.fonttype':'none','svg.hashsalt':'ch41-equation-figures-v1'})

# Exact fiber geometry for L=(v1+q1*v2)^2/2 at q1=1.
fig,ax=plt.subplots(1,2,figsize=(10,4.4),layout='constrained')
v=np.linspace(-2,2,201)
for w,col in [(-1,'#bca3fa'),(0,'#69c9c2'),(1,'#f1c16e')]:
    ax[0].plot(v,w-v,color=col,label=f'w = {w}')
    ax[1].plot([w],[w],marker='o',color=col)
ax[1].plot(v,v,color='#8293a6',linestyle='--',label='p2 = p1')
ax[0].set(xlabel='v1',ylabel='v2',xlim=(-2,2),ylim=(-2,2),title='Velocity fibers at q1 = 1')
ax[1].set(xlabel='p1',ylabel='p2',xlim=(-2,2),ylim=(-2,2),title='Legendre image: one primary equation')
for a in ax:a.grid(alpha=.4);a.legend(fontsize=9);a.set_aspect('equal')
fig.savefig(FIG/'ch41-legendre.svg',metadata={'Date':None});plt.close(fig)

fig=plt.figure(figsize=(7.8,6.2),layout='constrained');ax=fig.add_subplot(projection='3d')
for lat in np.linspace(-np.pi/2,np.pi/2,9):
    ax.plot(np.cos(lat)*np.cos(t),np.cos(lat)*np.sin(t),np.full_like(t,np.sin(lat)),color='#526071',alpha=.35,lw=.7)
for lon in np.linspace(0,2*np.pi,12,endpoint=False):
    lat=np.linspace(-np.pi/2,np.pi/2,201)
    ax.plot(np.cos(lat)*np.cos(lon),np.cos(lat)*np.sin(lon),np.sin(lat),color='#526071',alpha=.35,lw=.7)
ax.plot(qt[:,0],qt[:,1],qt[:,2],color='#69c9c2',lw=2.6,label='Exact great-circle orbit')
for j in [0,90,180,270]:
    end=qt[j]+.3*pt[j]
    ax.plot([qt[j,0],end[0]],[qt[j,1],end[1]],[qt[j,2],end[2]],color='#f1c16e',lw=2,label='0.3 p tangent' if j==0 else None)
ax.set(xlabel='q1 / R',ylabel='q2 / R',zlabel='q3 / R',xlim=(-1.2,1.2),ylim=(-1.2,1.2),zlim=(-1.2,1.2))
ax.set_box_aspect((1,1,1));ax.view_init(elev=23,azim=34);ax.legend(loc='upper left',fontsize=10)
fig.savefig(FIG/'ch41-sphere.svg',metadata={'Date':None});plt.close(fig)

fig,ax=plt.subplots(figsize=(6.7,5),layout='constrained')
im=ax.imshow(trans,vmin=-1,vmax=1,cmap='coolwarm',interpolation='nearest')
nums=[[8,-2,-2],[-2,5,-4],[-2,-4,5]]
for i in range(3):
    for j in range(3):ax.text(j,i,f'{nums[i][j]}/9',ha='center',va='center',color='#111820',fontsize=17)
ax.set_xticks(range(3),labels=['x','y','z']);ax.set_yticks(range(3),labels=['x','y','z'])
ax.set(xlabel='Input component',ylabel='Output component',title='Transverse projector: k proportional to (1, 2, 2)')
fig.colorbar(im,ax=ax,label='Dimensionless matrix entry')
fig.savefig(FIG/'ch41-projector.svg',metadata={'Date':None});plt.close(fig)

data={'units':'dimensionless examples; sphere m=R=1; L=2*pi for Fourier checks','precision':'exact symbolic or IEEE754 binary64','tolerance':2e-12,'environment':{'python':platform.python_version(),'numpy':np.__version__,'sympy':s.__version__,'matplotlib':matplotlib.__version__},'checks':checks,'figure_data':{'sphere_initial_q':q0.tolist(),'sphere_initial_p':p0.tolist(),'sphere_t':t.tolist(),'sphere_q':qt.tolist(),'sphere_p':pt.tolist(),'projector':trans.tolist()},'figures':[]}
for name in ['legendre','sphere','projector']:
    f=FIG/f'ch41-{name}.svg'
    data['figures'].append({'path':str(f.relative_to(ROOT)),'sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
(ROOT/'code/ch41-results.json').write_text(json.dumps(data,indent=2),encoding='utf-8')
print(json.dumps({'checks':checks,'figures':data['figures']},indent=2))
