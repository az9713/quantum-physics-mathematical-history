import math,random
random.seed(661923)
for p in (2,3,8):
 vals=[]
 for _ in range(120000):
  z=sum(complex(math.cos(a),math.sin(a)) for a in (random.uniform(0,2*math.pi) for j in range(p)))
  vals.append(abs(z)**2)
 mean=sum(vals)/len(vals); var=sum((v-mean)**2 for v in vals)/len(vals)
 print('phasors',p,'mean',round(mean,4),'variance',round(var,4),'exact',p,p*(p-1))
for N,x in ((1,1.0),(2,1.0),(3,0.7),(5,2.3)):
 q=x/(1+x); w=[math.comb(k+N-1,N-1)*(1-q)**N*q**k for k in range(300)]
 mean=sum(k*a for k,a in enumerate(w));var=sum((k-mean)**2*a for k,a in enumerate(w)); mx=max(w); modes=[k for k,a in enumerate(w) if abs(a-mx)<1e-12]
 print('NB',N,x,'sum',round(sum(w),12),'mean',round(mean,8),'variance',round(var,8),'modes',modes)
