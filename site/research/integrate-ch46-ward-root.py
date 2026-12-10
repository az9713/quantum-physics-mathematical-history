from pathlib import Path
B=Path(__file__).resolve().parents[1]
p=B/'chapters/ch46.html';s=p.read_text(encoding='utf-8')
assert 'id="ward-regulated"' not in s
new=r'''<h3 id="ward-regulated">The vertex–self-energy identity with a common regulator</h3>
<p>Ward's zero-transfer relation can be proved directly in the same photon-subtraction prescription as the magnetic calculation. Initially work off shell in a complex domain admitting Wick rotation, with \(m&gt;0\), \(0&lt;\lambda&lt;L\). Put</p>
\[
\begin{aligned}
D(k)&=\frac1{k^2-\lambda^2+i0}-\frac1{k^2-L^2+i0},\\
E(r)&=(\not r-m)^{-1},\qquad q=p'-p,\\
\Sigma(p)&=-ie^2\int\frac{d^4k}{(2\pi)^4}
\gamma^\alpha E(p-k)\gamma_\alpha D(k),\\
\Lambda^\mu(p',p)&=-ie^2\int\frac{d^4k}{(2\pi)^4}
\gamma^\alpha E(p'-k)\gamma^\mu E(p-k)\gamma_\alpha D(k).
\end{aligned}
\]
<p>The inverse notation is used before taking boundary values. In the Euclidean domain the photon subtraction is \(O(|k|^{-4})\), and the massive electron inverse is \(O(|k|^{-1})\), uniformly on compact external-momentum sets. The self-energy radial tail is therefore bounded by \(C\int_R^\infty r^{-2}dr\); its derivative and the vertex have bounds \(C\int_R^\infty r^{-3}dr\). Positive masses bound the compact integration region. Thus the following subtractions and derivatives under the common integral are justified.</p>
<div class="proof"><p>Set \(E'=E(p'-k)\), \(E=E(p-k)\). Since \(E'^{-1}-E^{-1}=\not q\), ordered matrix multiplication gives \(E'\not qE=E-E'\). Contracting the vertex under the integral consequently yields \(q_\mu\Lambda^\mu=\Sigma(p)-\Sigma(p')\), without shifting a divergent integration variable. Therefore, through this loop order,</p>
\[
\begin{aligned}
q_\mu\Gamma^\mu(p',p)&=S^{-1}(p')-S^{-1}(p),\\
\Gamma^\mu&=\gamma^\mu+\Lambda^\mu,\qquad
S^{-1}(p)=\not p-m-\Sigma(p).
\end{aligned}
\]
<p>Differentiate at \(q=0\) with \(p\) fixed off shell. Smoothness in the stated domain gives \(\Lambda^\nu(p,p)=-\partial\Sigma(p)/\partial p_\nu\). Add the local terms \(\delta_2\not p-\delta_m\) to \(S^{-1}\) and \(\delta_1\gamma^\mu\) to \(\Gamma^\mu\). The mass term cancels between the two inverse propagators, and comparison of the remaining \(\not q\) coefficients forces \(\delta_1=\delta_2\), or \(Z_1=Z_2\) in this common convention.</p></div>
<p>This proof requires the same regulator and correlated subtraction conditions for both functions. It does not assert that infrared-divergent on-shell wavefunction constants become separately finite as \(\lambda\to0\), or that this photon subtraction preserves every gauge identity at every order. The derivation is a modern reconstruction of the relation in Ward's one-page letter; it is distinct from a full reconstruction of Gell-Mann–Low's inaccessible technical pages.</p>
'''
anchor='<h2 id="sources">'
assert anchor in s;s=s.replace(anchor,new+anchor,1)
# Repair grammar in the preceding domain qualification.
s=s.replace('coefficient constraint, it reduces','coefficient constraint, reduces')
p.write_text(s,encoding='utf-8')
print('Integrated common-regulator Ward proof.')
