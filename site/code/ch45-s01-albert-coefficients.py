"""Verify every coefficient in the Albert Jordan identity in exact integers."""
import itertools,json,runpy
q=runpy.run_path('book/code/ch45-s01-octonion-check.py')
z=q['z']; Z=q['Z']; ob=q['ob']; star=q['star']; mat=q['matr']
basis=[]
for i in range(3):
 X=mat();X[i][i]=((1,0,0,0),Z);basis.append(X)
for i,j in ((0,1),(0,2),(1,2)):
 for k in range(8):
  a=tuple(int(k==v) for v in range(4));b=tuple(int(k==v+4) for v in range(4));v=(a,b)
  X=mat();X[i][j]=v;X[j][i]=ob(v);basis.append(X)
def coords(X):
 for i in range(3):
  assert X[i][i][0][1:]==(0,0,0) and X[i][i][1]==Z
  for j in range(i+1,3):assert X[j][i]==ob(X[i][j])
 out=[X[i][i][0][0] for i in range(3)]
 for i,j in ((0,1),(0,2),(1,2)):out.extend(X[i][j][0]+X[i][j][1])
 return {i:x for i,x in enumerate(out) if x}
table=[[coords(star(x,y)) for y in basis] for x in basis]
def product(A,B):
 out={}
 for i,a in A.items():
  for j,b in B.items():
   for k,c in table[i][j].items():out[k]=out.get(k,0)+a*b*c
 return {k:v for k,v in out.items() if v}
def accum(out,v,sgn):
 for k,x in v.items():out[k]=out.get(k,0)+sgn*x
N=0
for i,j,k in itertools.combinations_with_replacement(range(27),3):
 pairs=((i,j,k),(j,k,i),(k,i,j))
 for y in range(27):
  out={}
  for a,b,c in pairs:
   ab=table[a][b]
   accum(out,product(ab,table[c][y]),1)
   accum(out,product({c:1},product(ab,{y:1})),-1)
  assert all(x==0 for x in out.values()),(i,j,k,y,out)
  N+=1
print(json.dumps({'basis_size':27,'coefficient_vectors_checked':N,'result':'all zero','arithmetic':'exact integer','identity':'fully polarized [L_(x star x),L_x]=0'}))
