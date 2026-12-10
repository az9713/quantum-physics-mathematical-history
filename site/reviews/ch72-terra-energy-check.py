import mpmath as m,json
m.mp.dps=45
I=m.quad(lambda x:1/(m.sqrt(x**4+1)+x*x),[0,1,m.inf]);A=m.gamma(m.mpf(1)/4)**2/(6*m.sqrt(m.pi));print(json.dumps({'I_numeric':m.nstr(I,40),'I_beta_closed':m.nstr(A,40),'abs_difference':m.nstr(abs(I-A),5),'scope':'dimensionless BI static self-energy integral; numerical verification only'}))
