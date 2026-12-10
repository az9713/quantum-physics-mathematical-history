# C51 Appendix II vertex identity: proof record

## Statement and scope

In Lee's separate charged-scalar fixed-doublet model, let the bare coupling be real and nonzero, the positive meson mode have energy \(\omega_k>0\) in volume \(\Omega\), and the physical proton and neutron be stable, degenerate one-particle states of mass \(m\). Assume positive Hilbert metric, nonzero external residue \(Z_2>0\), that \(m\) is the lowest energy in the proton sector and a lower bound in the neutron sector, and that the stated two-sided Cesàro limits isolate the one-particle poles without a degenerate same-quantum-number contaminant. Let \(\tau_-=|N_{\rm bare}\rangle\langle P_{\rm bare}|\), so \(\|\tau_-\|=1\). Choose bare/physical proton and neutron phases so both bare–physical overlaps are positive real, and choose the charged-field phase consistently with \(\Gamma_c(m,m)=+1\). Under these assumptions Lee's Appendix II normalization identity is

\[\frac{g_c}{g}=\frac{Z_2}{Z_1}=\langle N|\tau_-|P\rangle.\]

This model is not the neutral \(V\leftrightarrow N+\theta\) sector solved in §51.7. The identity does not establish that the cutoff-removal limit or an interacting continuum theory exists.

## 1. Proper-vertex normalization

Let \(S'(p_0)\) be the full nucleon propagator and \(\Gamma(p_0,p'_0)\) the exact proper charged-scalar vertex with the explicit bare factor \(g\) removed. Lee defines \(S'=Z_2 S_c\) and \(\Gamma=Z_1^{-1}\Gamma_c\), with unit normalizations

\[\lim_{p_0\to m}(p_0-m)S_c(p_0)=1,\qquad \Gamma_c(m,m)=1,\qquad g_c=gZ_2Z_1^{-1}.\]

Consequently \(\Gamma(m,m)=Z_1^{-1}\), and \(g_c/g=Z_2\Gamma(m,m)\). Here \(Z_2\) is the squared overlap of a physical nucleon with its bare one-particle state, as in Lee's theorem 1; it is a residue, not the separate conversion-model \(Z\).

## 2. Retarded oscillator line

The canonical oscillator equation from the linear charged-scalar coupling is

\[i\partial_t a_k(t)=[a_k,H]=\omega_k a_k(t)+gC_k\tau_-(t),\qquad C_k=(2\omega_k\Omega)^{-1/2}.\]

Set \(b_k(t)=e^{i\omega_k t}a_k(t)\). Then \(\partial_t b_k(t)=-igC_ke^{i\omega_k t}\tau_-(t)\). Integrating with the retarded boundary condition from \(-\infty\) to \(t_3\) gives

\[a_k(t_3)=a_k^{\rm in}(t_3)-igC_k\int_{-\infty}^{t_3}e^{-i\omega_k(t_3-t'')}\tau_-(t'')\,dt''.\]

For \(\Delta=t_3-t''>0\), the response kernel is \(-i\theta(\Delta)e^{-i\omega_k\Delta}C_k\). With Lee's reversed variable \(\tau=t''-t_3=-\Delta\), this is

\[f_k(\tau)=-i\theta(-\tau)e^{i\omega_k\tau}C_k=\frac1{2\pi}\int_{-\infty}^{\infty}\frac{e^{ip_0\tau}}{(p_0-\omega_k+i0)\sqrt{2\omega_k\Omega}}\,dp_0.\]

The last equality follows by closing the Fourier contour in the lower half-plane for \(\tau<0\); there is no pole contribution for \(\tau>0\). Thus the line in Lee's equation (A20) is the exact retarded response of the linearly driven oscillator, not a freely assumed dressed-meson propagator.

The solution also has the homogeneous term \(a_k^{\rm in}(t_3)\). We do not discard it in an unprojected correlator. In the simultaneous external-pole limit with \(t_1>t_3>t_2\), it contributes \(\langle N|a_k^{\rm in}|P\rangle\). Assume the asymptotic oscillator obeys \([H,a_k^{\rm in}]=-\omega_k a_k^{\rm in}\), the proton energy \(m\) is the lowest energy in its charge sector, and the neutron-sector spectrum is bounded below by \(m\). A nonzero \(a_k^{\rm in}|P\rangle\) would have energy \(m-\omega_k<m\) in the neutron sector, which contradicts that lower bound. Hence the homogeneous term vanishes only in this pole-projected zero-incoming-meson channel. Equal-time canonical boson–nucleon commutators vanish, so differentiating the original time-ordered correlator gives no contact term at coincident times. No commutation of \(a_k^{\rm in}\) with interacting nucleon fields is assumed.

## 3. Connected three-point function and pole residues

Define

\[A_k(t_1,t_3,t_2)=\langle0|T\,\psi_N(t_1)a_k(t_3)\psi_P^\dagger(t_2)|0\rangle_c.\]

After the just-proved pole-channel removal of the homogeneous term, the connected/one-particle-irreducible decomposition is obtained by cutting the two connected external nucleon lines: the remaining amputated kernel is the exact proper vertex \(g\Gamma\). Restoring those lines and inserting the oscillator response just derived yields the sourced contribution

\[A_k=g\int dt\,dt'\,dt''\;S'(t_1-t)\Gamma(t-t'',t'-t'')S'(t'-t_2)f_k(t''-t_3).\]

This is Lee (A19)–(A20) in the pole-projected retarded channel; \(\Gamma\) contains all proper corrections, so this factorization is not tree-level perturbation theory. The assumption that the selected isolated neutron/proton poles are also the lowest states in their charge sectors is essential to the homogeneous-mode argument.

Use time translation to set \(t_3=0\). Define the simultaneous pole projection

\[\mathcal P A_k=\lim_{T_1,T_2\to\infty}\frac1{T_1T_2}\int_0^{T_1}dt_1\int_{-T_2}^0dt_2\,e^{im(t_1-t_2)}A_k(t_1,0,t_2).\]

The Cesàro averages suppress every spectral term with nonzero energy mismatch. Under the stated isolation/nondegeneracy assumption, inserting complete energy eigenstates into \(A_k\) leaves the physical neutron and proton intermediate states. Each external bare-field overlap contributes \(+\sqrt{Z_2}\) in the declared phase convention; their product is \(+Z_2\), so

\[\mathcal P A_k=Z_2\langle N|a_k(0)|P\rangle.\]

Alternatively, apply the same projection to the connected/one-particle-irreducible factorization. The two full nucleon propagators each contribute residue \(Z_2\), and the retarded line carries the energy difference from a nucleon of energy \(m\) to the intermediate nucleon-plus-meson state of energy \(m+\omega_k\). Its denominator is \(m-(m+\omega_k)=-\omega_k\). Hence

\[\mathcal P A_k=gZ_2^2\Gamma(m,m)(-\omega_k)^{-1}(2\omega_k\Omega)^{-1/2}.\]

Equating these expressions, dividing only by the assumed nonzero \(g\) and \(Z_2\), and using \(\Gamma(m,m)=Z_1^{-1}\), gives

\[\frac{Z_2}{Z_1}=g^{-1}(-\omega_k)\sqrt{2\omega_k\Omega}\,\langle N|a_k|P\rangle.\]

## 4. Equal-energy commutator

Because the exact states have equal energy,

\[\langle N|[a_k,H]|P\rangle=(E_P-E_N)\langle N|a_k|P\rangle=0.\]

Substituting the oscillator equation yields

\[0=\omega_k\langle N|a_k|P\rangle+g(2\omega_k\Omega)^{-1/2}\langle N|\tau_-|P\rangle.\]

Thus

\[\langle N|a_k|P\rangle=-g\omega_k^{-1}(2\omega_k\Omega)^{-1/2}\langle N|\tau_-|P\rangle.\]

Putting this into the preceding residue identity cancels \(g\), \(\omega_k\), the mode normalization, and the minus signs, leaving \(g_c/g=Z_2/Z_1=\langle N|\tau_-|P\rangle\). With normalized states in a positive metric, \(|g_c/g|\le\|\tau_-\|=1\) by Cauchy–Schwarz. Equality would require saturation of that operator-norm bound; no strict inequality is claimed without an additional non-saturation condition.

## Source mapping

Lee, “Some Special Examples in Renormalizable Field Theory,” *Physical Review* 95 (1954), Appendix II, printed pp. 1333–1334, equations (A10)–(A16), (A19)–(A24). The local scan images `ch51-lee-5.png` and `ch51-lee-6.png` show the original pages. This derivation follows their \(Z_1,Z_2,g,g_c\), \(A_k\), \(\Gamma\), retarded denominator, and oscillator-normalization conventions, while making the pole and limit assumptions explicit.
