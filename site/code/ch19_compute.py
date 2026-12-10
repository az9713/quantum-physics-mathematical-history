"""C19 exact finite checks and equation-derived SVGs. No chapter prose."""
from pathlib import Path
from fractions import Fraction as F
import math,json,platform,hashlib
import sympy as s
R=Path(__file__).resolve().parents[1]
out={'environment':{'python':platform.python_version(),'sympy':s.__version__},'units':{'bose_wavelength':'international angstrom, vacuum as described by paper','bose_wavenumber':'cm^-1','figure_angle':'radian','zeeman_x':'h Delta nu/(mu_B B)','strength':'s0=|D_r|^2/3'},'tolerances':{'symbolic':'exact','render_coordinate':'1e-9 for inverse-mapped defining points'},'seed':'deterministic'}
sx=s.Matrix([[0,1],[1,0]]);sy=s.Matrix([[0,-s.I],[s.I,0]]);sz=s.diag(1,-1);sig=[sx,sy,sz]
res=[]
for i in range(3):
 for j in range(3):
  val=sig[i]*sig[j]-(s.eye(2) if i==j else s.zeros(2))
  for k in range(3):val-=s.I*s.LeviCivita(i,j,k)*sig[k]
  assert val==s.zeros(2);res.append(str(val))
out['pauli_nine_products_zero']=True
checks=[]
for l in range(9):
 for M2 in range(-2*l-1,2*l+2,2):
  M=s.Rational(M2,2);A=s.sqrt((l+M+s.Rational(1,2))/(2*l+1));B=s.sqrt((l-M+s.Rational(1,2))/(2*l+1))
  if abs(M)==l+s.Rational(1,2):continue
  C=s.sqrt((l+s.Rational(1,2))**2-M**2);K=s.Matrix([[M-s.Rational(1,2),C],[C,-M-s.Rational(1,2)]])
  V=s.Matrix([[A,-B],[B,A]])
  assert s.simplify(V.T*V)==s.eye(2)
  assert s.simplify(V.T*K*V)==s.diag(l,-l-1)
  checks.append([l,str(M)])
out['cg_block_count']=len(checks);out['cg_l_range']=[0,8]
# Exact sticks, generated from product probabilities rather than a copied table.
sticks=[]
for j in (F(1,2),F(3,2)):
 gj=F(2,3) if j==F(1,2) else F(4,3)
 for M2 in range(-int(2*j),int(2*j)+1,2):
  M=F(M2,2);A2=(F(3,2)+M)/3;B2=(F(3,2)-M)/3
  for mf,w in ((F(1,2),A2 if j==F(3,2) else B2),(F(-1,2),B2 if j==F(3,2) else A2)):
   if w:
    x=gj*M-2*mf;k=mf-M
    assert abs(k)<=1
    sticks.append({'j':str(j),'Mi':str(M),'Mf':str(mf),'k':str(k),'x':str(x),'strength':str(w)})
 for M2 in range(-int(2*j),int(2*j)+1,2):
  assert sum(F(z['strength']) for z in sticks if z['j']==str(j) and z['Mi']==str(F(M2,2)))==1
out['zeeman_sticks']=sticks
pairs=[('2351',F('2351.40'),F('2351.54'),F('2.50')),('2175',F('2175.72'),F('2175.84'),F('2.64')),('2126',F('2126.30'),F('2126.42'),F('2.66')),('2056',F('2056.65'),F('2056.77'),F('2.60')),('2033',F('2033.23'),F('2033.34'),F('2.66'))]
bose=[]
for label,a,b,p in pairs:
 val=10**8*(1/a-1/b);r=F('0.005')
 lo=10**8*(1/(a+r)-1/(b-r));hi=10**8*(1/(a-r)-1/(b+r))
 bose.append({'label':label,'lambda_a':str(a),'lambda_b':str(b),'printed_cm1':str(p),'computed_cm1':float(val),'rounding_interval_cm1':[float(lo),float(hi)],'printed_inside_rounding_interval':lo<=p<=hi})
out['core_factor_model']=[{'element':name,'Z_eff':z,'alpha_model':'1/137','computed_y':math.sqrt(1-(z/137)**2),'source_y':printed} for name,z,printed in [('Ba',55,.924),('Hg',79,.817),('Tl',80,.812)]]
out['bose_pairs']=bose;out['rounding_status']='conditional interval if each displayed wavelength is nearest 0.01 A; not measured uncertainty'
# Starred source table entries explicitly transcribed from actual P147 image.
out['bose_starred_A']=['3110.91','3019.54','3019.33','2738.08']
out['bose_band_edges_A']=[2474.2,2446.0,2419.2,2325.1,2299.4,2285.8,2260.8,2238.3,2221.7,2189.0]
out['bose_band_fine_structure_marked_A']=[2446.0,2419.2,2325.1,2299.4,2189.0]
# Nonorthogonal two-state wedge test and Gram determinant identity.
z=s.symbols('z',real=True);G=s.Matrix([[1,z],[z,1]])
out['two_wedge_norm2']='1-|<f,g>|^2 for unit f,g';assert G.det()==1-z*z
# SVG helpers. Explicit viewboxes, data coordinates retained in manifest.
C={'bg':'#101820','grid':'#42505e','text':'#e5edf4','blue':'#66c7ff','gold':'#ffca73'}
def head(w,h):return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img"><rect width="{w}" height="{h}" fill="{C["bg"]}"/><g font-family="Arial,sans-serif" font-size="15" fill="{C["text"]}">']
def text(x,y,t,anchor='start'):return f'<text x="{x}" y="{y}" text-anchor="{anchor}">{t}</text>'
def line(x,y,X,Y,col,width=1):return f'<line x1="{x}" y1="{y}" x2="{X}" y2="{Y}" stroke="{col}" stroke-width="{width}"/>'
q=head(760,380);x0,x1,y0,y1=65,725,65,315
X=lambda a:x0+(x1-x0)*a/(4*math.pi)
Y=lambda b:y1-(y1-y0)*(b+1)/2
q+=[text(65,27,'Spinor amplitude and spin-vector component under a y rotation')]
for v in (-1,0,1):q+=[line(x0,Y(v),x1,Y(v),C['grid']),text(54,Y(v)+5,str(v),'end')]
for k,t in enumerate(('0','π','2π','3π','4π')):q+=[line(X(k*math.pi),y0,X(k*math.pi),y1,C['grid']),text(X(k*math.pi),340,t,'middle')]
curves=[]
for freq,col,name in ((.5,C['blue'],'cos(θ/2), overlap amplitude'),(1,C['gold'],'cos(θ), spin z component')):
 points=[(4*math.pi*k/800,math.cos(freq*4*math.pi*k/800)) for k in range(801)]
 coords=' '.join(f'{X(a):.6f},{Y(b):.6f}' for a,b in points)
 q+=[f'<polyline points="{coords}" fill="none" stroke="{col}" stroke-width="2.4"/>']
 curves.append({'name':name,'frequency':freq,'samples':801,'x':[a for a,b in points],'y':[b for a,b in points]})
q+=[text(390,368,'Rotation angle θ (radians)','middle'),text(90,49,'Blue: overlap amplitude'),text(405,49,'Gold: spin z component'),'</g></svg>']
p=R/'figures/ch19-rotation.svg';p.write_text('\n'.join(q),encoding='utf-8')
q=head(760,620);q+=[text(60,27,'Weak-field dipole strengths: P doublets → S lower state')]
for row,j in enumerate(('1/2','3/2')):
 base=255+row*270;top=base-170
 xx=lambda x:80+(x+2)*157.5
 yy=lambda y:base-150*y
 q+=[text(80,top-15,'Upper j = '+j)]
 for v in (0,F(1,3),F(2,3),1):q+=[line(80,yy(float(v)),710,yy(float(v)),C['grid']),text(68,yy(float(v))+5,str(v),'end')]
 for v in (-2,-1,0,1,2):q+=[line(xx(v),base,xx(v),base+5,C['text']),text(xx(v),base+25,str(v),'middle')]
 for a in sticks:
  if a['j']!=j:continue
  x=float(F(a['x']));w=float(F(a['strength']));col=C['blue'] if a['k']=='0' else C['gold']
  q+=[line(xx(x),base,xx(x),yy(w),col,4),text(xx(x),yy(w)-9,a['x'],'middle')]
 q+=[text(395,base+52,'Frequency shift x = h Δν / (μB B)','middle')]
q+=[text(80,602,'Blue: k = 0. Gold: |k| = 1. Vertical unit: squared dipole strength / s₀.'),'</g></svg>']
p=R/'figures/ch19-zeeman.svg';p.write_text('\n'.join(q),encoding='utf-8')
manifest={'figures':[{'file':'figures/ch19-rotation.svg','equation':'19.3','coordinate_maps':{'x':[65,725,0,4*math.pi],'y':[315,65,-1,1]},'data':'research/ch19-rotation-data.json','type':'exact analytic curves; double precision samples'},{'file':'figures/ch19-zeeman.svg','equation':'Proposition19.5 table','x_map':[80,710,-2,2],'y_baselines':[255,525],'y_scale':150,'data':'zeeman_sticks in research/ch19-computation-results.json','type':'exact rational finite strengths'}]}
(R/'research/ch19-rotation-data.json').write_text(json.dumps(curves,indent=2))
for item in manifest['figures']:item['sha256']=hashlib.sha256((R/item['file']).read_bytes()).hexdigest()
(R/'research/ch19-figure-manifest.json').write_text(json.dumps(manifest,indent=2))
(R/'research/ch19-computation-results.json').write_text(json.dumps(out,indent=2))
print(json.dumps({'cg_blocks':len(checks),'sticks':len(sticks),'bose':bose,'figures':manifest},indent=2))
