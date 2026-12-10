# A whole-vertex regulated one-loop Ward identity

Direct derivation in the Chapter 46 conventions. This is a modern integral proof of the identity relevant to Ward's letter, not a transcription of its one-page original notation.

## Common regulator and off-shell domain

Use metric (+---), electron mass m>0, and two photon masses 0<lambda<L. Suppress common integration factors temporarily and set

    D(k)=1/(k^2-lambda^2+i0)-1/(k^2-L^2+i0),
    E(r)=(slash(r)+m)/(r^2-m^2+i0).

The displayed E algebra is first used at complex/off-shell momenta where the inverses are ordinary matrices; the boundary distributions are obtained only in an analytic domain where continuation exists. It is not a multiplication of undefined coincident on-shell poles.

Define the common one-loop self-energy and vertex correction by

    Sigma(p)=-i e^2 integral gamma^a E(p-k) gamma_a D(k),
    Lambda^mu(p',p)=-i e^2 integral
       gamma^a E(p'-k) gamma^mu E(p-k) gamma_a D(k).

The full current vertex is Gamma^mu=gamma^mu+Lambda^mu. The inverse electron propagator to this order is slash(p)-m-Sigma(p). Retain the SAME photon subtraction in both integrals.

After Wick rotation, D_E(k)=(L^2-lambda^2)/[(k_E^2+lambda^2)(k_E^2+L^2)] is O(|k_E|^-4). On compact real Euclidean external momenta, the massive electron inverse E_E(p-k) is O(|k_E|^-1). Thus the self-energy tail is bounded by C integral_R^infinity r^3 r^-5 dr=C/R. Its differentiated tail and the vertex tail are bounded by C integral_R^infinity r^-3 dr. Positive masses bound the compact integration region. These estimates justify subtraction under one integral and differentiation there. They do not justify an unregulated Minkowski absolute integral.

## The matrix identity before integration

Write q=p'-p, E'=E(p'-k), E=E(p-k). Their inverse difference is

    E'^(-1)-E^(-1)=slash(q).

Multiplying on the left by E' and the right by E, in that order, gives

    E' slash(q) E = E-E'.

The order matters; the matrices need not commute. Contracting the vertex integrand with q therefore yields

    q_mu Lambda^mu(p',p)=Sigma(p)-Sigma(p').

No change of the loop integration variable was used. Adding q_mu gamma^mu=slash(q) proves

    q_mu Gamma^mu(p',p)
      =[slash(p')-m-Sigma(p')]-[slash(p)-m-Sigma(p)].

This is the one-loop Ward–Takahashi identity in the specified common prescription.

## Zero transfer and subtraction constants

Differentiate in q at q=0 with p fixed in the off-shell Euclidean domain. The vertex correction is smooth there by the common bounds above, so the derivative of q_mu Lambda^mu is Lambda^nu(p,p). The derivative of the self-energy difference is -partial Sigma(p)/partial p_nu. Hence

    Lambda^nu(p,p)=-partial Sigma(p)/partial p_nu.

Now add a local two-point counterterm delta_2 slash(p)-delta_m to the inverse propagator and a local vertex counterterm delta_1 gamma^mu to Gamma. In the difference of inverse propagators delta_m cancels. Comparing the new q coefficients in the same identity gives delta_1=delta_2, equivalently Z_1=Z_2 in this common multiplicative convention at the order considered.

This conclusion requires correlated subtraction conditions. Arbitrarily subtracting the two functions independently can violate the identity by a local term. Infrared-singular on-shell wavefunction constants need not become separately finite when lambda tends to zero; the regulated relation alone makes no such assertion.

## Source and limits

J. C. Ward, “An Identity in Quantum Electrodynamics,” Physical Review 78 (1950), 182, DOI 10.1103/PhysRev.78.182. The complete letter was inspected in the preserved slide reproduction identified in Chapter 46. The present finite-subtraction calculation supplies its own definitions, convergence domain and signs. It is not an all-orders proof, a proof of regulator preservation of every gauge identity, or a reconstruction of Gell-Mann–Low's full 1954 paper. A normal web request for that latter publisher PDF returned an access error in this continuation; its remaining pages are not claimed inspected.
