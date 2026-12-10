"""Independent symbolic checks for C69 curvature, vacuum solution, and wave mode."""
import sympy as s

t, r, th, ph = s.symbols("t r theta phi", real=True)
coords = (t, r, th, ph)
phi = s.Function("phi")
lam = s.Function("lam")
g = s.diag(s.exp(2 * phi(r)), -s.exp(2 * lam(r)), -r**2, -r**2 * s.sin(th)**2)
gi = s.simplify(g.inv())

Gamma = [[[[s.S.Zero for _ in range(4)] for _ in range(4)] for _ in range(4)] for _ in range(4)]
for a in range(4):
    for b in range(4):
        for c in range(4):
            Gamma[a][b][c] = s.simplify(sum(gi[a, d] * (s.diff(g[d, c], coords[b]) + s.diff(g[d, b], coords[c]) - s.diff(g[b, c], coords[d])) / 2 for d in range(4)))

# R^a_{bcd}, with [nabla_c,nabla_d] V^a = R^a_{bcd}V^b.
Rup = [[[[s.S.Zero for _ in range(4)] for _ in range(4)] for _ in range(4)] for _ in range(4)]
for a in range(4):
    for b in range(4):
        for c in range(4):
            for d in range(4):
                Rup[a][b][c][d] = s.simplify(s.diff(Gamma[a][d][b], coords[c]) - s.diff(Gamma[a][c][b], coords[d])
                                                 + sum(Gamma[a][c][e] * Gamma[e][d][b] - Gamma[a][d][e] * Gamma[e][c][b] for e in range(4)))
Ric = [[s.simplify(sum(Rup[a][b][a][d] for a in range(4))) for d in range(4)] for b in range(4)]

expected = {
    (0, 0): s.exp(2 * (phi(r) - lam(r))) * (s.diff(phi(r), r, 2) + s.diff(phi(r), r)**2 - s.diff(phi(r), r) * s.diff(lam(r), r) + 2 * s.diff(phi(r), r) / r),
    (1, 1): -s.diff(phi(r), r, 2) - s.diff(phi(r), r)**2 + s.diff(phi(r), r) * s.diff(lam(r), r) + 2 * s.diff(lam(r), r) / r,
    (2, 2): 1 - s.exp(-2 * lam(r)) * (1 + r * s.diff(phi(r), r) - r * s.diff(lam(r), r)),
    (3, 3): s.sin(th)**2 * (1 - s.exp(-2 * lam(r)) * (1 + r * s.diff(phi(r), r) - r * s.diff(lam(r), r))),
}
for ij, value in expected.items():
    assert s.simplify(Ric[ij[0]][ij[1]] - value) == 0, (ij, s.simplify(Ric[ij[0]][ij[1]] - value))
for i in range(4):
    for j in range(4):
        if (i, j) not in expected:
            assert Ric[i][j] == 0, (i, j, Ric[i][j])

# In the static vacuum solution, use f=1-r_s/r and directly contract Riemann.
rs = s.symbols("r_s", positive=True)
f = 1 - rs / r
g2 = s.diag(f, -1 / f, -r**2, -r**2 * s.sin(th)**2)
g2i = s.simplify(g2.inv())
G2 = [[[[s.S.Zero for _ in range(4)] for _ in range(4)] for _ in range(4)] for _ in range(4)]
for a in range(4):
    for b in range(4):
        for c in range(4):
            G2[a][b][c] = s.simplify(sum(g2i[a, d] * (s.diff(g2[d, c], coords[b]) + s.diff(g2[d, b], coords[c]) - s.diff(g2[b, c], coords[d])) / 2 for d in range(4)))
R2 = [[[[s.S.Zero for _ in range(4)] for _ in range(4)] for _ in range(4)] for _ in range(4)]
for a in range(4):
    for b in range(4):
        for c in range(4):
            for d in range(4):
                R2[a][b][c][d] = s.simplify(s.diff(G2[a][d][b], coords[c]) - s.diff(G2[a][c][b], coords[d])
                                              + sum(G2[a][c][e] * G2[e][d][b] - G2[a][d][e] * G2[e][c][b] for e in range(4)))
K = 0
for a in range(4):
    for b in range(4):
        for c in range(4):
            for d in range(4):
                if R2[a][b][c][d] != 0:
                    low = s.simplify(g2[a, a] * R2[a][b][c][d])
                    K += g2i[a, a] * g2i[b, b] * g2i[c, c] * g2i[d, d] * low**2
K = s.simplify(K)
assert s.simplify(K - 12 * rs**2 / r**6) == 0, K

# The reduced scalar mode potential follows from the separated radial equation.
u = s.Function("u")
ell, mu, omega = s.symbols("ell mu omega", real=True)
radial = (-omega**2 / f * u(r) / r
          - s.diff(r**2 * f * s.diff(u(r) / r, r), r) / r**2
          + (ell * (ell + 1) / r**2 + mu**2) * u(r) / r)
reduced = s.expand(-f * r * radial)
star = s.diff(u(r), r, 2) * f**2 + s.diff(u(r), r) * f * s.diff(f, r)
target = star + (omega**2 - f * (mu**2 + ell * (ell + 1) / r**2 + rs / r**3)) * u(r)
assert s.simplify(reduced - target) == 0

print("69.7 Ricci components: exact match for all displayed diagonal terms; off-diagonal terms zero")
print("69.9 vacuum metric: directly contracted Kretschmann scalar = 12*r_s^2/r^6")
print("69.17 scalar mode potential: exact radial-operator identity")
print("scope: symbolic checks; no quantum-gravity or interior-source construction")
