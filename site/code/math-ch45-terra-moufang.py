import importlib.util,itertools,json,contextlib,io
s=importlib.util.spec_from_file_location('oct','book/code/math-ch45-terra-associator.py');o=importlib.util.module_from_spec(s)
with contextlib.redirect_stdout(io.StringIO()):s.loader.exec_module(o)
def m(x,y):
 u,a=x;v,b=y;w,c=o.prod(a,b);return u*v*w,c
def v(i):return (1,i)
counts=[0,0,0];first=[None,None,None]
for i,a,b in itertools.product(range(1,8),range(8),range(8)):
 I,A,B=map(v,(i,a,b));ab=m(A,B)
 lhs=[m(m(I,ab),I),m(m(m(I,A),I),m(I,B)),m(m(A,I),m(m(I,B),I))]
 z2=m(I,ab);z3=m(ab,I)
 rhs=[m(m(I,A),m(B,I)),(-z2[0],z2[1]),(-z3[0],z3[1])]
 for n in range(3):
  if lhs[n]!=rhs[n]:
   counts[n]+=1
   if first[n] is None:first[n]={'i':i,'a':a,'b':b,'left':lhs[n],'right':rhs[n]}
print(json.dumps({'cases':448,'identities':['i(ab)i=(ia)(bi)','(iai)(ib)=-i(ab)','(ai)(ibi)=-(ab)i'],'mismatches':counts,'first_mismatch':first},indent=2))
