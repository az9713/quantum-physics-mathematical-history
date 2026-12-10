# Planck 1916 relativistic Coulomb actions: bounded derivation

Updated 2026-12-09. This is a source-matched derivation of Planck, *Die physikalische Struktur des Phasenraumes*, pp.401-404, equations (37)-(45). It is an author work note, not a full re-derivation of the whole 1916 paper and not a quantum-mechanical spectrum.

## Primary-source access and exact scope

I visually inspected the open CC0 Zenodo original page images pp.401-404 (the full 34-page source scan and SHA-256 are recorded in `corpus-planck-luna-1916-reconstruction.md`). In particular, p.401 states the relativistic canonical radial/angular momenta and Hamiltonian in (37)-(38), with the source energy including rest energy; pp.402-403 give orbit eccentricity, apsidal precession, and the radial differential (41); p.404 prints the integrated boundaries (44)-(45) and says its angular boundary differs slightly from Sommerfeld's. OCR is not used as evidence. I have not independently inspected Sommerfeld's cited pages; the comparison below is exactly the difference Planck reports on p.404, not a new collation of Sommerfeld.

Use source coupling k=e^2>0; denote Planck's total relativistic energy by E (his u) and angular momentum by L (his v or zeta). For regular bound nonplunging orbits assume 0<E<mc^2, L>k/c, and B^2>A^2 C^2 with

    A = sqrt(m^2 c^4 - E^2)/c,
    B = E k/c^2,
    C = sqrt(L^2-k^2/c^2).

The first condition gives a positive radial rest-mass gap; the last two ensure a positive centrifugal coefficient and two distinct positive turning radii. The limiting circular and plunging trajectories are separate singular boundaries.

## Radial momentum and turning points

Planck's Hamiltonian (38) is

    E = c sqrt(m^2 c^2 + p_r^2 + L^2/r^2) - k/r.

Solving and squaring gives

    p_r^2 = (E+k/r)^2/c^2 - m^2 c^2 - L^2/r^2
          = -A^2 + 2B/r - C^2/r^2.                 (1)

Thus the turning radii are the positive roots

    r_± = (B ± D)/A^2,  D=sqrt(B^2-A^2 C^2).       (2)

Their product is r_+ r_-=C^2/A^2. In Planck's notation the dimensionless orbital eccentricity satisfies

    epsilon^2 = D^2/B^2
               = 1 - (m^2 c^4-E^2)(c^2 L^2-k^2)/(E^2 k^2),
    alpha^2 = C^2/L^2 = 1-k^2/(c^2 L^2).           (3)

These are his p.402 equations (38c)-(38d). The apsidal angle follows directly from Hamilton's equations: rdot=c^2 p_r/(E+k/r) and phidot=c^2 L/(r^2(E+k/r)), hence dphi/dr=L/(r^2 p_r). With x=1/r, one radial half-cycle accumulates

    integral_(r_-)^(r_+) L dr/(r^2 p_r)
      = L integral_(1/r_+)^(1/r_-) dx/sqrt(-A^2+2Bx-C^2 x^2)
      = pi L/C.                                      (4)

The last equality is the elementary complete integral for the quadratic, obtained by centering it at x=B/C^2 and rescaling by D/C^2. The full radial cycle therefore advances phi by 2 pi L/C=2 pi/alpha. Relative to a closed 2 pi turn the perihelion precession is 2 pi(1/alpha-1), exactly the source's statement on p.402.

## Radial action integral

The two radial boundaries are separated by the action

    g = integral_(full radial cycle) p_r dr
      = 2 integral_(r_-)^(r_+) p_r dr.              (5)

Using (1), write r_0=(r_++r_-)/2=B/A^2 and d=(r_+-r_-)/2=D/A^2. Then p_r=(A/r)sqrt((r_+-r)(r-r_-)); set r=r_0-d cos(theta), theta from 0 to pi, so r increases from r_- to r_+. This gives

    integral_(r_-)^(r_+) p_r dr
      = A d^2 integral_0^pi sin^2(theta)/(r_0-d cos(theta)) dtheta
      = pi A (r_0-sqrt(r_0^2-d^2))
      = pi (B/A-C).                                  (6)

For the middle equality, formula (7) applies with b=-d (equivalently theta maps to pi-theta), so use

    integral_0^pi sin^2(theta)/(a+b cos(theta)) dtheta
       = pi (a-sqrt(a^2-b^2))/b^2,  a>|b|,          (7)

which follows by writing sin^2=(1-cos)(1+cos), reducing to integrals of 1/(a+b cos theta), and evaluating the latter with t=tan(theta/2). In (6), sqrt(r_0^2-d^2)=sqrt(r_+r_-)=C/A. Consequently

    g = 2 pi (B/A-C)
      = 2 pi [ k E/(c sqrt(m^2 c^4-E^2)) - sqrt(L^2-k^2/c^2) ], (8)

matching Planck p.404 equation (44).

## Angular boundary, quantization, and energy

Planck's p.403 differential (42) is dg'=2 pi dL. The boundary at which the radial orbit spirals into the center has L=k/c (his p.402 singular surface (39)); choosing g'=0 there yields

    g'=2 pi (L-k/c),                               (9)

which is his p.404 equation (45). This is not the unshifted canonical angular action 2 pi L. Planck explicitly notes that Sommerfeld used the unshifted boundary, and attributes the small difference to the shift by k/c. I have not inspected Sommerfeld's cited original pages independently.

Now add Planck's model postulate that both boundaries take integer multiples of h: g=nh and g'=n'h. For regular bound orbits take n,n'>0. Set hbar=h/(2 pi) and lambda=k/c. Equation (9) gives

    L=lambda+n' hbar,    C=sqrt(L^2-lambda^2)
      =sqrt((n'hbar)^2+2 lambda n'hbar).             (10)

Equation (8) then implies

    N := n hbar+C = k E/(c sqrt(m^2 c^4-E^2)),
    E = m c^2 / sqrt(1+(k/(cN))^2).                  (11)

This is the direct solution of Planck's two action-boundary conditions for the relativistic energy. No zero-point term or wave equation has been added. As k/(cN) tends to zero,

    E = m c^2 - m k^2/(2 N^2) + O(m k^4/(c^2 N^4)),

which approaches the nonrelativistic binding law; with k/(c hbar) also small and fixed positive indices, N tends to (n+n')hbar at leading order. The exact correction depends on Planck's shifted angular boundary.

## Limits of this work note

This derivation covers the relativistic Coulomb radial action and Planck's own integer-boundary energy rule on the stated regular-orbit domain. It does not reconstruct every source step of equations (37)-(45), independently collate Sommerfeld's derivation, resolve the zero-angular-momentum/plunging singular cases, or make the result an exact quantum spectrum. A separate bounded review is requested before integrating the result into the chapter.
