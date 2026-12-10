import math
for a in (0.0,0.5,1.0):
 for s in (0.04,0.02):
  z=ez=0.0
  for n in range(1,1000000):
   v=(n-a)**(2/3); w=math.exp(-s*v); z+=w; ez+=v*w
   if n>1000 and w<1e-15:break
  exact=s*ez/z; approx=1.5*(1-(a-.5)/(3*math.sqrt(math.pi)/4)*s**1.5)
  print('alpha',a,'sigma',s,'energy_over_kT',round(exact,9),'approx',round(approx,9),'terms',n)
