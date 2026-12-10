from fractions import Fraction as F
N=6;n=31
cf=F(N*N-1,2*N);b=F(11*N,3)-F(2*n,3)-F(1,6);K=F((N-1)*(N*N+2*N-2),2*N*N)
a=4*(N+4);bb=2*b-12*cf;c=F(3,2)*K
assert (cf,b,a,bb,c)==(F(35,12),F(7,6),40,F(-98,3),F(115,24))
assert bb*bb-4*a*c==F(2704,9)
for x in (F(23,120),F(5,8)):assert a*x*x+bb*x+c==0
print('PASS exact SU6 coefficients discriminant and both roots')
