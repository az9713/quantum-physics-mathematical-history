import sympy as s
r=s.sqrt(3); a,b,m=s.symbols('a b m',real=True)
L=s.diag(1,1,-2)/r
P=s.Matrix([[1/s.sqrt(2),0,0],[0,-1/s.sqrt(2),0],[0,0,0]])
R=s.diag(1,1,-2)/s.sqrt(6)
E=lambda i,j:s.Matrix(3,3,lambda x,y:s.KroneckerDelta(x,i)*s.KroneckerDelta(y,j))
def delta(B):return a*(L*B+B*L-s.Rational(2,3)*s.trace(L*B)*s.eye(3))+b*(L*B-B*L)
def shift(B):return s.simplify(s.trace(B.T*delta(B))/s.trace(B.T*B))
vals={n:shift(B) for n,B in [('N',E(0,2)),('Xi',E(2,0)),('Sigma',P),('Lambda',R)]}
print(vals)
print('GMO residual:',s.simplify((vals['N']+vals['Xi'])/2-(3*vals['Lambda']+vals['Sigma'])/4))
print('decuplet decreasing-Y difference M(Y)-M(Y-1)=c for M=M0+cY')
