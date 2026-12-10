from fractions import Fraction as F
h_vector=F(1,2)*4-F(4,12)
h_ghost=-F(1,12)
h_dirac=F(1,2)*2-F(4,12)
weighted=F(1,2)*h_vector-h_ghost
fermion=-F(1,2)*h_dirac
assert weighted==F(11,12) and fermion==-F(1,3)
print('vector h4:',h_vector,'ghost h4:',h_ghost,'weighted vector-ghost:',weighted,'weighted per Dirac:',fermion,'b0 gauge:',4*weighted,'b0 Dirac T(R):',4*fermion)
for nf in (0,3,6,16,17):print('SU3 nf',nf,'b0',F(11)-F(2,3)*nf)
