from pathlib import Path
import hashlib,json
# Geometry is schematic; arrows carry four-momentum orientation, not physical trajectories.
svg='''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="430" viewBox="0 0 900 430" role="img" aria-labelledby="title desc">
<title id="title">The two tree-level Compton attachments</title><desc id="desc">Two oriented electron lines with an incoming photon k and outgoing photon k prime. The internal electron momenta are p plus k and p minus k prime.</desc>
<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#17233a"/></marker><marker id="photon" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#a23d20"/></marker></defs>
<rect width="900" height="430" fill="#faf8f1"/><g font-family="Arial,sans-serif" fill="#17233a"><text x="30" y="32" font-size="23" font-weight="bold">Two attachments; one coherent amplitude</text><text x="30" y="56" font-size="16">Arrows label momentum flow. Lines are not trajectories or a time sequence.</text>
<text x="38" y="111" font-size="19">(a)</text><text x="38" y="293" font-size="19">(b)</text>
<g stroke="#17233a" stroke-width="3" fill="none" marker-end="url(#arrow)"><path d="M 95 152 L 295 152"/><path d="M 300 152 L 495 152"/><path d="M 500 152 L 700 152"/><path d="M 95 337 L 295 337"/><path d="M 300 337 L 495 337"/><path d="M 500 337 L 700 337"/></g>
<g stroke="#a23d20" stroke-width="3" stroke-dasharray="8 6" fill="none" marker-end="url(#photon)"><path d="M 202 78 L 297 149"/><path d="M 503 149 L 598 78"/><path d="M 297 334 L 202 263"/><path d="M 598 263 L 503 334"/></g>
<g fill="#17233a"><circle cx="300" cy="152" r="6"/><circle cx="500" cy="152" r="6"/><circle cx="300" cy="337" r="6"/><circle cx="500" cy="337" r="6"/></g>
<g font-size="20"><text x="165" y="140">p</text><text x="360" y="140">q = p + k</text><text x="620" y="140">p′</text><text x="165" y="325">p</text><text x="350" y="325">r = p − k′</text><text x="620" y="325">p′</text><text x="167" y="71" fill="#a23d20">k in</text><text x="598" y="71" fill="#a23d20">k′ out</text><text x="150" y="256" fill="#a23d20">k′ out</text><text x="602" y="256" fill="#a23d20">k in</text></g>
<g font-size="17"><text x="308" y="183">p + k = q</text><text x="508" y="183">q − k′ = p′</text><text x="307" y="369">p − k′ = r</text><text x="508" y="369">r + k = p′</text></g>
<text x="30" y="411" font-size="16">Solid: electron line. Dashed: photon. Both attachments contribute at order g².</text></g></svg>'''
p=Path('book/figures/ch44-compton-diagrams.svg');p.write_text(svg,encoding='utf8');print('svg sha256',hashlib.sha256(p.read_bytes()).hexdigest())
# Algebraic routing checks: formal coefficient vectors indexed by p,k,k-prime.
p0=(1,0,0);k=(0,1,0);kp=(0,0,1);add=lambda a,b:tuple(x+y for x,y in zip(a,b));sub=lambda a,b:tuple(x-y for x,y in zip(a,b));q=add(p0,k);r=sub(p0,kp);out=sub(q,kp);assert out==add(r,k)
print('p+k-kprime = (p-kprime)+k:',out,'relative to (p,k,kprime)')
