import mpmath as mp
mp.mp.dps=60
for lam in [10,100,1000]:
 a=mp.mpf(lam)**2;b=a+1/a**2;m2=mp.mpf(1); c1=(b-m2)/(a-b);c2=(m2-a)/(a-b)
 f=lambda t: mp.log(1+mp.mpf('0.25')/t)
 print('near-coalescence lambda',lam,'c1*f(a)',mp.nstr(c1*f(a),12),'c2*f(b)',mp.nstr(c2*f(b),12),'sum',mp.nstr(c1*f(a)+c2*f(b),12))
for lam in [5,20,100]:
 mass=[1,2*lam,3*lam];w=[mp.mpf(1),(mass[2]**2-1)/mp.mpf(mass[1]**2-mass[2]**2),(1-mass[1]**2)/mp.mpf(mass[1]**2-mass[2]**2)]
 val=mp.quad(lambda x:x*(1-x)*sum(wi*mp.log((mi**2+4*x*(1-x))/(mi**2+x*(1-x))) for wi,mi in zip(w,mass)),[0,1]);lim=mp.quad(lambda x:x*(1-x)*mp.log((1+4*x*(1-x))/(1+x*(1-x))),[0,1])
 print('fixed ratio lambda',lam,'subtracted integral',mp.nstr(val,18),'error',mp.nstr(abs(val-lim),10))
print('high ratio 2/(3pi)',mp.nstr(2/(3*mp.pi),18),'low coeff 2/(15pi)',mp.nstr(2/(15*mp.pi),18))
