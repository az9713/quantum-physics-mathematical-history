import math,itertools
f=lambda x:0 if x==0 else x*math.log(x)
for g in range(1,26):
 for n in range(0,31):
  sb=f(n+g)-f(n)-f(g);w=math.comb(n+g-1,n)
  assert abs(math.log(w)-sb)<=3+4*math.log(n+g+1)+1e-12
  if n<=g:
   sf=f(g)-f(n)-f(g-n);assert abs(math.log(math.comb(g,n))-sf)<=3*(1+math.log(g+1))+1e-12
for N in range(1,9):
 for n1 in range(N+1):
  for n2 in range(N-n1+1):
   n3=N-n1-n2;count=sum(t.count(0)==n1 and t.count(1)==n2 for t in itertools.product(range(3),repeat=N));assert count==math.factorial(N)//(math.factorial(n1)*math.factorial(n2)*math.factorial(n3))
print('PASS finite entropy bounds for 775 cell cases and exhaustive labelled ternary assignments N<=8')
