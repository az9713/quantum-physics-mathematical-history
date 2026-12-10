import sympy as S,json
x,a,b=S.symbols('x a b',real=True,nonnegative=True);A=(a+b)/2;L=-a/(2*(1-x))+b/(2*(1+x));checks=[]
for u in (-1,1):
 for v in (-1,1):
  m=(u*a+v*b)/2;s=(u*a-v*b)/2
  c=S.factor(-(1-x*x)*(S.diff(L,x)+L*L)+2*x*L+(m+s*x)**2/(1-x*x)+s*s-A*(A+1))
  p=S.factor(2*x-2*(1-x*x)*L-(-b+a+(a+b+2)*x))
  assert c==0 and p==0;checks.append({'sign_m_plus_s':u,'sign_m_minus_s':v,'constant_remainder':str(c),'first_derivative_remainder':str(p)})
open('book/research/ch47-s01-general-ode-results.json','w').write(json.dumps({'sympy':S.__version__,'sign_sectors':checks,'scope':'algebraic support; valid where the sign-sector assumptions hold'},indent=2));print('PASS all four analytic sign sectors')
