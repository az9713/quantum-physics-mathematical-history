from fractions import Fraction as F
from itertools import product
for ns in range(4):
 row=[]
 for nd in range(3-ns+1):
  nu=3-ns-nd
  i3=F(nu-nd,2); y=F(nu+nd-2*ns,3); q=i3+y/2
  row.append((nu,nd,ns,str(i3),str(y),str(q)))
 print('S=',-ns,' I=',F(3-ns,2),' (nu,nd,ns,I3,Y,Q)=',row)
