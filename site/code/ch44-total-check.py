import mpmath as m
m.mp.dps=60
def P(v,x):return -1/(2*v*v)+(1-2/x-2/(x*x))*m.log(v)-(2/x+1/(x*x))/v+v/(x*x)
def direct(x):
 def f(u):
  y=1/(1+x*(1-u));return y*y*(y+1/y-(1-u*u))
 return m.quad(f,[-1,1])
for text in ['0.001','0.1','1','10','100']:
 x=m.mpf(text);q=(P(1+2*x,x)-P(m.mpf(1),x))/x;d=direct(x);error=abs(q-d);print('x',text,'integral',m.nstr(d,20),'antiderivative',m.nstr(q,20),'abs_error',m.nstr(error,4));assert error<m.mpf('1e-50')
