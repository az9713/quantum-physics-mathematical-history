import json, math, hashlib
from pathlib import Path
import sympy as sp
from scipy.integrate import quad
from scipy.special import eval_jacobi, gammaln

# Independent symbolic conjugation: impose all four signs of m+s and m-s.
x,a,b=sp.symbols('x a b', real=True, nonnegative=True)
A=(a+b)/2
L=-a/(2*(1-x))+b/(2*(1+x))
sector=[]
for u in (-1,1):
    for v in (-1,1):
        m=(u*a+v*b)/2
        s=(u*a-v*b)/2
        const=sp.factor(-(1-x**2)*(sp.diff(L,x)+L**2)+2*x*L+(m+s*x)**2/(1-x**2)+s**2-A*(A+1))
        pcoef=sp.factor(2*x-2*(1-x**2)*L-(-b+a+(a+b+2)*x))
        assert const == 0 and pcoef == 0
        sector.append({'signs':(u,v),'constant_remainder':str(const),'Pprime_remainder':str(pcoef)})

# Independently expand the displayed local J operators on a generic smooth f.
theta,phi,charge=sp.symbols('theta phi charge', real=True)
g=sp.Function('g')(theta,phi)
def jz(expr): return -sp.I*sp.diff(expr,phi)-charge*expr
def jp(expr): return sp.exp(sp.I*phi)*(sp.diff(expr,theta)+sp.I/sp.tan(theta)*sp.diff(expr,phi)-charge*sp.tan(theta/2)*expr)
def jm(expr): return sp.exp(-sp.I*phi)*(-sp.diff(expr,theta)+sp.I/sp.tan(theta)*sp.diff(expr,phi)-charge*sp.tan(theta/2)*expr)
u=sp.symbols('u', real=True)
def zero(expr):
    expr=expr.subs(sp.tan(theta),2*u/(1-u**2)).subs(sp.tan(theta/2),u)
    return sp.simplify(sp.together(expr))
commutators={
    '[Jz,J+] - J+':zero(jz(jp(g))-jp(jz(g))-jp(g)),
    '[Jz,J-] + J-':zero(jz(jm(g))-jm(jz(g))+jm(g)),
    '[J+,J-] - 2Jz':zero(jp(jm(g))-jm(jp(g))-2*jz(g)),
}
assert all(v == 0 for v in commutators.values()),commutators

# Independent exact checks of norm formula against explicit Jacobi polynomials
norm_cases=[]
for aa,bb,n in [(0,0,0),(1,0,0),(0,3,0),(1,2,1),(2,4,2),(3,1,3)]:
    P=sp.jacobi(n,aa,bb,x)
    integral=sp.integrate((1-x)**aa*(1+x)**bb*P**2,(x,-1,1))
    formula=sp.Rational(2**(aa+bb+1),2*n+aa+bb+1)*sp.factorial(n+aa)*sp.factorial(n+bb)/(sp.factorial(n)*sp.factorial(n+aa+bb))
    assert sp.simplify(integral-formula)==0
    norm_cases.append({'alpha':aa,'beta':bb,'n':n,'integral':str(integral),'formula':str(formula)})

# Directly apply J+ in x to normalized states. Compare with expected ladder magnitude.
def H(a,b,n):
    return math.exp((a+b+1)*math.log(2)-math.log(2*n+a+b+1)+gammaln(n+a+1)+gammaln(n+b+1)-gammaln(n+1)-gammaln(n+a+b+1))
def radial(s,j,m,z):
    aa=abs(m+s);bb=abs(m-s);n=int(round(j-max(abs(m),abs(s))))
    norm=1/math.sqrt(2*math.pi*H(aa,bb,n))
    h=(1-z)**(aa/2)*(1+z)**(bb/2)
    p=eval_jacobi(n,aa,bb,z)
    dp=0 if n==0 else .5*(n+aa+bb+1)*eval_jacobi(n-1,aa+1,bb+1,z)
    f=norm*h*p
    df=norm*h*(dp+p*(-aa/(2*(1-z))+bb/(2*(1+z))))
    return f,df
ladder=[]
for s,j in ((.5,.5),(.5,1.5),(1,2),(-1.5,2.5),(0,2),(-1,2)):
    mi=-int(round(2*j))
    while mi < int(round(2*j)):
        m=mi/2
        # only integer/half-integer compatible sectors in these selected cases
        ratios=[]
        for z in (-.63,-.21,.37,.71):
            f,df=radial(s,j,m,z)
            target,_=radial(s,j,m+1,z)
            actual=-math.sqrt(1-z*z)*df-(m*z+s)/math.sqrt(1-z*z)*f
            expected=math.sqrt((j-m)*(j+m+1))*target
            ratios.append(abs(abs(actual)-abs(expected)))
        err=max(ratios)
        assert err < 2e-10, (s,j,m,err)
        ladder.append({'s':s,'j':j,'m':m,'max_abs_magnitude_error':err})
        mi += 2

# Lowest multiplet pointwise density and integrated normalization
lowest=[]
for N in range(0,8):
    s=N/2
    for z in (-.8,-.1,.33,.9):
        vals=[]
        for k in range(N+1):
            vals.append((N+1)/(4*math.pi)*math.comb(N,k)*((1-z)/2)**k*((1+z)/2)**(N-k))
        error=abs(sum(vals)-(N+1)/(4*math.pi))
        assert error < 1e-14
        lowest.append({'N':N,'x':z,'sum_error':error})

chapter=Path('book/chapters/ch47-s01.html').read_bytes()
result={
    'chapter_sha256':hashlib.sha256(chapter).hexdigest(),
    'symbolic_sign_sectors':sector,
    'local_operator_commutators':{k:str(v) for k,v in commutators.items()},
    'exact_norm_cases':norm_cases,
    'direct_Jplus_cases':ladder,
    'lowest_multiplet_sum_cases':lowest,
    'scope':'Independent algebra/numerical checks; they supplement the written proofs and do not verify inaccessible original page images.'
}
Path('book/research/math-ch47-luna-independent-check.json').write_text(json.dumps(result,indent=2))
print(json.dumps({'chapter_sha256':result['chapter_sha256'],'sign_sectors':len(sector),'exact_norm_cases':len(norm_cases),'direct_Jplus_cases':len(ladder),'lowest_sum_cases':len(lowest),'result':'PASS'},indent=2))



