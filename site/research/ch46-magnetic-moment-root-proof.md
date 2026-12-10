# A fully regulated one-loop magnetic-moment calculation

This is a modern calculation in explicitly stated conventions, not a claim to have resolved the extracted Pauli–Villars equation (58).

## Conventions and regulator

Use metric (+---), gamma anticommutator {gamma^mu,gamma^nu}=2 eta^(mu nu), sigma^(mu nu)=i[gamma^mu,gamma^nu]/2, and electron mass m>0. Let q=p'-p, p²=p'²=m², and first take spacelike q²≤0. Define the vertex by

    Gamma^mu=gamma^mu F1(q²)+i sigma^(mu nu)q_nu F2(q²)/(2m).

The charge convention has vertex factor -ie Gamma^mu, e>0, alpha=e²/(4pi). Retain an infrared photon mass lambda>0 and replace its Feynman-gauge scalar propagator by

    1/(k²-lambda²+i0)-1/(k²-L²+i0),  L>lambda.

Apply this replacement to the COMPLETE current before projecting its magnetic part. The two electron denominators are unchanged. The resulting numerator behaves as k² and the denominator difference improves the complete integrand to k^(-6), making its four-dimensional ultraviolet integral convergent. Positive lambda controls the infrared endpoint. This regulator is used for the stated one-loop current identity, not asserted as a completed nonperturbative massive-photon theory.

The one-loop correction is

    Lambda^mu=-i e² ∫d⁴k/(2pi)⁴
      gamma^a(slash p'-slash k+m)gamma^mu(slash p-slash k+m)gamma_a
      /[((p'-k)²-m²+i0)((p-k)²-m²+i0)]
      ×[1/(k²-lambda²+i0)-1/(k²-L²+i0)].

## Parameterize before removing a regulator

Assign parameters x,y to the two electron denominators and z=1-x-y to the photon denominator. The simplex is x≥0,y≥0,x+y≤1. The identity

    1/(ABC)=2∫simplex dx dy [xA+yB+zC]^(-3)

follows by writing the three inverse denominators as Schwinger integrals, setting their three parameters to T(x,y,z), and integrating T² exp(-TD), whose integral is 2/D³. Continue the resulting expression with the common Feynman prescription.

Shift k=ell+xp'+yp and put s=x+y=1-z. For photon mass mu (either lambda or L),

    Delta_mu=m²s²+z mu²-xy q²,
    r'=p'-xp'-yp,  r=p-xp'-yp.

Delta_mu is positive on the closed simplex at m,mu>0 and spacelike q. The parameter shift is common to the two photon species. Odd ell terms vanish in the convergent difference. Rotational integration after Wick rotation replaces ell_a ell_b by eta_ab ell²/4.

## Numerator, including the Gordon step

The four-dimensional Clifford identities give

    gamma^a slash a gamma^mu slash b gamma_a=-2 slash b gamma^mu slash a,
    gamma^a slash a gamma^mu gamma_a=4 a^mu,
    gamma^a gamma^mu gamma_a=-2 gamma^mu.

Thus the constant numerator is

    N0^mu=-2 slash r gamma^mu slash r'+4m(r+r')^mu-2m²gamma^mu.

The averaged ell-dependent numerator is ell² gamma^mu and has no Pauli component.

Use bar u(p')slash p'=m bar u(p') and slash p u(p)=m u(p). The four ordered products in slash r gamma^mu slash r' reduce as follows, with P=p+p':

    slash p' gamma^mu slash p' -> 2m p'^mu-m²gamma^mu,
    slash p' gamma^mu slash p  -> m²gamma^mu,
    slash p  gamma^mu slash p' -> 2mP^mu-(3m²-q²)gamma^mu,
    slash p  gamma^mu slash p  -> 2m p^mu-m²gamma^mu.

For the third identity, commute slash p through gamma^mu, then use slash p slash p'=2p·p'-slash p' slash p and 2p·p'=2m²-q². The other three follow directly by the same anticommutation and external Dirac equations. No q=0 identification of independent form factors is used.

Substitute r=-xp'+(1-y)p and r'=(1-x)p'-yp. Collecting terms gives, BETWEEN the on-shell spinors,

    N0^mu=A gamma^mu+B P^mu+C q^mu,
    A=2m²(z²+2z-1)-2q²(z+xy),
    B=2m z(1-z),  C=2m(2-z)(y-x).

The C term integrates to zero by x↔y symmetry of the simplex and Delta_mu. Gordon's identity is obtained by adding the two external Dirac equations:

    bar u P^mu u=bar u[2m gamma^mu-i sigma^(mu nu)q_nu]u.

Consequently the Pauli numerator coefficient is -B=-2m z(1-z). Substituting q=0 before this decomposition would lose the distinction between the gamma and P structures.

## Scalar integral and coefficient

Wick rotation gives

    ∫d⁴ell/(2pi)⁴ (ell²-Delta+i0)^(-3)
      =-i/(32pi² Delta).

Indeed the Euclidean radial integral is [2pi²/(2pi)⁴]∫r³dr/(r²+Delta)³; putting u=r² gives the radial value 1/(4Delta). The parameter factor 2 and the original -i e² therefore give -e²/(16pi² Delta). Multiplying the Pauli coefficient -2m z(1-z), and comparing with i sigma q F2/(2m), yields

    F2(0;lambda,L)=alpha/pi ∫simplex dx dy m²z(1-z)
                         [1/Delta_lambda-1/Delta_L] at q²=0.

At fixed z the x,y segment has length 1-z, so

    F2(0;lambda,L)=alpha/(2pi)[I(lambda/m)-I(L/m)],
    I(a)=∫_0^1 2z(1-z)²/[(1-z)²+z a²] dz.

All Pauli terms are convergent before regulator removal; the gamma terms must still be combined and charge-normalized in the full current.

## Both limits are justified

For every a≥0, the integrand of I(a) lies between zero and 2z. At a→0 it tends to 2z for z<1; dominated convergence gives I(a)→∫2z dz=1. At a→infinity it tends to zero for z>0, and the same dominating function gives I(a)→0. Thus

    F2(0)=alpha/(2pi),    Delta g=2F2(0)=alpha/pi.

The endpoint exceptions have zero measure. Since the two regulator contributions are a difference of separate bounded integrals, their limits may be taken in either order for F2. This does not authorize exchanging the corresponding divergent charge-form-factor limits.

This is a complete one-loop calculation under the stated projection and regulator conventions. It does not authenticate the unavailable original equation image, settle the extraction discrepancy, establish higher-loop Ward identities or construct continuum QED.
