# Planck 1916 phase-space structure: source map and bounded reconstruction

Updated 2026-12-09. This file separates what the article says, what has been independently derived here, and what remains open. Original-page inspection does not equal a complete line-by-line mathematical reconstruction.

## Primary-source record and access

Max Planck, “Die physikalische Struktur des Phasenraumes,” *Annalen der Physik*, fourth series 50 (continuous vol.355), 1916, pp.385–418, DOI 10.1002/andp.19163551203. The original 34-page article scan is available open access at Zenodo record 1447317 (CC0): <https://zenodo.org/records/1447317>. Local original scan: `corpus-planck-luna-1916-phase-space-zenodo.pdf`, SHA-256 `F638E117F2D0A94B9F3C4D8B9CC34CAC7D2AB94E1E8624C8549A41F047354C27`. The original printed pages 385–418 were all visually inspected; PDF leaves 1–34 correspond one-to-one to these printed pages. `corpus-planck-luna-1916-phase-space-text-layer.txt` is a text-layer locator only, not the page-image evidence.

On p.385 Planck says the article was prepared after two DPG communications, presented at meetings on 5 Nov. and 3 Dec. 1915, and an Academy communication on 16 Dec. 1915. He cites *Verhandlungen* pp.407 and 438 for the DPG reports and *Berichte* p.909 for the Academy. The predecessor texts have now been opened separately: the two DPG communications at pp.407-418 and 438-451, and the Academy note at pp.909-913. See `corpus-planck-luna-1915-communications-reconstruction.md` for page-image provenance and bounded derivations. The first communication ends on p.418; the separate entropy-constant note starts on p.418 and continues on p.419, which explains the visible boundary behind the BBAW catalogue span 407-419. This does not establish when any issue was distributed. He also says it was received 13 April 1916 (p.418). Do not infer when the preliminary reports were separately issued from this notice alone.

## Page- and equation-level source map

| Printed pages | Source content read on images | Reconstruction status |
|---|---|---|
| 385–387, §§1–2, equations (1), (1a) | Poincaré’s multidegree quantization question; general partition of 2f-dimensional phase space by surfaces g, g′, …; proposed boundary values g_n=nh, g′_n=n′h, …; dimension h^f for a full cell; classical mechanics alone is expressly insufficient to determine the new boundaries. | Historical status and model rule integrated. The quantization surfaces are an additional physical hypothesis, not derived from Hamiltonian mechanics. |
| 388–389, §§2–4, equations (2)–(6) | Hamiltonian phase-flow equations; 2f−1 constants of motion; singular surfaces; construction of g by integrating the phase-volume element through an energy slab for one degree of freedom. | Source read; invariant-volume proof is independently given in chapter, but not every general existence/regularity issue for global g-functions is solved. |
| 390–391, §§5–6, equations (7)–(10a) | Fixed-axis rotor and one-dimensional oscillator; phase-boundary functions and resulting energy rules. | Explicit rotor and oscillator actions independently derived in chapter. |
| 391–393, §§7–8, equations (11)–(13) | Product form dG=dg dg′… when independent boundary functions equal the number of freedoms; distinction between coherent and incoherent freedoms; free diatomic rigid rotor with two coherent angular freedoms. | Coherent rotor’s phase-volume formula independently reconstructed under the stated canonical model. |
| 394–397, §9, equations (14)–(26) | Planar mass point in a harmonic central potential; radial/angular boundary functions; cell volume and quantization. | The p.397 two-action formula independently derived using the radial period and angular cycle. |
| 398–401, §10, equations (27)–(36) | Nonrelativistic Coulomb problem, elliptical orbits, radial and circular limiting motions, action boundaries. | The regular bound ellipse radial action and source (32)-(36) are independently derived in C01-S01; collision/circular endpoint conventions remain source-qualified. |
| 401–405, §11, equations (37)–(49) | Relativistic Coulomb motion and relation to Sommerfeld’s treatment. | The regular-orbit radial action, precession, shifted angular boundary and integer-boundary energy are independently derived in C01-S01; Sommerfeld original pages remain uninspected. |
| 404–405, §12, equations (45)–(49) | Spherical rigid rotor with three coherent freedoms; Euler-angle kinetic energy, momentum map, isotropic momentum ball. | Full phase-volume and g boundary independently reconstructed in C01-S01; not an exact quantum spectrum. |
| 405–408, §13, equations (50)–(54) | Central-potential motion; radial action and repeated angular boundary; phase-volume factorization. | Regular bounded radial interval independently reconstructed from spherical canonical measure in C01-S01 and `corpus-planck-luna-1916-spherical-top-central-work.md`; singular/scattering cases remain separate. |
| 408–415, §§14–15, equations (55)–(89) | Free rigid body, Euler-top dynamics, singular surfaces, symmetric-top limiting cases, rotational quantization. | Original pages read. The Euler-velocity Jacobian and total energy-sublevel volume (55)-(59), the selected regular asymmetric-top boundary functions (60)-(79), and the separate symmetric-top specialization (80)-(89) are independently reconstructed in C01-S01 and the notes `corpus-planck-luna-1916-asymmetric-top-measure-work.md`, `corpus-planck-luna-1916-asymmetric-top-boundaries-work.md`, and `corpus-planck-luna-1916-symmetric-top-work.md`. Terra36 boundedly checked the (60)-(79) derivation note and exact integrated chapter successor `26F94C4B…`; the symmetric-top integration was checked with it on pp.413-415. The chapter explicitly leaves the intermediate separatrix and remaining endpoint limits open. |
| 415–418, §16, equations (90)–(99) | Free particle reflecting from a hard spherical wall; two action boundaries, chord-angle condition, and derived speed relation. The final p.418 explicitly says the ideal-gas conclusion needs an added occupancy hypothesis: Planck does not determine whether phase points fill cell interiors or occur only at their boundaries. | Planck’s planar circular-wall phase-space and quantization calculation (91a)–(99) are reconstructed. The three-dimensional canonical angular measure, radial shell, and free-sphere boundaries (94)-(95) are also reconstructed in C01-S01 and `corpus-planck-luna-1916-spherical-wall-work.md`; independent review is pending. The p.407 equation (54) factorization is directly rederived with the 3D angular measure. The occupancy ambiguity remains open, so no ideal-gas state count is claimed. |

## Independent reconstructions

### One-dimensional oscillator

For H(q,p)=p²/(2m)+mω²q²/2, the orbit at energy E encloses an ellipse with semiaxes q_max=√(2E/(mω²)) and p_max=√(2mE). Its phase area, equivalently action ∮p dq, is

Γ(E)=πq_max p_max=2πE/ω.

Planck’s boundary rule Γ_n=nh therefore yields E_n=nhω/(2π)=nhν. This is a direct classical-action calculation plus Planck’s quantization postulate. It supplies no half quantum in this 1916 example and does not prove a modern quantum spectrum.

### Free rotor about one fixed axis

For a rotor with moment of inertia J and angular momentum L, E=L²/(2J). One full angular cycle gives g=∮L dφ=2πL=2π√(2JE). Imposing g_n=nh gives

E_n=n²h²/(8π²J).

This is the content of Planck’s pp.390 (8)–(9). It should not be conflated with the two-angle freely rotating diatomic rotor below.

### Planar isotropic harmonic oscillator: radial and angular actions

Take V(r)=mω²r²/2, angular momentum L≥0, and energy E. The angular action is g′=∮L dφ=2πL. For the radial action g_r=∮p_r dr, differentiate under the orbit integral:

∂g_r/∂E=∮(∂p_r/∂E)dr=∮(m/p_r)dr=T_r,

because the radial Hamilton equation is ṙ=p_r/m. In the isotropic oscillator r²(t) oscillates at 2ω, so T_r=π/ω. At the circular-orbit boundary g_r=0 and E=ωL. Integrating from that boundary gives g_r=π(E−ωL)/ω. These are Planck’s p.397 functions (24)–(25). Applying g_r=nh and g′=n′h gives

L=n′h/(2π),   E=hν(2n+n′),   ν=ω/(2π).

This proves the stated action relations for the classical model; the integer lattice remains Planck’s separate hypothesis.

### Coherent two-angle rigid rotor

For a rigid diatomic rotor with orientation (θ,φ)∈S² and inertia J, the classical Hamiltonian is H=(p_θ²+p_φ²/sin²θ)/(2J). At a fixed orientation, H≤E is an ellipse in canonical momentum coordinates with area 2πJE sinθ. Thus its Liouville phase volume is

Γ(E)=∫₀^{2π}dφ∫₀^πdθ 2πJE sinθ=8π²JE.

Planck’s p.393 equation (13) sets this region volume at a boundary to (nh)², so E_n=n²h²/(8π²J). This agrees with his coherent-degree classification, where two angular coordinates share a single boundary family. It is a phase-volume quantization rule, not a proof of exact quantum rigid-rotor eigenvalues.

### Nonrelativistic Coulomb ellipse: Planck equations (27)-(36)

The inspected source pages are 398-401, especially pp.399-401 equations (30)-(36). Set the attractive coupling to k=e^2 in Planck's notation. For a bound Kepler orbit with E<0, L>0, semimajor axis a=k/(2|E|), and eccentricity epsilon, the classical relations are L^2=mka(1-epsilon^2) and Omega=sqrt(k/(ma^3)). With eccentric anomaly u, r=a(1-epsilon cos u) and dt/du=(1-epsilon cos u)/Omega, so p_r=m dr/dt=sqrt(mk/a) epsilon sin u/(1-epsilon cos u). The radial boundary is

    g_r = 2 integral_(rmin)^(rmax) p_r dr
        = 2 sqrt(mka) integral_0^pi epsilon^2 sin^2(u)/(1-epsilon cos(u)) du
        = 2 pi (sqrt(mka)-L).

For the last step, use epsilon^2 sin^2(u)/(1-epsilon cos(u)) = 1+epsilon cos(u)-(1-epsilon^2)/(1-epsilon cos(u)); the remaining integral from 0 to pi equals pi/sqrt(1-epsilon^2), by t=tan(u/2). Since sqrt(mka)=k sqrt(-m/(2E)), this recovers Planck's p.399 g=2 pi(k sqrt(-m/(2E))-L), his equation (32). The angular boundary is g'=2 pi L, equations (34)-(35). Applying the source's separate integer-boundary postulate g_r=nh and g'=n'h gives, for regular ellipses n,n'>0,

    E = -2 pi^2 m k^2/((n+n')^2 h^2),
    a = (n+n')^2 h^2/(4 pi^2 m k),
    epsilon^2 = 1-n'^2/(n+n')^2.

These reproduce equations (36a)-(36b) on p.401. The collision and circular limits are singular boundary cases, excluded from the regular radial-action integral. This is a classical-action derivation plus Planck's model rule, not a wave-mechanical spectrum.

### Free particle in a planar circular wall: Planck equations (90)-(99)

The source pages pp.416-418 were visually inspected. For a free particle of mass m in a disk of radius R, use polar canonical coordinates (r,chi;p_r,L), energy E=(p_r^2+L^2/r^2)/(2m), and angular momentum L. At fixed E>0 and L>0, p_r has two signs and the allowed radial range is L/sqrt(2mE) <= r <= R. The phase-shell measure is

    dG = 2 pi integral_(rmin)^R 2m/|p_r| dr dE dL
       = (2 pi/E) sqrt(2m R^2 E-L^2) dE dL.

The factor two counts the radial-momentum signs. Define g'=2 pi L and

    g = 2 sqrt(2mR^2E-L^2)
        - 2L arccos(L/(R sqrt(2mE))).

Writing A=sqrt(2mR^2E-L^2), direct differentiation at fixed L yields partial_E g = 2mR^2/A - L^2/(EA)=A/E. Therefore dg dg'=2 pi(A/E)dE dL=dG. These are Planck's p.416-417 equations (91a)-(93). The radial boundary g vanishes at the tangent circle L=R sqrt(2mE), and g' vanishes on the radial-through-center limit L=0.

Planck's integer-boundary postulate gives g=nh and g'=n'h. Let q=sqrt(2E/m) and alpha=arccos(L/(R sqrt(2mE))); then L=mqR cos(alpha), g=2mqR(sin(alpha)-alpha cos(alpha)). Dividing the two boundary equations gives

    tan(alpha)-alpha = n pi/n',
    q = n'h/(2 pi m R cos(alpha)).

For n,n'>0, tan(alpha)-alpha increases strictly from zero to infinity on 0<alpha<pi/2, because its derivative is tan(alpha)^2. Thus each positive index ratio selects one chord angle and speed. This reconstructs the planar-disk boundary relation (98)-(99); singular radial and circular paths are limits.

On p.418 Planck states that the spherical-wall, three-freedom case has dG=dg d[(g')^2]. The reading is fixed by p.407 equation (54): Planck first gives dG=4 pi L dg dL with g'=2 pi L, hence d[(g')^2]=4 pi L dL and dG=dg d[(g')^2]. The source factorization is explicit, though its complete canonical-coordinate derivation is not reproduced here. He further says a quantum cell rule alone does not decide whether phase points fill cell interiors or lie only on their boundaries. The ideal-gas count therefore requires an additional occupancy hypothesis; h^f alone does not determine it.

## Conditional modern relation between h^f and action-angle boxes

The manuscript’s symplectic proof in C01-S01 establishes Liouville-volume invariance under canonical transformations. On standard cotangent phase space with global canonical one-form p·dq (or an exact symplectic neighborhood), suppose there is a regular compact connected invariant torus and a local action-angle chart with θ_i∈[0,2π). If I_i=(2π)^{-1}∮p·dq and one adds a rectangular action lattice of spacing ΔI_i=h/(2π), then

ΔΓ=(2π)^f∏ᵢΔI_i=h^f.

This proves the conditional volume of a chosen lattice box. It does not prove Planck’s lattice postulate, global action variables, exact finite state counts, or the existence of a global cell decomposition in nonintegrable systems.

## Limits and next obligations

1. Complete an equation-by-equation reconstruction of the 1915 second DPG communication (especially equations 28-69) and the Academy paper’s intermediate equations (12)-(15); retain their distinct scope and hypotheses rather than treating them as facsimiles of the 1916 article. Inspect the separate 1915 rotating-dipole Festschrift paper as its own contribution.
2. Independently reconstruct the complete Coulomb and relativistic derivations, including Planck’s exact comparison with Sommerfeld.
3. Reconstruct remaining central-force singular cases and the complementary asymmetric-top region with its separatrix/endpoint limits. The three-dimensional spherical hard-wall canonical measure and radial boundary (94)-(95) are now derived in C01-S01; independent review remains pending. The regular selected asymmetric-top boundaries (60)-(79), symmetric-top specialization (80)-(89), and planar circular-wall derivation (91a)-(99) are also included.
4. Preserve the p.418 occupancy ambiguity as an open source claim; do not invent a classical ideal-gas state count from h^f alone.
5. Compare the article’s own boundary functions g,g′ with the modern action-angle cycles case by case. The general action-angle theorem is not Planck’s own 1916 derivation.
