import sympy as S,json,hashlib
x=S.symbols('x',real=True)
cases=[]
for ss,mm,nn in [(S.Rational(1,2),S.Rational(1,2),0),(S.Rational(1,2),S.Rational(-1,2),1),(S.Integer(1),S.Integer(0),1),(S.Rational(-3,2),S.Rational(1,2),1),(S.Integer(0),S.Integer(2),1)]:
 a=abs(mm+ss);b=abs(mm-ss);j=nn+max(abs(mm),abs(ss));f=(1-x)**(a/2)*(1+x)**(b/2)*S.jacobi(nn,a,b,x)
 L=-S.diff((1-x*x)*S.diff(f,x),x)+((mm+ss*x)**2/(1-x*x)+ss**2)*f
 assert S.simplify(S.expand_func(L-j*(j+1)*f))==0
 cases.append({'s':str(ss),'m':str(mm),'n':nn,'j':str(j),'result':'pass'})
out={'symbolic_eigen_equation':cases,'sympy':S.__version__,'note':'finite examples support but do not prove general formula'};open('book/research/ch47-s01-symbolic-results.json','w').write(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
