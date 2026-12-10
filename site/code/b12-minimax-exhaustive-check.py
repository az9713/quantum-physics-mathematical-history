"""Finite K4 check of the proposed minimax prefix exponent inequality.

This is evidence for a small graph, not a substitute for the proof.
"""
import itertools, json
from functools import lru_cache
import networkx as nx

edges = list(itertools.combinations(range(4), 2))
vertices = set(range(4))

def graph(es, collapse=None):
    g = nx.MultiGraph()
    for i in es:
        u, v = edges[i]
        if collapse is not None:
            u = -1 if u in collapse else u
            v = -1 if v in collapse else v
        g.add_edge(u, v, key=i)
    return g

@lru_cache(None)
def support(es):
    return {v for i in es for v in edges[i]}

@lru_cache(None)
def bridges(es, collapse=None):
    g = graph(es, collapse)
    if not g.edges: return set()
    before = nx.number_connected_components(g)
    result = set()
    for u, v, k in list(g.edges(keys=True)):
        g.remove_edge(u, v, k)
        if nx.number_connected_components(g) > before: result.add(k)
        g.add_edge(u, v, key=k)
    return result

@lru_cache(None)
def onepi(es, collapse=None):
    g = graph(es, collapse)
    return bool(es) and nx.is_connected(g) and not bridges(es, collapse)

@lru_cache(None)
def cycle_vertices(es, collapse=None):
    g = graph(es, collapse)
    return {v for u, w, k in g.edges(keys=True) if k not in bridges(es, collapse) for v in (u, w)}

def cycl(family, whole, prefix, collapse=None):
    allv = set(graph(whole, collapse).nodes)
    return {v for v in allv if all(v not in graph(y, collapse).nodes or v in cycle_vertices(y & prefix, collapse) for y in [*family, whole])}

@lru_cache(None)
def blocks(es):
    g = graph(es)
    for u, v, k in list(g.edges(keys=True)):
        if k in bridges(es): g.remove_edge(u, v, k)
    return [frozenset(k for u, v, k in g.subgraph(comp).edges(keys=True)) for comp in nx.connected_components(g) if g.subgraph(comp).number_of_edges()]

all_edges = frozenset(range(len(edges)))
parts = [frozenset(x) for n in range(1, len(edges)) for x in itertools.combinations(all_edges, n) if onepi(frozenset(x))]
checked = 0
for order in itertools.permutations(all_edges):
    pos = {e: i for i, e in enumerate(order)}
    prefixes = [frozenset(order[:j]) for j in range(1, len(edges)+1)]
    disks = set().union(*(blocks(x) for x in prefixes))
    non = [x for x in parts if x not in disks]
    if not non: continue
    tau = max(max(pos[e] for e in x) for x in non)
    for s in [x for x in non if order[tau] in x]:
        vs = frozenset(support(s))
        inn = [x for x in parts if x < s and order[tau] not in x]
        outside = all_edges-s
        outparts = [frozenset(x) for n in range(1, len(outside)) for x in itertools.combinations(outside, n) if onepi(frozenset(x), vs)]
        def lift(x): return x | s if support(x) & vs else x
        outf = [x for x in outparts if lift(x) in parts]
        delta = {v: 2 for v in vertices}
        omega_s = 4 - (4*len(vs)-2*len(s))
        for dp in (0, omega_s + sum(delta[v] for v in vs)):
            if dp < 0: continue
            dprime = omega_s - dp + sum(delta[v] for v in vs)
            dq = {v: delta[v] for v in vertices-vs}; dq[-1] = dprime
            zin = (dp-omega_s)/2
            zout = (1+sum(dq.values()))/2
            for j, p in enumerate(prefixes[:-1], 1):
                x,y = p&s,p&outside
                ci = cycl(inn,s,x); co = cycl(outf,outside,y,vs); cp = cycl(parts,all_edges,p)
                nu = ((1+sum(delta[v] for v in ci))/2 if x and x!=s else 0) + ((1+sum(dq[v] for v in co))/2 if y and y!=outside else 0) + (zin if x==s else 0) + (zout if y==outside else 0)
                target=(1+sum(delta[v] for v in cp))/2
                assert nu >= target, (order,s,dp,j,nu,target)
                checked += 1
print(json.dumps({'graph':'K4 with one external leg per vertex','orders':720,'cut_cases':checked,'status':'pass'}))
