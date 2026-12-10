# Independent mathematics review — Chapter 69

**Reviewed artifact:** `book/chapters/ch69.html`  
**Exact SHA-256:** `f5698a94bd3dae45735a85ec860e486abe925d37ef1eafcc5cf6c4dd3bc40621`  
**Disposition:** bounded mathematical PASS for the claims and assumptions listed below. This is not a claim that every historical source page or every possible global spacetime has been reviewed.

## Independent derivations and checks

- **Connection and curvature (§§69.1–69.3).** Checked the Levi-Civita expression against the stated signature and commutator convention. The covector sign follows from the scalar product rule. The local inertial-coordinate qualification is correct: setting the connection to zero at one point does not set curvature to zero.
- **Field equation and static spherical vacuum (§§69.4–69.9).** The trace reversal gives (R_{mu\nu}=0) in vacuum when (Lambda=0). For the stated static, areal-radius ansatz, the displayed Ricci components lead to (e^{-2\lambda}=1-C/r) and (\phi'=C/[2r(r-C)]); asymptotic normalization yields (e^{2\phi}=1-C/r). The remaining angular equation is satisfied. Identifying (C=r_s=2GM/c^2) uses the stated weak-field/Newtonian matching. The chapter correctly limits this to the static spherical exterior derivation rather than presenting it as a proof of Birkhoff's theorem or an interior matter solution.
- **Horizon extension and curvature (§§69.10–69.13).** The ingoing coordinate change removes the static-chart pole and gives a regular metric at (r=r_s>0). The invariant (K=12r_s^2/r^6) is finite there and diverges at (r=0); the distinction between a coordinate singularity and the curvature singularity is valid. The global event-horizon language is qualified by the assumed black-hole extension, rather than applied to a star whose surface lies outside (r_s).
- **Circular geodesic (§69.13a).** The circular timelike geodesic condition gives (\Omega^2=r_s/(2r^3)) in the (c=1) length-time coordinate and (\Omega_{\rm phys}^2=c^2r_s/(2r^3)=GM/r^3) in physical time, with timelike circular orbits requiring (r>3r_s/2). The chapter does not infer stability from this condition.
- **Classical scalar wave (§§69.14–69.17).** Varying the minimally coupled action with compactly supported variations gives ((\Box+\mu^2)\Phi=0) in the chapter's (+---) convention. Substitution of (e^{-i\omega t}Y_{\ell m}u(r)/r), followed by (dr_*/dr=f^{-1}), yields (u_{,r_*r_*}+[\omega^2-V_\ell]u=0) with (V_\ell=f[\mu^2+\ell(\ell+1)/r^2+r_s/r^3]). This is an exact classical mode equation on the fixed exterior; it does not by itself establish a quantum state, particle creation, or backreaction.

I independently implemented symbolic calculations in `book/code/math-ch69-luna-independent-check.py`. The check recomputes all displayed diagonal Ricci components for the generic static spherical metric and verifies the off-diagonal components vanish; contracts the complete Riemann tensor for the vacuum metric to obtain (12r_s^2/r^6); and checks the radial scalar-operator transformation and potential identity. It ran successfully. Output: `book/research/math-ch69-luna-independent-check.txt`.

## Worked problems, figures, and source cross-checks

All five complete solutions were checked: the two nonzero flat-polar connection coefficients and vanishing curvature component; static-clock rates and Killing-frequency ratio; the two Kretschmann values and their limited inference; the one-to-one original radial relabeling and its range; and the scalar-potential maximum (27/(256r_s^2)) at (r=4r_s/3). The extrema argument includes the endpoint behavior on the open exterior domain.

The geometry figure's stated exact maximum, exterior domain, and units agree with the displayed formulas and the figure ledger. The source boundaries are appropriately conservative: the chapter does not attribute the modern extension or modern notation to Schwarzschild. I visually inspected the archived Schwarzschild 1916 pp.191, 194, and 196 images: p.191 supports the unit-Jacobian coordinate transformation; p.194 prints the original radial relation (R=(r_{\rm old}^3+\alpha^3)^{1/3}); p.196 supports the circular-orbit relation after translating notation. Einstein 1915 and the inspected Entwurf pages are distinguished from the chapter's modern derivation. No broader claim of complete Entwurf-source inspection is made.

## Exact successor and reader/print evidence

The review ledger records the prior math-reviewed chapter hash as `3969903376fef60aef2e8ed96ab55f3c1380ef58daae3782f674d0065667a54d` and identifies the current successor as the print-behavior change: a `beforeprint` handler temporarily opens all five `<details>` elements and an `afterprint` handler restores each saved open state. I inspected that handler in the current bytes and verified that the independent symbolic-results files bind to the exact current hash above. The earlier 396990... bytes are not present in this workspace, so I cannot make a byte-for-byte independent comparison of the entire old and new HTML; the equation, solution, and source-ledger text reviewed here is the current successor content.

The exact-hash reader results report 1440 px and 390 px views with no document overflow, 178 MathJax nodes, zero MathJax/page/image errors, and successful restoration of mixed solution states after print/PDF export. The associated desktop/mobile screenshots and 8-page PDF were inspected as existing artifacts; I did not independently relaunch the reader workflow. These checks support the artifact's reader/print behavior but do not expand the mathematical or historical scope above.

## Remaining limits

The exact-hash successor review is bounded to the displayed calculations and source pages cited above. The 1913 Entwurf volume is not claimed as wholly read or visually checked page-by-page. No general Birkhoff theorem, material-star interior, interior black-hole extension analysis, quantum-field construction, preferred vacuum, particle-creation calculation, or semiclassical backreaction result is established by this chapter. Those absences are stated or respected in the chapter and are not defects in its bounded presentation.
