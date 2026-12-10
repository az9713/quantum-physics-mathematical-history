"""Directed interval Taylor certificates for a coarse neutral TF slope bracket.

Every endpoint uses mpmath.iv at 30 decimal digits; rational microgrid inputs.
No floating-point solution is promoted to a certificate. Differential equation
y''=y^(3/2)/sqrt(x), while y>0. Tests stop before the positive domain ends.
"""
from pathlib import Path
import json,time,platform
from mpmath import iv
iv.dps=30
def I(a,b=None):return iv.mpf([str(a),str(a if b is None else b)])
def lo(x):return float(x.a)
def hi(x):return float(x.b)
def bounds(x):return [str(x.a),str(x.b)]
def shoot(slope):
    s=I(slope); n=1; x=I(n)/1000000
    assert lo(s-2*iv.sqrt(x))>0 and hi(s*x)<1
    y=1-s*x+I(4)/3*x**I('1.5')+I(-1,0)*I(2)/5*s*x**I('2.5')
    v=-s+2*iv.sqrt(x)+I(-1,0)*s*x**I('1.5')
    count=0;start=time.time()
    while n<16000000:
        x=I(n)/1000000
        if lo(v)>0 and lo(y)>0:
            return {'slope':slope,'classification':'turns upward; below neutral slope','x':str(n/1e6),'y':bounds(y),'v':bounds(v),'steps':count,'seconds':time.time()-start}
        if hi(v)<0 and lo(y)>0:
            acc=y.b**I('1.5')/iv.sqrt(x)
            if lo(v*v-2*acc*y)>0:
                # This only certifies crossing if the parabolic zero exists
                # and derivative remains negative up to that first zero.
                return {'slope':slope,'classification':'finite zero forced; above neutral slope','x':str(n/1e6),'y':bounds(y),'v':bounds(v),'acceleration_upper':bounds(acc),'discriminant':bounds(v*v-2*acc*y),'steps':count,'seconds':time.time()-start}
        step=1 if n<1000 else (10 if n<10000 else 100)
        h=I(step)/1000000;xh=I(n,n+step)/1000000
        # A priori Picard box: |v-v0|<1 and |y-y0|<h(max|v0|+1).
        vmax=abs(v).b+1
        Y=y+I(-1,1)*h*vmax
        if lo(Y)<=0:return {'slope':slope,'failure':'box reaches zero','x':n/1e6,'y':bounds(y),'v':bounds(v)}
        A=xh**I('-.5')*Y**I('1.5')
        if hi(h*A)>=1:return {'slope':slope,'failure':'Picard box not invariant'}
        V=v+I(-1,1)*h*A.b
        a=x**I('-.5')*y**I('1.5')
        j=-I('.5')*x**I('-1.5')*y**I('1.5')+I('1.5')*x**I('-.5')*iv.sqrt(y)*v
        J=-I('.5')*xh**I('-1.5')*Y**I('1.5')+I('1.5')*xh**I('-.5')*iv.sqrt(Y)*V
        Q=(I('.75')*xh**I('-2.5')*Y**I('1.5')-I('1.5')*xh**I('-1.5')*iv.sqrt(Y)*V
           +I('.75')*xh**I('-.5')*Y**I('-.5')*V**2+I('1.5')*xh**I('-.5')*iv.sqrt(Y)*A)
        y,v=y+h*v+h*h*a/2+h**3*J/6,v+h*a+h*h*j/2+h**3*Q/6
        n+=step;count+=1
    return {'slope':slope,'failure':'no event by16'}
results={'environment':platform.python_version(),'interval_decimal_digits':iv.dps,'initial_x':'1/1000000','microgrid_denominator':1000000,'certificates':[shoot('1.58'),shoot('1.60')]}
path=Path(__file__).resolve().parents[1]/'research/ch27-shoot-certificates.json'
path.write_text(json.dumps(results,indent=2))
print(json.dumps(results,indent=2))
