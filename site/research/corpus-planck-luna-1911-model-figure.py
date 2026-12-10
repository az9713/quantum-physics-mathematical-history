from pathlib import Path
import hashlib, json, platform
out=Path(__file__).resolve().parents[1]/'figures'/'corpus-planck-luna-1911-emission-model.svg'
out.parent.mkdir(parents=True,exist_ok=True)
# Dimensionless, illustrative trajectory for U=n*epsilon+p. Absorption has unit
# slope; selected emission events happen at U/epsilon=2 and reset the oscillator.
x0,y0,dx,dy=100,390,110,88
points=[(0,0),(1,1),(2,2),(2,0),(3,1),(4,2),(4,0),(5,1),(6,2)]
def xy(t,u): return x0+t*dx,y0-u*dy
path=[]
for i,(t,u) in enumerate(points):
    x,y=xy(t,u); path.append(('M' if i==0 or (i in (3,6)) else 'L')+f'{x},{y}')
traj=' '.join(path)
thresholds=[]
for level in (1,2,3):
    y=y0-level*dy
    thresholds.append(f'<line x1="{x0}" y1="{y}" x2="{x0+6*dx}" y2="{y}" class="threshold"/><text x="68" y="{y+5}" class="tick">{level}ε</text>')
# Event markers show the vertical energy loss at the selected threshold crossings.
markers=[]
for t in (2,4):
    x=x0+t*dx
    markers.append(f'<circle cx="{x}" cy="{y0-2*dy}" r="5" class="event"/><path d="M{x+7},{y0-2*dy+6} L{x+7},{y0-8}" class="callout" marker-end="url(#arrow)"/><text x="{x+16}" y="190" class="label">emission: U → 0</text>')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="500" viewBox="0 0 900 500" role="img" aria-labelledby="title desc">
<title id="title">Planck 1911 continuous absorption and threshold emission model</title>
<desc id="desc">Dimensionless oscillator energy rises continuously with time. At selected integer thresholds, emission removes the full current energy and returns the oscillator to zero. Other threshold crossings pass without emission.</desc>
<defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#f2ba64"/></marker></defs>
<style>
text{{font-family:system-ui,Segoe UI,sans-serif;fill:#e8edf3}}.title{{font-size:23px;font-weight:700}}.label{{font-size:15px;fill:#f2ba64}}.tick{{font-size:14px;fill:#b0bdcb;text-anchor:end}}.axis{{stroke:#d0d9e2;stroke-width:2}}.threshold{{stroke:#71808e;stroke-width:1.2;stroke-dasharray:6 6}}.trajectory{{fill:none;stroke:#7dd3c7;stroke-width:4;stroke-linejoin:round;stroke-linecap:round}}.event{{fill:#f2ba64;stroke:#11161c;stroke-width:2}}.callout{{stroke:#f2ba64;stroke-width:1.5;stroke-dasharray:4 3}}.note{{font-size:14px;fill:#b0bdcb}}
</style>
<rect width="900" height="500" rx="14" fill="#11161c"/>
<text x="55" y="48" class="title">Continuous absorption, threshold emission</text>
{''.join(thresholds)}
<line x1="{x0}" y1="{y0}" x2="{x0+6*dx+18}" y2="{y0}" class="axis" marker-end="url(#arrow)"/>
<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0-3*dy-20}" class="axis" marker-end="url(#arrow)"/>
<path d="{traj}" class="trajectory"/>
{''.join(markers)}
<text x="{x0+6*dx}" y="{y0+32}" class="note" text-anchor="end">time, in units ε / absorption-rate</text>
<text x="35" y="210" class="note" text-anchor="middle" transform="rotate(-90 35,210)">oscillator energy U</text>
<text x="120" y="454" class="note">Dashed lines mark nε. At a threshold, emission is possible; the pictured event sequence is illustrative.</text>
</svg>'''
out.write_text(svg,encoding='utf-8')
manifest={'source_equations':'Planck, Zur Hypothese der Quantenemission (1911), printed pp.724-725, equations (2)-(4) and original schematic; all nine paper page images inspected','status':'new explanatory schematic, not source facsimile or data plot','model':'U=n epsilon+p; constant positive absorption drift; emission may occur only at thresholds n epsilon and removes the oscillator full current energy to U=0','trajectory_points_dimensionless':points,'event_thresholds_n':[2,2],'non_events_n':[1,1,1],'axes':{'horizontal':'t divided by time epsilon/v','vertical':'U/epsilon'},'parameters':{'epsilon':'positive energy unit; scaled to 1','v':'positive absorption rate; time scaled by epsilon/v'},'generator':Path(__file__).name,'output':out.name,'output_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'python':platform.python_version()}
(Path(__file__).resolve().parent/'corpus-planck-luna-1911-model-figure-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
print(json.dumps(manifest,indent=2))
