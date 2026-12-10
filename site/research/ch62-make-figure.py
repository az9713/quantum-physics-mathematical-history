from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path
import hashlib, json, math, platform

HERE = Path(__file__).resolve().parent
getcontext().prec = 40
W, H = 1100, 620
NAVY = '#172b4d'; GRID = '#d7dce2'; BLUE = '#4477aa'; RED = '#cc6677'; GREEN = '#228833'; PURPLE = '#aa3377'; INK = '#17212b'

def esc(s):
    return (str(s).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;'))

def poly(points, color, width=3, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    pts = ' '.join(f'{x:.2f},{y:.2f}' for x,y in points)
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'

def panel_axes(x0, y0, pw, ph, xticks, yticks, xmin, xmax, ymin, ymax, xfmt, yfmt):
    out=[]
    X=lambda x: x0+(x-xmin)/(xmax-xmin)*pw
    Y=lambda y: y0+ph-(y-ymin)/(ymax-ymin)*ph
    for y in yticks:
        yy=Y(y); out.append(f'<line x1="{x0}" y1="{yy:.2f}" x2="{x0+pw}" y2="{yy:.2f}" stroke="{GRID}"/>')
        out.append(f'<text x="{x0-12}" y="{yy+5:.2f}" text-anchor="end" class="tick">{esc(yfmt(y))}</text>')
    for x in xticks:
        xx=X(x); out.append(f'<line x1="{xx:.2f}" y1="{y0}" x2="{xx:.2f}" y2="{y0+ph}" stroke="{GRID}"/>')
        out.append(f'<text x="{xx:.2f}" y="{y0+ph+27}" text-anchor="middle" class="tick">{esc(xfmt(x))}</text>')
    out.append(f'<path d="M{x0},{y0}V{y0+ph}H{x0+pw}" fill="none" stroke="{NAVY}" stroke-width="2"/>')
    return out,X,Y

# Exact coefficient data for SU(3), with n_f treated as an integer number of massless Dirac flavors.
beta_rows=[]
for nf in range(19):
    value=Fraction(11,1)-Fraction(2*nf,3)
    beta_rows.append({'n_f':nf,'gauge':11,'fermion_exact':str(Fraction(-2*nf,3)),'beta0_exact':str(value),'beta0':float(value)})

# Fixed-n_f illustrative one-loop running; alpha0 is an input, not a measured datum.
Nc=3; nf=5; beta0=Fraction(11*Nc,3)-Fraction(2*nf,3)
mu0=Decimal('10')
alpha0=Decimal('0.18')
ratios=[Decimal('1'),Decimal('1.5'),Decimal('2'),Decimal('3'),Decimal('5'),Decimal('7'),Decimal('10')]
b0d=Decimal(beta0.numerator)/Decimal(beta0.denominator)
pi=Decimal('3.141592653589793238462643383279502884197')
def alpha(qratio):
    return alpha0/(Decimal(1)+(b0d*alpha0/(Decimal(2)*pi))*qratio.ln())
running=[{'Q_over_mu0':str(q),'alpha_s':format(alpha(q),'f')} for q in ratios]

# Plot geometry uses binary64 only; the printed data table above is calculated at 40 decimal digits.
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">',
'<title id="title">One-loop asymptotic freedom coefficient and running coupling</title>',
'<desc id="desc">For SU(3), the gauge contribution to beta zero is 11 and the fermion contribution is minus two thirds times the number of massless Dirac flavors. The total changes sign at sixteen and one half. A second panel shows a fixed five-flavor illustrative one-loop coupling decreasing as Q over mu zero rises from one to ten.</desc>',
'<style>text{font-family:system-ui,Segoe UI,Arial,sans-serif;fill:'+INK+'}.title{font-size:22px;font-weight:700}.ptitle{font-size:18px;font-weight:700}.tick{font-size:13px}.label{font-size:14px}.small{font-size:12px}</style>',
'<rect width="100%" height="100%" fill="#ffffff"/>',
'<defs><clipPath id="clipA"><rect x="85" y="150" width="420" height="300"/></clipPath></defs>',
f'<text x="{W/2}" y="35" text-anchor="middle" class="title">Gauge antiscreening and ultraviolet running</text>']

# Left: exact one-loop coefficient decomposition.
x0,y0,pw,ph=85,150,420,300
els,X,Y=panel_axes(x0,y0,pw,ph,list(range(0,19,3)),[-12,-8,-4,0,4,8,12],0,18,-12,12,str,lambda v:str(v))
svg += [f'<rect x="{X(0):.2f}" y="{y0}" width="{X(16.5)-X(0):.2f}" height="{ph}" fill="#228833" opacity="0.06"/>']
svg += els
svg += ['<g clip-path="url(#clipA)">',
        poly([(X(0),Y(11)),(X(18),Y(11))],BLUE,2,'7 5'),
        poly([(X(0),Y(0)),(X(18),Y(-12))],RED,2,'7 5'),
        poly([(X(0),Y(11)),(X(18),Y(-1))],GREEN,3),
        f'<line x1="{X(16.5):.2f}" y1="{y0}" x2="{X(16.5):.2f}" y2="{y0+ph}" stroke="{PURPLE}" stroke-width="2" stroke-dasharray="5 4"/>',
        *[f'<circle cx="{X(nf):.2f}" cy="{Y(11-2*nf/3):.2f}" r="3.1" fill="{GREEN}"/>' for nf in range(19)],
        f'<circle cx="{X(16.5):.2f}" cy="{Y(0):.2f}" r="5" fill="{PURPLE}"/>',
        '</g>',
        f'<text x="{x0+pw/2}" y="{y0+ph+55}" text-anchor="middle" class="label">n_f (massless Dirac flavors; integer here)</text>',
        f'<text x="22" y="{y0+ph/2}" transform="rotate(-90 22 {y0+ph/2})" text-anchor="middle" class="label">one-loop coefficient beta0</text>',
        f'<text x="{X(16.5)-6:.2f}" y="{Y(0)-12:.2f}" text-anchor="end" class="small">beta0=0 at n_f=16.5</text>',
        f'<text x="{x0}" y="{y0-45}" class="ptitle">SU(3): beta0=11−2n_f/3</text>']
# Legend sits above the plot, clear of the data.
leg=[(BLUE,'gauge: +11'),(RED,'fermions: −2n_f/3'),(GREEN,'total: 11−2n_f/3')]
for i,(c,t) in enumerate(leg):
    xx=x0+12+i*132
    svg += [f'<line x1="{xx}" y1="{y0-16}" x2="{xx+22}" y2="{y0-16}" stroke="{c}" stroke-width="3"/>',f'<text x="{xx+27}" y="{y0-11}" class="small">{esc(t)}</text>']

# Right: solution of the one-loop flow for a fixed illustrative model.
x1,y1,pw1,ph1=625,150,390,300
els,X2,Y2=panel_axes(x1,y1,pw1,ph1,[1,2,5,10],[0,0.05,0.10,0.15,0.20],1,10,0,0.20,lambda x:str(x),lambda v:f'{v:.2f}')
svg += els
pts=[]
for j in range(101):
    x=1+9*j/100
    val=0.18/(1+(23/3*0.18/(2*math.pi))*math.log(x))
    pts.append((X2(x),Y2(val)))
svg += [poly(pts,BLUE,3),f'<circle cx="{X2(1):.2f}" cy="{Y2(.18):.2f}" r="4.5" fill="{BLUE}"/>',
        f'<circle cx="{X2(10):.2f}" cy="{Y2(float(alpha(Decimal(10)))):.2f}" r="4.5" fill="{BLUE}"/>',
        f'<text x="{x1+pw1/2}" y="{y1+ph1+55}" text-anchor="middle" class="label">Q/mu0 (dimensionless)</text>',
        f'<text x="{x1-40}" y="{y1+ph1/2}" transform="rotate(-90 {x1-40} {y1+ph1/2})" text-anchor="middle" class="label">alpha_s(Q)</text>',
        f'<text x="{x1}" y="{y1-45}" class="ptitle">Fixed n_f=5, illustrative input</text>',
        f'<text x="{x1}" y="{y1-22}" class="small">mu0=10 GeV, alpha_s(mu0)=0.18; no threshold matching</text>',
        f'<text x="{W/2}" y="{H-22}" text-anchor="middle" class="small">One-loop curves; fixed active-flavor count. Pedagogical inputs, not experimental data.</text>',
        '</svg>']
svg_text='\n'.join(svg)+'\n'
svg_path=HERE/'ch62-asymptotic-freedom.svg'
svg_path.write_text(svg_text,encoding='utf-8')
svg_sha=hashlib.sha256(svg_path.read_bytes()).hexdigest()
MW,MH=390,930
mobile=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {MW} {MH}" role="img" aria-labelledby="mtitle mdesc">',
         '<title id="mtitle">One-loop asymptotic freedom and running coupling, mobile layout</title>',
         '<desc id="mdesc">Stacked panels show the SU(3) gauge and fermion beta coefficient contributions, followed by an illustrative fixed-five-flavor running coupling.</desc>',
         '<style>text{font-family:system-ui,Segoe UI,Arial,sans-serif;fill:'+INK+'}.title{font-size:18px;font-weight:700}.ptitle{font-size:15px;font-weight:700}.tick{font-size:12px}.label{font-size:12px}.small{font-size:11px}</style>',
         '<rect width="100%" height="100%" fill="#ffffff"/>',
         '<text x="195" y="30" text-anchor="middle" class="title">Gauge antiscreening and running</text>',
         '<text x="20" y="66" class="ptitle">SU(3): beta0=11−2n_f/3</text>']
mx0,my0,mpw,mph=70,95,290,220
els,mX,mY=panel_axes(mx0,my0,mpw,mph,list(range(0,19,3)),[-12,-6,0,6,12],0,18,-12,12,str,lambda v:str(v))
mobile += els + ['<g>']
mobile += [poly([(mX(0),mY(11)),(mX(18),mY(11))],BLUE,2,'6 4'),
           poly([(mX(0),mY(0)),(mX(18),mY(-12))],RED,2,'6 4'),
           poly([(mX(0),mY(11)),(mX(18),mY(-1))],GREEN,3),
           f'<line x1="{mX(16.5):.2f}" y1="{my0}" x2="{mX(16.5):.2f}" y2="{my0+mph}" stroke="{PURPLE}" stroke-width="2" stroke-dasharray="4 3"/>']
mobile += [f'<circle cx="{mX(n):.2f}" cy="{mY(11-2*n/3):.2f}" r="2.8" fill="{GREEN}"/>' for n in range(19)]
mobile += [f'<circle cx="{mX(16.5):.2f}" cy="{mY(0):.2f}" r="4.3" fill="{PURPLE}"/>','</g>',
           f'<text x="{mx0+mpw/2}" y="{my0+mph+47}" text-anchor="middle" class="label">n_f (massless Dirac flavors)</text>',
           f'<text x="22" y="{my0+mph/2}" transform="rotate(-90 22 {my0+mph/2})" text-anchor="middle" class="label">beta0</text>',
           '<text x="360" y="88" text-anchor="end" class="small">zero at n_f=16.5</text>',
           '<line x1="28" y1="392" x2="48" y2="392" stroke="'+BLUE+'" stroke-width="3" stroke-dasharray="6 4"/><text x="54" y="396" class="small">gauge +11</text>',
           '<line x1="160" y1="392" x2="180" y2="392" stroke="'+RED+'" stroke-width="3" stroke-dasharray="6 4"/><text x="186" y="396" class="small">fermions −2n_f/3</text>',
           '<line x1="28" y1="416" x2="48" y2="416" stroke="'+GREEN+'" stroke-width="3"/><text x="54" y="420" class="small">total 11−2n_f/3</text>',
           '<text x="20" y="475" class="ptitle">Fixed n_f=5: illustrative running</text>',
           '<text x="20" y="497" class="small">mu0=10 GeV, alpha_s(mu0)=0.18; no threshold matching</text>']
mx1,my1,mpw1,mph1=70,520,290,220
els,mX2,mY2=panel_axes(mx1,my1,mpw1,mph1,[1,2,5,10],[0,0.05,0.10,0.15,0.20],1,10,0,0.20,str,lambda v:f'{v:.2f}')
mobile += els
mpts=[]
for j in range(101):
    x=1+9*j/100
    value=0.18/(1+(23/3*0.18/(2*math.pi))*math.log(x))
    mpts.append((mX2(x),mY2(value)))
mobile += [poly(mpts,BLUE,3),
           f'<circle cx="{mX2(1):.2f}" cy="{mY2(.18):.2f}" r="4" fill="{BLUE}"/>',
           f'<circle cx="{mX2(10):.2f}" cy="{mY2(float(alpha(Decimal(10)))):.2f}" r="4" fill="{BLUE}"/>',
           f'<text x="{mx1+mpw1/2}" y="{my1+mph1+47}" text-anchor="middle" class="label">Q/mu0 (dimensionless)</text>',
           f'<text x="22" y="{my1+mph1/2}" transform="rotate(-90 22 {my1+mph1/2})" text-anchor="middle" class="label">alpha_s(Q)</text>',
           '<text x="20" y="840" class="small">One-loop illustration, not experimental data.</text>',
           '<text x="20" y="860" class="small">Fixed active-flavor count; threshold matching omitted.</text>',
           '</svg>']
mobile_path=HERE/'ch62-asymptotic-freedom-mobile.svg'
mobile_path.write_text('\n'.join(mobile)+'\n',encoding='utf-8')
mobile_sha=hashlib.sha256(mobile_path.read_bytes()).hexdigest()
result={'figure':'ch62-asymptotic-freedom.svg','svg_sha256':svg_sha,'mobile_figure':'ch62-asymptotic-freedom-mobile.svg','mobile_svg_sha256':mobile_sha,'units':{'n_f':'dimensionless integer count','beta0':'dimensionless','Q_over_mu0':'dimensionless','alpha_s':'dimensionless'},'assumptions':'SU(3), no scalars, massless fixed n_f for beta0; right panel uses fixed n_f=5 and illustrative alpha_s(10 GeV)=0.18 without threshold matching','running_parameters':{'N_c':Nc,'n_f':nf,'beta0_exact':str(beta0),'mu0_GeV':'10','alpha0':'0.18','precision_decimal_digits':getcontext().prec},'beta0_rows':beta_rows,'running_values':running,'environment':{'python':platform.python_version(),'arithmetic':'Fraction exact for coefficient; Decimal 40-digit for listed running values; binary64 for SVG coordinates'}}
(HERE/'ch62-figure-data.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
manifest={k:result[k] for k in ['figure','svg_sha256','mobile_figure','mobile_svg_sha256','units','assumptions','running_parameters','environment']}
(HERE/'ch62-figure-manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({'svg_sha256':svg_sha,'mobile_svg_sha256':mobile_sha,'beta0_n_f_3':beta_rows[3],'beta0_n_f_16':beta_rows[16],'beta0_n_f_17':beta_rows[17],'running_values':running},indent=2))
