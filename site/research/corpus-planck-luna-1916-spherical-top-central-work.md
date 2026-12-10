# Planck 1916 coherent spherical top and central-force phase volume

Updated 2026-12-09. This is a bounded reconstruction of Planck's 1916 sections 12-13, pp.404-407, equations (45)-(54). The original page images 404-407 were personally inspected. It derives the spherical-top phase volume and an independent central-force phase-space factorization. It does not reconstruct the later asymmetric Euler top.

## Section 12: spherical rigid rotor, three coherent freedoms

For a spherical top of moment of inertia J with Euler angles (theta,phi,chi), Planck's p.405 kinetic energy is

    E = (J/2)[theta_dot^2 + 2 cos(theta) phi_dot chi_dot
               + phi_dot^2 + chi_dot^2].

Its conjugate momenta (eta,psi,zeta) are

    eta=J theta_dot,
    psi=J(phi_dot+cos(theta) chi_dot),
    zeta=J(chi_dot+cos(theta) phi_dot).

Solving for angular velocities gives Planck's equation (46):

    E=(eta^2+(psi^2+zeta^2-2 psi zeta cos(theta))/sin^2(theta))/(2J).

Complete the square as

    (psi^2+zeta^2-2 psi zeta cos(theta))/sin^2(theta)
       = psi^2+(zeta-psi cos(theta))^2/sin^2(theta).

Use the integration variable zeta' defined by zeta=zeta' sin(theta)+psi cos(theta). Then E=(eta^2+psi^2+zeta'^2)/(2J), while d zeta=sin(theta) d zeta' at fixed theta,psi. Thus the full Liouville measure becomes

    dGamma=sin(theta) dtheta dphi dchi deta dpsi dzeta'.

Integrating the angles gives (integral sin(theta)dtheta)(integral dphi)(integral dchi)=2(2 pi)^2=8 pi^2. At energy at most E, the three momentum variables fill a ball of radius sqrt(2JE), of volume (4 pi/3)(2JE)^(3/2). Hence

    Gamma(E)=(32 pi^3/3)(2JE)^(3/2).

Planck writes Gamma=(4/3)g^3 (p.405, eq.48), so the coherent boundary can be chosen as g=2 pi sqrt(2JE). His quantization rule then gives Gamma_n=(4/3)(nh)^3 (eq.49), equivalently E_n=n^2 h^2/(8 pi^2 J). This is a model's phase-volume boundary rule; it is not an exact quantum rigid-rotor spectrum or a one-state-per-cell theorem.

## Section 13: central potential and the repeated angular factor

Planck's p.406 Hamiltonian is E=p_r^2/(2m)+L^2/(2mr^2)+f(r), with canonical spherical coordinates (r,theta,phi;p_r,eta,psi), where L^2=eta^2+psi^2/sin^2(theta). For a regular bound radial interval r_-<r<r_+ and L>0, assume p_r^2=2m[E-f(r)]-L^2/r^2 is positive in the interior, has simple turning points at its endpoints, and the integrals below converge. Define the radial action boundary and the angular boundary by

    g(E,L)=2 integral_(r_-)^(r_+) sqrt(2m[E-f(r)]-L^2/r^2) dr,
    g'=2 pi L.

To compute the phase-space shell measure, at each (theta,phi) transform the two angular momenta by eta and v=psi/sin(theta). Then d eta d psi=sin(theta) d eta d v. Polar coordinates in the (eta,v) plane give d eta d v=L dL dgamma, gamma in [0,2pi). The position-angle and momentum-angle integrals contribute (integral sin(theta)dtheta)(integral dphi)(integral dgamma)=2(2pi)(2pi)=8pi^2. For fixed L, both radial-momentum signs occur and d p_r=m dE/|p_r| on each branch. Therefore

    dGamma=8 pi^2 L dL [2m integral_(r_-)^(r_+) dr/p_r] dE.

Differentiating the action under the integral (the endpoint terms vanish because p_r=0 there) gives partial_E g=2m integral dr/p_r. Thus

    dGamma=8 pi^2 L (partial_E g) dE dL.

Since g'=2pi L, d[(g')^2]=2g' dg'=8 pi^2 L dL and dg=(partial_E g)dE+(partial_L g)dL. Wedging with d[(g')^2] eliminates the dL term, giving

    dGamma=dg d[(g')^2].

This is Planck's p.407 equation (54). Immediately above it Planck writes dGamma=4 pi L dg dg', which is the same identity. The notation dg d[(g')^2] means the differential of the squared boundary, not (dg')^2. It explains his repeated angular factor in the spherical-wall application p.418. The full derivation above requires a smooth central potential and regular bound radial interval; collision, separatrix, and scattering endpoints need separate treatment.

## Source scope and remaining limits

The source content in equations (46)-(54) is image-inspected and the volume/Jacobian calculations above have been independently reconstructed. Planck's coordinate-transformation choices are source-matched; this note does not establish that the quantum boundary functions are physically unique. It does not reconstruct sections 14-15, including asymmetric Euler-top singular surfaces and their degenerate limits.
