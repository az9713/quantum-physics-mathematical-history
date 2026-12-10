"""Apply independently requested C31 mathematical/source/figure repairs once."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/"chapters"/"ch31.html"
s=p.read_text(encoding="utf-8")
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a))
 s=s.replace(a,b)
rep(r"\(Q=I-P\), \(H_0P=0\), and \(D=QH_0Q\ge gQ\)",r"\(Q=I-P\), \(H_0=H_0^\dagger\), \(H_0P=0\), and \(D=QH_0Q\ge gQ\)")
rep(r"Exactly \(m\) eigenvalues lie below \(g-w\).",r"All compressed blocks are operators between \(P\mathcal H\) and \(Q\mathcal H\); \(D^{-1}\) and the inverses below mean inverses on \(Q\mathcal H\), not on the entire space. Hermiticity and \(H_0P=0\) also imply \(PH_0=0\), so there is no omitted unperturbed off-diagonal block. Exactly \(m\) eigenvalues lie below \(g-w\).")
rep(r"The positive coefficient in (31.17) is conditional on its orbital model.",r"The fourth-order coefficient in (31.17) is strictly positive for \(t\ne0\) and is zero for \(t=0\); this sign is conditional on its orbital model.")
rep(r"The first \(\sqrt2\) counts which hole transfers first; the second counts which remaining metal hole transfers into its own still empty ligand orbital.",r"""The factors and relative signs can be checked without treating holes as distinguishable particles. Order the spin orbitals in the \((L,p_x)\) sector before those in \((R,p_y)\), with up before down in each orbital. Work in the sector with exactly one hole in each of these two orbital sectors. Its ordered-creator identification with the tensor product of the two four-dimensional one-hole spaces is unitary. A transfer \(c_{p_x\sigma}^\dagger c_{L\sigma}\), or its adjoint, contains two fermion actions in the first sector and has the ordinary one-hole matrix there. A transfer in the second sector crosses the first sector twice, so its two prefix signs cancel. Disjoint even transfers therefore commute and act as the tensor-product matrices \(T_L\otimes I\) and \(I\otimes T_R\), each with coefficient \(-t\), preserving the order of the two spin slots.</p>
<p>For either a normalized spin singlet or any normalized triplet, write \(|00;a\rangle\) for neither hole transferred, \(|10;a\rangle,|01;a\rangle\) for one transfer, and \(|11;a\rangle\) for both. The transfer maps each indicated state with the same coefficient \(-t\) and the same spin coefficients. Hence \(H|00;a\rangle=-t(|10;a\rangle+|01;a\rangle)\), while the hopping part of \(H(|10;a\rangle+|01;a\rangle)/\sqrt2\) is \(-\sqrt2t(|00;a\rangle+|11;a\rangle)\). The odd one-transfer combination decouples. This proves both \(-\sqrt2t\) entries in (31.19), including their relative sign; the two paths add rather than cancel.""")
rep(r"For orthonormal real or complex spatial orbitals \(u,v\) and a symmetric spin-independent pair interaction \(W\),",r"For orthonormal real or complex spatial orbitals \(u,v\) and a Hermitian spin-independent pair interaction \(W=W^\dagger\) commuting with interchange of the two spatial slots,")
rep(r"have energies \(D\pm K_{\rm dir}\): expanding the four terms gives the result.",r"have expectations \(D\pm K_{\rm dir}\): expanding the four terms gives the result. Equivalently these are the energies of the one-dimensional compressions onto those normalized spatial vectors. They are not generally eigenvalues of the full \(W\), which may connect them to other spatial configurations.")
rep(r"Therefore \(J_{\rm dir}=E_T-E_S=-2K_{\rm dir}\).",r"Within this two-orbital restricted model, therefore, \(J_{\rm dir}=E_T-E_S=-2K_{\rm dir}\).")
rep(r"This is the spin contraction behind the source's (19). The remaining sign depends on which internal multiplet was retained and on the exchange integral.",r"""This is the spin contraction behind the source's (19). To close the source's algebra in its displayed convention, write \(X=\boldsymbol\sigma_{d_1}\cdot\boldsymbol\sigma_{p_1}\), \(Y=\boldsymbol\sigma_{p_2}\cdot\boldsymbol\sigma_{d_2}\), and \(Z=\boldsymbol\sigma_{d_1}\cdot\boldsymbol\sigma_{d_2}\). The ligand singlet has \(\langle X\rangle=\langle Y\rangle=0\) and \(\langle XY\rangle=-Z\). The single-direction contributions printed in (17) and (17′), pp. 353–354, consequently reduce to
\[
 H_A^{\to}=\frac{b^2V_{pd}}4\langle(3+X)(1+Y)\rangle
          =\frac{b^2V_{pd}}4(3-Z),\qquad
 H_B^{\to}=\frac{b^2V_{pd}}4\langle(1-X)(1+Y)\rangle
          =\frac{b^2V_{pd}}4(1+Z).
\]
Since \(Z=4\boldsymbol s_1\cdot\boldsymbol s_2\), the dimensionless-spin exchange coefficients for one direction are respectively \(-b^2V_{pd}\) and \(+b^2V_{pd}\). The equal reverse process doubles each only when the two directional matrix elements and denominators are equal; unequal ions require adding their separate contributions.</p>
<p>For finite internal splitting the source's (20) replaces \(P_T\) by the weighted operator \(P_T+x^2P_S\), with \(x=\Delta E_{\parallel}/\Delta E_{\rm antiparallel}\), \(0\le x\le1\). Its eigenvalues are \(1,x^2\), so it is not an idempotent for \(0\lt x\lt1\). Substitution in printed (21) gives
\[
 H_x^{\to}=\frac{b^2V_{pd}}4
 \langle[(3+x^2)+(1-x^2)X](1+Y)\rangle
 =\frac{b^2V_{pd}}4[(3+x^2)-(1-x^2)Z].
\]
The spin splitting therefore vanishes at \(x=1\), when the two internal denominators coincide. This is a weighted sum of denominators, not an exact projection onto one multiplet. We retain the \(V_{pd}\) convention of the displayed (17)/(17′)/(21); the preceding definitions (9)–(11) alone do not license silently changing its sign or prefactor.""")
rep(r"with \([J_x,J_y]=iJ_z\).",r"with \(J_x,J_y,J_z\) Hermitian and the full cyclic algebra \([J_x,J_y]=iJ_z\), \([J_y,J_z]=iJ_x\), \([J_z,J_x]=iJ_y\). Equivalently \(J_\pm=J_x\pm iJ_y\) are adjoints, \([J_z,J_\pm]=\pm J_\pm\), and \([J_+,J_-]=2J_z\). The local spin matrices and their tensor sums satisfy all these identities: the \(z\)-commutators follow by their one-step weight changes, the ladder commutator by the difference of the two squared coefficients, and operators in different tensor factors commute.")
rep(r"The number of highest multiplets of label \(j\) is this count at \(j\) minus its count at \(j+1\). Counting the integer-spaced pairs gives one exactly for \(j=|L-S|,\ldots,L+S\), zero otherwise.",r"""On the allowed unit-spaced weight lattice that count is
\[
 d_m=\max\{0,\ \min(L,m+S)-\max(-L,m-S)+1\}.
\]
Indeed the first weight must lie in the intersection \([-L,L]\cap[m-S,m+S]\); both endpoints lie on its weight lattice for an allowed total \(m\). Outside the allowed total lattice the count is zero. For \(m\ge0\), this is \(2\min(L,S)+1\) up to \(m=|L-S|\), then \(L+S-m+1\) up to \(L+S\), and zero above. Every multiplet of label at least \(j\) contributes one vector at weight \(j\), so the number starting at \(j\) is \(d_j-d_{j+1}\). The displayed count gives one exactly for \(j=|L-S|,\ldots,L+S\), zero otherwise.""")
rep(r"For fixed \(K\) and graph, the retained quadratic energies scale as \(JS\), whereas this remainder is of order \(J\); the relative expansion parameter is an occupation scale divided by \(S\).",r"For fixed \(K\) and graph, excitation coefficients of \(H_2-E_{\rm N}I\) scale as \(JS\), whereas this absolute remainder is of order \(J\). The extensive reference \(E_{\rm N}=-JN_bS^2\) has already been retained exactly. An occupation scale divided by \(S\) measures the coefficient expansion; it is not a uniform relative eigenvalue error near a vanishing excitation.")
start=r"Take a periodic hypercubic lattice with every side length even"
end=r"The regulator has units energy."
i=s.index(start);j=s.index(end,i)
s=s[:i]+r"""Take a periodic hypercubic lattice \(\Lambda=\prod_\nu\mathbb Z/L_\nu\mathbb Z\) with every side length even and at least four, spacing one, \(z=2d\), and \(M=N/2\). The even-parity sites \(A\) form an index-two subgroup of \(\Lambda\); the odd sites \(B=r_0+A\) are its coset. Choose any set \(\mathcal R\) of one representative from every pair \(k,k+Q\) in the full discrete reciprocal torus, \(Q=(\pi,\ldots,\pi)\). It need not be closed under negation. Define \(a_k=M^{-1/2}\sum_{i\in A}e^{-ik\cdot r_i}a_i\), and similarly \(b_k\) over \(B\). A nontrivial character summed over \(A\) vanishes, since translating the sum by a group element with nonunit character value multiplies it by that value. The only characters trivial on \(A\) have momentum \(0,Q\). Thus distinct representatives are orthogonal. Summing over the coset adds a unit phase and has the same orthogonality. This proves both inverse transforms \(a_i=M^{-1/2}\sum_{k\in\mathcal R}e^{ik\cdot r_i}a_k\), and similarly for \(b_j\), and proves their unitarity and CCR.</p>
<p>Extend these definitions to all reciprocal momenta by \(a_{k+Q}=a_k\), \(b_{k+Q}=-b_k\), as follows directly from the parities of their sites. Each site's number occurs \(z\) times in the bond sum, and \(\sum_\delta e^{ik\cdot\delta}=z\gamma_k\), \(\gamma_k=d^{-1}\sum_\nu\cos k_\nu\), with \(\gamma_{k+Q}=-\gamma_k\). For \(l=[-k]\in\mathcal R\), write \(-k=l+\epsilon_kQ\) modulo reciprocal periods. Fourier orthogonality in \(\sum_{i\in A,\delta}a_i b_{i+\delta}\) sets the second representative to \(l\); its neighbor factor is \(z\gamma_l=z(-1)^{\epsilon_k}\gamma_k\). Hence the bond sum is exactly \(z\sum_{k\in\mathcal R}\gamma_k a_k b_{-k}\), with \(b_{-k}=(-1)^{\epsilon_k}b_l\) understood in this extended convention. The map \(k\mapsto l\) is a permutation, and these signs preserve all CCR, so these are independent two-mode blocks. A self-inverse class has either \(-k=k\), requiring no sign, or \(-k=k+Q\); in the latter case every \(\cos k_\nu=0\), so \(\gamma_k=0\) and its anomalous term vanishes. No momentum class is omitted.</p>
<p>Add \(h\sum_i n_i\), \(h\gt0\), and set \(A=zJS+h\), \(B_k=zJS\gamma_k\). Then
\[
 H_{2,h}=E_{\rm N}+\sum_{k\in\mathcal R}
 [A(a_k^\dagger a_k+b_{-k}^\dagger b_{-k})
    +B_k(a_k b_{-k}+a_k^\dagger b_{-k}^\dagger)].
 \tag{31.28}
\]
Here \({\rm MBZ}\) in subsequent sums means this representative set \(\mathcal R\) with the extended sign convention. """+s[j:]
rep(r"differentiating the uniformly convergent geometric series for \(0\le q\lt1\)",r"differentiating the geometric series locally uniformly on every \(0\le q\le q_0\lt1\), where both the series and its derivative are dominated by convergent numerical series")
rep(r"one quadratic restoring coefficient vanishes",r"two restoring coefficients vanish, one in each of the rotated coordinates \(x_+,x_-\)")
rep(r"By permutation symmetry within each maximal sublattice,",r"The maximal sublattice multiplet is permutation invariant: its highest vector is the unique fully polarized product, fixed by every site permutation, and its repeated total-lowering vectors remain fixed because total lowering commutes with every permutation. They span that maximal multiplet by the ladder construction. Therefore")
rep(r"For a large triangular lattice, a nearest-neighbor product covering has",r"For an exact finite comparison choose a periodic triangular lattice with both periods multiples of six (at least six), \(N\) even and coordination \(z=6\). Horizontal adjacent pairs give a perfect nearest-neighbor matching, and the colour \(m+2n\) modulo three on sites \(m e_1+n e_2\), with neighbor differences \(e_1,e_2,e_2-e_1\), supplies a compatible three-colouring. A nearest-neighbor product covering then has")
rep(r"with a known ionic form factor and the transverse polarization tensor",r"with a known ionic form factor, nonzero \(q\) so \(\hat q=q/|q|\) is defined, and the transverse polarization tensor")
rep(r"with normalized eigenvectors \(|m\rangle\)",r"with an orthonormal complete energy eigenbasis \(|m\rangle\)")
rep(r"An inelastic dimer line can locate \(J_{\rm ex}\). The uniform total spin annihilates its singlet, but \(s_1^z-s_2^z\) takes the singlet to the zero-projection triplet: apply the diagonal eigenvalues to its two components. The spatial phase factors select this difference at an appropriate wavevector.",r"An inelastic dimer line can locate \(J_{\rm ex}\). On the pure spin singlet, \(s_1^z-s_2^z\) gives the normalized zero-projection triplet \(T_0\), as its diagonal action on the two components verifies. On the actual Hubbard ground state \(G=(S+rD_+)/\sqrt{1+r^2}\), however, this operator gives \(T_0/\sqrt{1+r^2}\), because both doublons have zero local spin. The line weight is reduced by \(1/(1+r^2)\). Spatial phases select the difference when \(q\cdot(r_1-r_2)=\pi\) modulo \(2\pi\), and the measured component must also survive the transverse polarization projector.")
rep(r"For an ideal pair with singlet energy zero and triplet energy \(J\),",r"For an ideal spin-only pair with singlet energy zero and triplet energy \(J\) (not the full finite-temperature Hubbard dimer, whose additional charge states change its partition function),")
rep(r"It is exponentially suppressed for \(k_BT\ll J\)",r"For \(J\gt0\) it is exponentially suppressed for \(k_BT\ll J\)")
rep(r"The direct ratio in §31.3 gives the same value:",r"This nondegenerate differentiation and the direct ratio concern \(t\ne0\). At \(t=0\), the entire singly occupied singlet–triplet space is a degenerate ground space, every vector in it has zero doublon weight, and the ratio \(r=-E_-/(2t)\) is undefined. For \(t\ne0\), the direct ratio in §31.3 gives the same value:")
rep(r"The first removes the metal-doublon path but leaves \(J^{(4)}=8t^4/[\Delta^2(2\Delta+U_p)]\gt0\).",r"The first removes the metal-doublon path but leaves \(J^{(4)}=8t^4/[\Delta^2(2\Delta+U_p)]\), strictly positive when \(t\ne0\) and zero at \(t=0\).")
p.write_text(s,encoding="utf-8")
p=ROOT/"code"/"ch31_compute.py";s=p.read_text(encoding="utf-8")
s=s.replace('gap=(np.sqrt(1+16*ts**2)-1)/2','gap=8*ts**2/(np.sqrt(1+16*ts**2)+1)')
s=s.replace('[(4*t*t-(np.sqrt(1+16*t*t)-1)/2) for t in ts]','gap**2')
# Use Unicode escapes in Python source to prevent transport encoding corruption.
s=s.replace('metalâ€“ligand','metal\\u2013ligand').replace('q / Ï€','q / \\u03c0')
p.write_text(s,encoding="utf-8")
print("C31 requested mathematical/source/figure repairs applied.")
