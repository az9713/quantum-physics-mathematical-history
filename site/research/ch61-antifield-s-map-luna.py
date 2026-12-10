"""Exact component s maps for the minimal-antifield C61 source blocks.

The source bases are produced by ch61-antifield-basis-luna.py. This companion
implements the source-left linearized Slavnov differential in the g=1,
unshifted-real-Higgs convention. It records component expansions and checks
s^2 on all undifferentiated minimal generators. It makes no full cohomology
claim; target quotient assembly is a separate step.
"""
from __future__ import annotations
from collections import defaultdict
from itertools import combinations_with_replacement, product
from pathlib import Path
import json, runpy
import sympy as sp

HERE=Path(__file__).parent
BASE=runpy.run_path(str(HERE/"ch61-antifield-basis-luna.py"))
CERT=json.loads((HERE/"ch61-antifield-basis-luna-certificate.json").read_text(encoding="utf-8"))
J=BASE["J"]

def canon(factors): return BASE["canonical"](factors)
def jet(species,comp,der=()): return BASE["key_jet"](species,comp,der)
def trim(p): return {k:sp.expand(v) for k,v in p.items() if sp.expand(v)!=0}
def addp(a,b,scale=1):
    out=defaultdict(lambda:sp.S.Zero)
    for k,v in a.items():out[k]+=v
    for k,v in b.items():out[k]+=scale*v
    return trim(out)
def accum(a,b,scale=1):
    z=addp(a,b,scale);a.clear();a.update(z);return a
def scalep(a,c): return trim({k:sp.expand(c*v) for k,v in a.items()})
def one(): return {((),()):sp.S.One}
def var(species,comp,der=()): return {( (jet(species,comp,der),),() ):sp.S.One} if species not in BASE["ODD"] else {((),(jet(species,comp,der),)):sp.S.One}
def mul(a,b):
    out=defaultdict(lambda:sp.S.Zero)
    for (ea,oa),ca in a.items():
      for (eb,ob),cb in b.items():
        key,sgn=canon(list(ea)+list(oa)+list(eb)+list(ob))
        if key is not None:out[key]+=ca*cb*sgn
    return trim(out)
def dmu(p,mu):
    out=defaultdict(lambda:sp.S.Zero)
    for (ev,od),coef in p.items():
      for i,j in enumerate(list(ev)+list(od)):
        if j[0]=="v":continue
        fac=list(ev)+list(od);fac[i]=jet(j[0],j[1],j[2]+(mu,))
        key,sgn=canon(fac)
        if key is not None:out[key]+=coef*sgn
    return trim(out)
def multi_d(p,der):
    for mu in der:p=dmu(p,mu)
    return p
def partial_even(p,species,comp,der=()):
    target=jet(species,comp,der);out=defaultdict(lambda:sp.S.Zero)
    for (ev,od),coef in p.items():
      count=ev.count(target)
      if not count:continue
      fs=list(ev)+list(od);fs.remove(target);key,sgn=canon(fs)
      if key is not None:out[key]+=coef*count*sgn
    return trim(out)

lam,v=sp.symbols("lambda v")
def build_eoms():
    F={};Dphi={}
    for a,mu,nu in product(range(3),range(4),range(4)):
      p=addp(multi_d(var("W",(a,nu)),(mu,)),multi_d(var("W",(a,mu)),(nu,)),-1)
      for b,c in product(range(3),repeat=2):
       e=BASE["eps"](a,b,c)
       if e:p=addp(p,mul(var("W",(b,mu)),var("W",(c,nu))),e)
      F[a,mu,nu]=p
    for mu,Ai in product(range(4),range(4)):
      p=multi_d(var("phi",(Ai,)),(mu,))
      for a,Bi in product(range(3),range(4)):
       if J[a][Ai,Bi]:p=addp(p,mul(var("W",(a,mu)),var("phi",(Bi,))),J[a][Ai,Bi])
      Dphi[mu,Ai]=p
    Lagr=defaultdict(lambda:sp.S.Zero)
    for a,mu,nu in product(range(3),range(4),range(4)):
      accum(Lagr,scalep(mul(F[a,mu,nu],F[a,mu,nu]),sp.Rational(-1,4)))
    for mu,Ai in product(range(4),range(4)):
      accum(Lagr,scalep(mul(Dphi[mu,Ai],Dphi[mu,Ai]),sp.Rational(1,2)))
    rho=defaultdict(lambda:sp.S.Zero)
    for Ai in range(4):accum(rho,mul(var("phi",(Ai,)),var("phi",(Ai,))))
    rho=addp(rho,one(),-v**2)
    accum(Lagr,scalep(mul(rho,rho),-lam/4))
    Lagr=trim(Lagr)
    EW={};Ephi={}
    for a,nu in product(range(3),range(4)):
      e=partial_even(Lagr,"W",(a,nu))
      for mu in range(4):e=addp(e,dmu(partial_even(Lagr,"W",(a,nu),(mu,)),mu),-1)
      EW[a,nu]=trim(e)
    for Ai in range(4):
      e=partial_even(Lagr,"phi",(Ai,))
      for mu in range(4):e=addp(e,dmu(partial_even(Lagr,"phi",(Ai,),(mu,)),mu),-1)
      Ephi[Ai]=trim(e)
    return trim(Lagr),EW,Ephi

Lagr,EW,Ephi=build_eoms()

def sbase(species,comp):
    out=defaultdict(lambda:sp.S.Zero)
    if species=="W":
      a,mu=comp
      accum(out,dmu(var("c",(a,)),mu))
      for b,c in product(range(3),repeat=2):
       e=BASE["eps"](a,b,c)
       if e:accum(out,mul(var("W",(b,mu)),var("c",(c,))),e)
    elif species=="phi":
      Ai=comp[0]
      for a,Bi in product(range(3),range(4)):
       if J[a][Ai,Bi]:accum(out,mul(var("phi",(Bi,)),var("c",(a,))),-J[a][Ai,Bi])
    elif species=="c":
      a=comp[0]
      for b,c in product(range(3),repeat=2):
       e=BASE["eps"](a,b,c)
       if e:accum(out,mul(var("c",(b,)),var("c",(c,))),-sp.Rational(1,2)*e)
    elif species=="KW":
      a,mu=comp;out.update(EW[a,mu])
      for b,c in product(range(3),repeat=2):
       e=BASE["eps"](a,b,c)
       if e:accum(out,mul(var("KW",(b,mu)),var("c",(c,))),-e)
    elif species=="Kphi":
      Ai=comp[0];out.update(Ephi[Ai])
      for a,Bi in product(range(3),range(4)):
       if J[a][Ai,Bi]:accum(out,mul(var("Kphi",(Bi,)),var("c",(a,))),J[a][Ai,Bi])
    elif species=="L":
      a=comp[0]
      out.update(dmu(var("KW",(a,0)),0))
      for mu in range(1,4):accum(out,dmu(var("KW",(a,mu)),mu))
      # Adjoint source term from the coefficient-left derivative of K_W[W,c].
      for b,c,mu in product(range(3),range(3),range(4)):
       e=BASE["eps"](b,c,a)
       if e:accum(out,mul(var("KW",(b,mu)),var("W",(c,mu))),-e)
      # Scalar source term K_phi J_a phi.
      for Ai,Bi in product(range(4),repeat=2):
       if J[a][Ai,Bi]:accum(out,mul(var("Kphi",(Ai,)),var("phi",(Bi,))),J[a][Ai,Bi])
      # Even ghost source: +epsilon^{abc} L^b c^c.
      for b,c in product(range(3),repeat=2):
       e=BASE["eps"](a,b,c)
       if e:accum(out,mul(var("L",(b,)),var("c",(c,))),e)
    elif species=="v":
      return {}
    # Apply the source jet's commuting derivatives to the base transformation.
    return multi_d(trim(out),())

def sjet(j):
    p=sbase(j[0],j[1])
    return multi_d(p,j[2])

def smonomial(key):
    ev,od=key;factors=list(ev)+list(od);out=defaultdict(lambda:sp.S.Zero)
    odd_before=0
    for i,f in enumerate(factors):
      sign=(-1)**odd_before
      for repl,coef in sjet(f).items():
       rev,rod=repl;newf=factors[:i]+list(rev)+list(rod)+factors[i+1:]
       k,sgn=canon(newf)
       if k is not None:out[k]+=sign*coef*sgn
      if f[0] in BASE["ODD"]:odd_before+=1
    return trim(out)

def sdensity(poly):
    out=defaultdict(lambda:sp.S.Zero)
    for k,coef in poly.items():
      for q,z in smonomial(k).items():out[q]+=coef*z
    return trim(out)

def poly_from_json(terms):
    out=defaultdict(lambda:sp.S.Zero)
    for t in terms:
      ev=tuple((j[0],tuple(j[1]),tuple(j[2])) for j in t["even_jets"])
      od=tuple((j[0],tuple(j[1]),tuple(j[2])) for j in t["odd_jets"])
      out[(ev,od)]+=sp.Rational(t["coefficient"])
    return trim(out)

def load_basis(gh):
    result=[]
    for rec in CERT["density_blocks"]:
      if rec["block"][0]==gh:
       for col in rec["basis"]:result.append(poly_from_json(col))
    return result
def load_current_basis(gh):
    result=[]
    for rec in CERT["current_blocks"]:
      if rec["block"][0]==gh:
       for col in rec["basis"]:
        p=defaultdict(lambda:sp.S.Zero)
        for t in col:
          key=(tuple((j[0],tuple(j[1]),tuple(j[2])) for j in t["even_jets"]),tuple((j[0],tuple(j[1]),tuple(j[2])) for j in t["odd_jets"]))
          p[(t["free_lorentz_index"],key)]+=sp.Rational(t["coefficient"])
        result.append(trim(p))
    return result
def basis_labels(kind,gh):
    records=CERT["density_blocks"] if kind=="density" else CERT["current_blocks"]
    labels=[]
    for rec in records:
      if rec["block"][0]==gh:
       for i,_ in enumerate(rec["basis"]):labels.append({"block":rec["block"],"basis_index_within_block":i})
    return labels

def source_part(p):
    return {k:z for k,z in p.items() if any(j[0] in {"KW","Kphi","L"} for j in k[0]+k[1])}
def field_part(p):
    return {k:z for k,z in p.items() if not any(j[0] in {"KW","Kphi","L"} for j in k[0]+k[1])}
def left_contract_c(p,a):
    out=defaultdict(lambda:sp.S.Zero)
    for (ev,od),coef in p.items():
      before=0
      for i,j in enumerate(od):
       if j==jet("c",(a,),()):
        fs=list(ev)+list(od[:i]+od[i+1:]);k,sgn=canon(fs)
        if k is not None:out[k]+=coef*((-1)**before)*sgn
       before+=1
    return trim(out)
def lie_jet(j,a):
    species,comp,der=j;out=defaultdict(lambda:sp.S.Zero)
    if species in {"W","c","L"}:
      for n in range(3):
       z=-BASE["A"][a][comp[0],n]
       if z:out[jet(species,(n,)+comp[1:],der)]+=z
    elif species=="KW":
      for n in range(3):
       z=-BASE["A"][a][comp[0],n]
       if z:out[jet(species,(n,)+comp[1:],der)]+=z
    elif species=="phi":
      for n in range(4):
       z=-J[a][comp[0],n]
       if z:out[jet(species,(n,),der)]+=z
    elif species=="Kphi":
      for n in range(4):
       z=-J[a][comp[0],n]
       if z:out[jet(species,(n,),der)]+=z
    ans=defaultdict(lambda:sp.S.Zero)
    for q,z in out.items():ans[( (q,),() ) if species not in BASE["ODD"] else ((),(q,))]+=z
    return trim(ans)
def exact_coordinates(target,images):
    keys=sorted(set().union(*(set(p) for p in target+images))) if target+images else []
    ix={k:i for i,k in enumerate(keys)}
    T=sp.zeros(len(keys),len(target));P=sp.zeros(len(keys),len(images))
    for j,p in enumerate(target):
      for k,z in p.items():T[ix[k],j]=z
    for j,p in enumerate(images):
      for k,z in p.items():P[ix[k],j]=z
    if not target:
      assert P==sp.zeros(len(keys),len(images));return sp.zeros(0,len(images))
    C=(T.T*T).inv()*T.T*P
    assert T*C==P
    return C

def assert_zero(p,label):
    p=trim(p)
    assert not p,(label, list(p.items())[:4])

def main():
    bases={gh:load_basis(gh) for gh in (-1,0,1,2)}
    # Check classical BRST nilpotence on all basic fields, ghosts and antifields.
    checks=[]
    for spc,components in [("W",product(range(3),range(4))),("phi",[(i,) for i in range(4)]),("c",[(i,) for i in range(3)]),("KW",product(range(3),range(4))),("Kphi",[(i,) for i in range(4)]),("L",[(i,) for i in range(3)])]:
      for comp in components:
       first=sbase(spc,tuple(comp));second=sdensity(first)
       assert_zero(second,"s^2 on "+spc+str(tuple(comp)))
       checks.append(spc+str(tuple(comp)))
    # Cartan homotopy identity {s, i_a}=L_a, checked in the actual left-source
    # convention on all minimal generator jets through total derivative order 2.
    cartan_checks=0
    for spc,components in [("W",product(range(3),range(4))),("phi",[(i,) for i in range(4)]),("c",[(i,) for i in range(3)]),("KW",product(range(3),range(4))),("Kphi",[(i,) for i in range(4)]),("L",[(i,) for i in range(3)])]:
      for comp in components:
       for order in range(3):
        for der in combinations_with_replacement(range(4),order):
         q=jet(spc,tuple(comp),der);qpoly=var(spc,tuple(comp),der)
         for a in range(3):
          lhs=addp(sdensity(left_contract_c(qpoly,a)),left_contract_c(sjet(q),a))
          rhs=lie_jet(q,a)
          assert lhs==rhs,("Cartan identity failed",spc,comp,der,a,lhs,rhs)
          cartan_checks+=1
    images={}
    for gh in (-1,0,1):
      images[str(gh)]=[sdensity(p) for p in bases[gh]]
    source_maps={}
    for gh in (-1,0,1):
      src_images=[source_part(p) for p in images[str(gh)]]
      C=exact_coordinates([source_part(p) for p in bases[gh+1]],src_images)
      source_maps[str(gh)]={"rows":C.rows,"cols":C.cols,"matrix":[[str(C[i,j]) for j in range(C.cols)] for i in range(C.rows)],"rank":C.rank(),"source_component_membership_exact":True}
    # Check the chain identity s d = d s on the complete source-containing current
    # bases at gh 0 and 1, including source-free EOM pieces of s(current).
    current_chain=[]
    for gh in (0,1):
      for col,p in enumerate(load_current_basis(gh)):
       div=BASE["divergence"](p)
       lhs=sdensity(div)
       sr=defaultdict(lambda:sp.S.Zero)
       for (mu,key),coef in p.items():
        for q,z in smonomial(key).items():sr[(mu,q)]+=coef*z
       rhs=BASE["divergence"](trim(sr))
       assert lhs==rhs,("s d != d s on source current",gh,col)
       current_chain.append({"ghost_number":gh,"column":col,"commutes_exactly":True})
    # The chain property is checked on every enumerated source density, not inferred
    # from a rank count or from the corresponding field-only calculations.
    density_s2_count=0
    for gh in (-1,0,1):
      for img in images[str(gh)]:
       assert_zero(sdensity(img),"s^2 on source density gh="+str(gh))
       density_s2_count+=1
    # Preserve every nonzero image as exact component-key polynomials, including
    # source-free Euler-equation terms and source-containing terms.
    out={"scope":"exact g=1 minimal source-left BV differential on source-invariant densities at cohomological dimension 4, gh -1,0,1 to gh 0,1,2; Euclideanized local component algebra for Lorentz complexification; unshifted real Higgs; symbolic lambda,v coefficients","s_source_convention":{"sW":"∂c+εWc","sphi":"−J_a phi c^a, J=realify(−iσ_a/2)","sc":"−εcc/2","sKW":"E_W−ε K_W c","sKphi":"E_phi+J_a K_phi c^a","sL":"∂_μK_W^{aμ}−ε^{bca}K_W^b W^c+K_phi J_a phi+ε^{abc}L^b c^c"},"action":"−F²/4+(Dphi)²/2−lambda(phi²−v²)²/4, F=dW+W∧W, Dphi=dphi+WJphi","source_density_dimensions":{str(g):len(bases[g]) for g in bases},"source_density_basis_labels":{str(g):basis_labels("density",g) for g in bases},"source_current_dimensions":{str(g):len(load_current_basis(g)) for g in (0,1,2)},"source_current_basis_labels":{str(g):basis_labels("current",g) for g in (0,1,2)},"nilpotence_checked_on_generators":checks,"s_maps_source_component_coordinates":source_maps,"density_s2_checks":density_s2_count,"cartan_identity_checked_generator_jets":cartan_checks,"cartan_identity":"{s,∂_L/∂c^a}=L_a, for g=1 and all minimal generator jets with derivative order at most two","current_chain_checks":current_chain,"s_images":{gh:[[{"even_jets":[[s,list(c),list(d)] for s,c,d in k[0]],"odd_jets":[[s,list(c),list(d)] for s,c,d in k[1]],"coefficient":str(z)} for k,z in sorted(p.items())] for p in cols] for gh,cols in images.items()},"nilpotence_exact":True,"full_cohomology_claim":False,"target_projection":"Exact component expansions include source-free Euler-equation pieces and source-containing pieces. Source-containing images are also projected exactly to the complete source basis at the target ghost number; field-only and source-containing images must be assembled with complete target/current bases before taking the quotient."}
    (HERE/"ch61-antifield-s-map-luna-certificate.json").write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print("PASS exact s images for source density columns",{g:len(v) for g,v in images.items()},"; s² checks",len(checks))

if __name__=="__main__":main()
