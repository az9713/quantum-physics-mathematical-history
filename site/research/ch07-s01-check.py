import mpmath as mp
mp.mp.dps=50
c2=mp.mpf(1); c1=mp.mpf('0.6'); rho=c1/mp.sqrt(c2); u=mp.sqrt(1-rho*rho)

def act(D):
    if not D: return mp.pi*(mp.sqrt(c2)-c1)
    P=lambda x:(c2-D*x)*(1-x*x)-c1*c1
    xm=mp.findroot(P,(-u-mp.mpf('0.01'),-u+mp.mpf('0.01')))
    xp=mp.findroot(P,(u-mp.mpf('0.01'),u+mp.mpf('0.01')))
    delta=xp-xm
    def f(t):
        s=mp.sin(t); co=mp.cos(t); x=xm+delta*s*s
        return mp.sqrt(P(x))*2*delta*s*co/(1-x*x)
    return mp.quad(f,[0,mp.pi/2])
I0=mp.pi*(mp.sqrt(c2)-c1)
coef=mp.pi/16*(3*c1*c1-c2)/(c2**mp.mpf('2.5'))
print('I0',I0,'coef',coef)
for D in ['0.02','0.01','0.005','0.0025']:
 d=mp.mpf(D); val=act(d); print(D,mp.nstr((val-I0)/(d*d),20), 'error',mp.nstr(val-I0-coef*d*d,10))
