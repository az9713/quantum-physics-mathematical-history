"""Exact finite source-sector invariant basis and total-derivative maps for C61.

Scope: minimal antifield-containing, Lorentz/SU(2)-invariant polynomial
four-form densities of cohomological dimension exactly four and ghost number
0, 1, or 2; plus source-containing vector currents of dimension three and
ghost number 0 or 1. Fields are unshifted real Higgs components. The script
only computes invariant bases and d maps; it does not yet claim an s|d
cohomology result.
"""
from __future__ import annotations

from collections import defaultdict
from itertools import combinations, product
from functools import lru_cache
import json
from pathlib import Path
import sympy as sp

OUT = Path(__file__).with_name("ch61-antifield-basis-luna-certificate.json")

def eps(a: int, b: int, c: int) -> int:
    return int(sp.LeviCivita(a, b, c))

def realify(m: sp.Matrix) -> sp.Matrix:
    out = sp.zeros(4)
    for i, j in product(range(2), repeat=2):
        z = m[i, j]
        out[2*i, 2*j] = sp.re(z)
        out[2*i, 2*j+1] = -sp.im(z)
        out[2*i+1, 2*j] = sp.im(z)
        out[2*i+1, 2*j+1] = sp.re(z)
    return out

I = sp.I
pauli = [sp.Matrix([[0,1],[1,0]]), sp.Matrix([[0,-I],[I,0]]), sp.Matrix([[1,0],[0,-1]])]
J = [realify(-I*p/2) for p in pauli]
A = [sp.Matrix(3,3,lambda b,c:-eps(a,b,c)) for a in range(3)]

# Universal key: (sorted even jets, sorted odd jets); jet=(species, component, derivatives).
# Components: W/KW=(adjoint, vector), phi/Kphi=(real doublet), c/L=(adjoint).
SPECIES = ("W", "phi", "c", "KW", "Kphi", "L", "v")
DIM = {"W":1,"phi":1,"c":0,"KW":3,"Kphi":3,"L":4,"v":1}
GH = {"W":0,"phi":0,"c":1,"KW":-1,"Kphi":-1,"L":-2,"v":0}
ODD = {"c","KW","Kphi"}

def key_jet(species, component, deriv=()):
    return (species, tuple(component), tuple(sorted(deriv)))

def canonical(factors):
    even, odd = [], []
    for jet in factors:
        (odd if jet[0] in ODD else even).append(jet)
    even.sort()
    if len(set(odd)) != len(odd):
        return None, 0
    inv = sum(odd[i] > odd[j] for i in range(len(odd)) for j in range(i+1,len(odd)))
    odd.sort()
    return (tuple(even), tuple(odd)), (-1)**inv

def expand_c_choices(n, max_derivs):
    """All distinct odd c-jet subsets with exactly n ghosts and <=max_derivs derivatives."""
    jets = [key_jet("c",(a,),()) for a in range(3)]
    if max_derivs:
        jets += [key_jet("c",(a,),(mu,)) for a in range(3) for mu in range(4)]
    for inds in combinations(jets,n):
        nd = sum(len(j[2]) for j in inds)
        if nd <= max_derivs:
            yield inds, nd

def source_jet_options():
    for a,mu in product(range(3),range(4)):
        yield key_jet("KW",(a,mu),()),3,-1
        for nu in range(4):
            yield key_jet("KW",(a,mu),(nu,)),4,-1
    for Aidx in range(4):
        yield key_jet("Kphi",(Aidx,),()),3,-1
        for nu in range(4):
            yield key_jet("Kphi",(Aidx,),(nu,)),4,-1
    for a in range(3):
        yield key_jet("L",(a,),()),4,-2

def raw_density_blocks():
    blocks = defaultdict(set)
    for src, sd, sgh in source_jet_options():
        for gh in (-1,0,1,2):
            nc = gh-sgh
            if nc < 0:
                continue
            rem = 4-sd
            if rem < 0:
                continue
            # Dimension remainder is either zero or one. If one, allocate it to
            # one W/phi field, one first derivative on a ghost, or the singlet v.
            allocations = []
            if rem == 0:
                allocations.append(((),0,"none"))
            elif rem == 1:
                allocations.append(((),1,"W"))
                allocations.append(((),1,"phi"))
                allocations.append(((),1,"v"))
                allocations.append(((),0,"ghost-derivative"))
            for _, field_dim, alloc in allocations:
                max_c_derivs = rem-field_dim
                if max_c_derivs < 0:
                    continue
                for ghosts, nd in expand_c_choices(nc,max_c_derivs):
                    if nd != max_c_derivs:
                        continue
                    field_options = [()]
                    if alloc == "W":
                        field_options = [(key_jet("W",(a,mu),()),) for a,mu in product(range(3),range(4))]
                    elif alloc == "phi":
                        field_options = [(key_jet("phi",(a,),()),) for a in range(4)]
                    elif alloc == "v":
                        field_options = [(key_jet("v",(),()),)]
                    for extra in field_options:
                        key, sign = canonical((src,)+tuple(ghosts)+tuple(extra))
                        if key is not None:
                            # Separate combinatorial blocks by source species/derivative,
                            # extra field type and ghost derivative count.
                            block=(gh,src[0],len(src[2]),alloc,nd)
                            blocks[block].add(key)
    return {k:sorted(v) for k,v in blocks.items()}

def raw_current_blocks():
    # Dimension-three source currents; attach one free vector index to each component.
    blocks=defaultdict(set)
    for src,sd,sgh in source_jet_options():
        if sd>3: continue
        for gh in (0,1,2):
            nc=gh-sgh
            if nc<0: continue
            rem=3-sd
            if rem<0: continue
            for ghosts,nd in expand_c_choices(nc,rem):
                if nd!=rem: continue
                for free_mu in range(4):
                    key,sgn=canonical((src,)+tuple(ghosts))
                    if key is not None:
                        blocks[(gh,src[0],len(src[2]),nd)].add((free_mu,key))
    return {k:sorted(v) for k,v in blocks.items()}

@lru_cache(None)
def jet_action(jet, su2=None, lorentz=None):
    species, comp, deriv = jet
    ans=[]
    # Internal representation action.
    if su2 is not None and species in {"W","c","KW","L"}:
        color=comp[0]
        for new in range(3):
            z=A[su2][new,color]
            if z:
                nc=(new,)+comp[1:]
                ans.append((key_jet(species,nc,deriv),z))
    elif su2 is not None and species in {"phi","Kphi"}:
        old=comp[0]
        for new in range(4):
            z=J[su2][new,old]
            if z:
                ans.append((key_jet(species,(new,),deriv),z))
    # SO(4) vector actions on W/KW Lorentz indices and every derivative slot.
    if lorentz is not None and species not in {"v"}:
        x,y=lorentz
        R=sp.zeros(4)
        R[x,y]=1;R[y,x]=-1
        factors=[]
        if species in {"W","KW"}:
            pos=1
            vals=[]
            for new in range(4):
                if R[new,comp[pos]]:
                    nc=list(comp);nc[pos]=new
                    vals.append((key_jet(species,nc,deriv),R[new,comp[pos]]))
            factors.append(vals)
        else:
            factors.append([])
        for di,old in enumerate(deriv):
            vals=[]
            for new in range(4):
                if R[new,old]:
                    nd=list(deriv);nd[di]=new
                    vals.append((key_jet(species,comp,nd),R[new,old]))
            factors.append(vals)
        for vals in factors:
            ans.extend(vals)
    return ans

@lru_cache(None)
def apply_generator(key, su2=None, lorentz=None, free_index=None):
    even,odd=key
    factors=list(even)+list(odd)
    out=defaultdict(lambda: sp.S.Zero)
    for i,jet in enumerate(factors):
        for repl,z in jet_action(jet,su2,lorentz):
            repl_factors=factors.copy();repl_factors[i]=repl
            new,sgn=canonical(repl_factors)
            if new is not None: out[new]+=z*sgn
    if free_index is not None and lorentz is not None:
        x,y=lorentz;R=sp.zeros(4);R[x,y]=1;R[y,x]=-1
        fi,key2=free_index
        for new in range(4):
            if R[new,fi]:out[(new,key2)]+=R[new,fi]
    return {k:v for k,v in out.items() if v}

def invariant_kernel(keys, vector=False):
    ix={k:i for i,k in enumerate(keys)}
    mats=[]
    for a in range(3): mats.append(("su2",a,None))
    for x,y in combinations(range(4),2): mats.append(("lorentz",None,(x,y)))
    rows=[]
    for typ,a,lr in mats:
        M=sp.zeros(len(keys),len(keys))
        for col,key in enumerate(keys):
            if vector:
                free,key0=key
                imgs=apply_generator(key0,su2=a if typ=="su2" else None,lorentz=lr if typ=="lorentz" else None)
                for k,z in imgs.items():
                    assert (free,k) in ix, ("vector generator escaped raw block",typ,a,lr,(free,k))
                    M[ix[(free,k)],col]+=z
                if typ=="lorentz":
                    x,y=lr;R=sp.zeros(4);R[x,y]=1;R[y,x]=-1
                    for new in range(4):
                        if R[new,free]:
                            assert (new,key0) in ix, ("free-index generator escaped raw block",(new,key0))
                            M[ix[(new,key0)],col]+=R[new,free]
            else:
                imgs=apply_generator(key,su2=a if typ=="su2" else None,lorentz=lr if typ=="lorentz" else None)
                for k,z in imgs.items():
                    assert k in ix, ("scalar generator escaped raw block",typ,a,lr,k)
                    M[ix[k],col]+=z
            # The generator must preserve the complete raw basis.
        rows.append(M)
    stacked=sp.Matrix.vstack(*rows) if rows else sp.zeros(0,len(keys))
    basis=stacked.nullspace()
    return stacked,basis

def poly_to_json(poly):
    out=[]
    for (even,odd),co in sorted(poly.items()):
        out.append({"even_jets":[[s,list(c),list(d)] for s,c,d in even],
                    "odd_jets":[[s,list(c),list(d)] for s,c,d in odd],
                    "coefficient":str(co)})
    return out

def vector_to_poly(keys,vec):
    return {k:sp.factor(vec[i]) for i,k in enumerate(keys) if vec[i]}

def derivative(poly,mu):
    out=defaultdict(lambda: sp.S.Zero)
    for (even,odd),co in poly.items():
        factors=list(even)+list(odd)
        for i,j in enumerate(factors):
            if j[0]=="v": continue
            repl=key_jet(j[0],j[1],j[2]+(mu,))
            fs=factors.copy();fs[i]=repl
            k,sgn=canonical(fs)
            if k is not None:out[k]+=co*sgn
    return {k:v for k,v in out.items() if v}

def divergence(vector_poly):
    out=defaultdict(lambda: sp.S.Zero)
    for (mu,key),co in vector_poly.items():
        for k,v in derivative({key:co},mu).items():out[k]+=v
    return {k:v for k,v in out.items() if v}

def project_exact(target_keys,target_basis,polys):
    target=[vector_to_poly(target_keys,v) for v in target_basis]
    allkeys=sorted(set().union(*(set(p) for p in target+polys)))
    ix={k:i for i,k in enumerate(allkeys)}
    T=sp.zeros(len(allkeys),len(target));P=sp.zeros(len(allkeys),len(polys))
    for j,p in enumerate(target):
        for k,v in p.items():T[ix[k],j]=v
    for j,p in enumerate(polys):
        for k,v in p.items():P[ix[k],j]=v
    # Solve exact coordinates and verify full polynomial equality.
    gram=T.T*T
    coords=gram.inv()*T.T*P if target else sp.zeros(0,len(polys))
    assert T*coords==P
    return coords

def main():
    density=raw_density_blocks()
    current=raw_current_blocks()
    dens_records=[];curr_records=[];all_dens_by_gh=defaultdict(list);all_curr_by_gh=defaultdict(list)
    for block,keys in sorted(density.items(),key=str):
        gh=block[0]
        M,B=invariant_kernel(keys)
        polys=[vector_to_poly(keys,v) for v in B]
        all_dens_by_gh[gh]+=polys
        dens_records.append({"block":list(block),"raw_dimension":len(keys),"generator_matrix_shape":list(M.shape),"generator_rank":M.rank(),"invariant_dimension":len(B),"basis": [poly_to_json(p) for p in polys]})
    for block,keys in sorted(current.items(),key=str):
        gh=block[0]
        M,B=invariant_kernel(keys,vector=True)
        polys=[]
        for v in B:
            p={k:sp.factor(v[i]) for i,k in enumerate(keys) if v[i]}
            polys.append(p)
        all_curr_by_gh[gh]+=polys
        curr_records.append({"block":list(block),"raw_dimension":len(keys),"generator_matrix_shape":list(M.shape),"generator_rank":M.rank(),"invariant_dimension":len(B),"basis":[[{"free_lorentz_index":mu,**poly_to_json({key:co})[0]} for (mu,key),co in sorted(p.items())] for p in polys]})
    # The current divergence maps are constructed componentwise. Merge density bases
    # from distinct derivative/source-composition blocks only for the target span.
    # Each vector is kept as an exact component polynomial, and coordinates are
    # computed in the concatenated invariant density basis at the matching ghost number.
    dmaps=[]
    for gh,polys in sorted(all_curr_by_gh.items()):
        divs=[divergence(p) for p in polys]
        target=all_dens_by_gh.get(gh,[])
        allkeys=sorted(set().union(*(set(p) for p in target+divs))) if target+divs else []
        ix={k:i for i,k in enumerate(allkeys)}
        T=sp.zeros(len(allkeys),len(target));P=sp.zeros(len(allkeys),len(divs))
        for j,p in enumerate(target):
            for k,v in p.items():T[ix[k],j]=v
        for j,p in enumerate(divs):
            for k,v in p.items():P[ix[k],j]=v
        if target:
            coords=(T.T*T).inv()*T.T*P
            assert T*coords==P
        else:
            coords=sp.zeros(0,len(divs));assert P==sp.zeros(len(allkeys),len(divs))
        dmaps.append({"ghost_number":gh,"current_count":len(polys),"density_target_count":len(target),"divergence_matrix":[[str(coords[i,j]) for j in range(coords.cols)] for i in range(coords.rows)],"exact_component_membership":True,"divergences":[poly_to_json(p) for p in divs]})
    out={"schema":"universal jet key: sorted even_jets and sorted odd_jets; jet=[species, component tuple, sorted derivative tuple]; exact rational coefficients; v is a dimension-one invariant parameter token","model":"unshifted real four-component SU(2) doublet, adjoint W,c,K_W,L and doublet phi,K_phi; g!=0, representative g=1","scope":"minimal-antifield-containing exact dimension-four local densities at ghost numbers 0,1,2; source-containing dimension-three vector currents at ghost numbers 0,1,2; invariant basis only and exact current divergence component expansions","not_claimed":["no full s map yet","no quotient by s or d","no H^0 or H^1 claim","no QAP/all-orders claim"],"raw_density_block_count":len(dens_records),"density_blocks":dens_records,"current_blocks":curr_records,"current_divergence_maps":dmaps}
    OUT.write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print("PASS enumerated invariant antifield density blocks",len(dens_records),"and current blocks",len(curr_records))
    print("density invariant dimensions",{g:sum(len(r['basis']) for r in dens_records if r['block'][0]==g) for g in (-1,0,1,2)})

if __name__=="__main__":
    main()
