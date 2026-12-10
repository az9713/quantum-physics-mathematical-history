import xml.etree.ElementTree as E,re,math,csv,json
from pathlib import Path
r=Path('book/research');data={}
for f, ident, xlo,xhi in [('ch50-figure-spin.svg','line2d_27',0,6),('ch50-figure-annihilation.svg','line2d_37',2,178)]:
 root=E.parse(r/f).getroot();g=next(e for e in root.iter() if e.attrib.get('id')==ident);p=next(e for e in g if e.tag.endswith('path'));vals=[float(z) for z in re.findall(r'[-+]?\d*\.\d+|[-+]?\d+',p.attrib['d'])];xy=list(zip(vals[0::2],vals[1::2]));
 if f.endswith('spin.svg'):
  def fn(x):
   w=[math.exp(x*(m-5)) for m in range(-5,6)];return sum(m*a for m,a in zip(range(-5,6),w))/(5*sum(w))
 else:
  def fn(x):
   a=math.radians(x);r=2-math.cos(a);m=math.sin(a)**2/(r+1/r-math.sin(a)**2);return (1+m*m)/(1-m*m)
 xs=[xlo+(x-xy[0][0])/(xy[-1][0]-xy[0][0])*(xhi-xlo) for x,y in xy];model=[fn(x) for x in xs]; ys=[y for x,y in xy];av=sum(model)/len(model);ay=sum(ys)/len(ys);b=sum((v-av)*(y-ay) for v,y in zip(model,ys))/sum((v-av)**2 for v in model);a=ay-b*av;err=max(abs(a+b*v-y) for v,y in zip(model,ys));data[f]={'path_vertices':len(xy),'max_svg_residual_after_axis_affine_fit':err}
print(json.dumps(data,indent=2));Path('book/reviews/math-ch50-terra-svg-model.json').write_text(json.dumps(data,indent=2))
