"""Integrate directly authored source corrections. No browser actions."""
from pathlib import Path
import re
B=Path(__file__).resolve().parents[1]
p=B/'chapters/ch46.html'
s=p.read_text(encoding='utf-8')
s=s.replace('Magnetic moment (§5): source-text discrepancy.','Magnetic moment (§5): regulator domain and source collation.')
s=s.replace('There is also an unresolved discrepancy in the APS text extraction:', 'A comparison in the APS text extraction needs particular care:')
s=s.replace('the displayed equation (58) for the unregulated \\(I_2\\)', 'the displayed regulated equation (58), if evaluated as a single species outside the coefficient constraint,')
s=s.replace('but C46 does not present these as an independently reconstructed historical calculation until the original page images or a reliable alternative collation settle whether the mismatch lies in extraction, notation, or print. This is an explicit open source/math item, not a discharged proof.',
'''but this single-species comparison does not establish a contradiction: a constrained species formula has the additive representative freedom proved below. C46 does not claim a complete reconstruction of the original tensor manipulations from this text layer. Exact page-image collation remains open; neither an extraction error nor an original erratum has been established.''')
s=s.replace('even though the unregulated value disagrees with the adjacent extracted prose.', 'while its isolated physical-species value differs from the separately reported unregulated value.')
s=s.replace('With its displayed prefactor \\(P=\\pi/(4m^2)\\), the unregulated dimensionless integral is', 'With its displayed prefactor \\(P=\\pi/(4m^2)\\), its isolated physical-species integral is')
s=s.replace('both this regulated value and the unregulated value', 'both this regulated value and the isolated-species value')
s=s.replace('This is an arithmetic exclusion of a proposed repair, not authentication of the extraction or a correction to the original publication. The original equation image and its complete conventions remain necessary.',
'''This excludes that particular multiplicative repair. It does not establish an error in the source, because the isolated-species substitution can lie outside the regulator identity's domain. The following qualification supersedes any stronger inference from this comparison.''')
anchor='<h2 id="sources">'
new=r'''<h3 id="regulator-domain">A constrained formula cannot determine an isolated species</h3>
<div class="prop"><strong>Regulator-domain lemma.</strong><p>If \(R=P\sum_i c_i K(a_i)\) is established only for \(\sum_i c_i=0\), then \(K\) and \(K+b\), for any constant \(b\), represent exactly the same regulated quantity.</p></div>
<div class="proof"><p>Subtract the two representations: their difference is \(Pb\sum_i c_i=0\). However, the substitution \(c_0=1,c_{i&gt;0}=0\) violates the constraint and changes the isolated value by \(Pb\). With further moment constraints, adding any polynomial in their span is equally invisible. Thus the regulated identity alone cannot specify that out-of-domain evaluation.</p>
<p>Here choose \(\widetilde K=K+1/3\). Then \(P\widetilde K(0)=\pi/(6m^2)\), while
\[
P[\widetilde K(0)-\widetilde K(a)]
=P[K(0)-K(a)]\longrightarrow\frac{\pi}{8m^2}.
\]
Both reported values can therefore coexist with an unchanged constrained formula. This is a demonstration of logical compatibility, not evidence that Pauli and Villars actually used this representative shift. Their §5 and additional remark A warn that tensor decomposition and changes of variables before invariant regularization need separate justification. Identifying their exact unconstrained expression still requires that derivation and reliable collation; the naive substitution does not identify a typo.</p></div>
<p>Deletion of heavy terms before integration also needs a uniform-integrability argument. For example, \(f_A(x)=A^{-1}e^{-x/A}\) on \(x\ge0\) tends pointwise to zero as \(A\to\infty\), but \(\int_0^\infty f_A(x)\,dx=1\), by \(x=Au\). An integrable common majorant cannot exist, since dominated convergence would then give zero. The magnetic calculation's actual surviving constant is derived by its antiderivative; this example explains the logical hazard without replacing that derivation.</p>
'''
assert anchor in s and 'id="regulator-domain"' not in s
s=s.replace(anchor,new+anchor,1)
p.write_text(s,encoding='utf-8')
p=B/'chapters/ch61.html';s=p.read_text(encoding='utf-8')
s=s.replace('Author-hosted original-format PDF acquired; printed pp. 167 and 171 inspected as images; selected surrounding text searched. Only the model setup and separation of ultraviolet and infrared issues are attributed to inspected pages.',
'''Author-hosted original-format PDF acquired. The preserved full-reading record documents inspection of all 22 original page images, printed pp. 167–188. The paper treats several distinct scalar representations; its all-orders regulator-consistency route is discussed without that full proof being displayed there. Full page inspection is not a proof of equivalence to this chapter's selected model or B12 prescription.''')
s=s.replace('Author-hosted PDF acquired; printed p. 194 and selected sections inspected. No constructive nonperturbative claim is inferred.',
'''Author-hosted PDF acquired. The preserved full-reading record documents inspection of all 25 page images, printed pp. 189–213, including the overlap analysis, appendices and anomaly limitations. The article excludes zero-mass infrared difficulties. Full inspection does not establish equivalence to the fixed-original-parameter B12 subtraction scheme or a constructive nonperturbative result.''')
s=s.replace("§61.3 proves only one closed gauge-kinetic direction, not assumption (iv).",
'''The direct proof volume now supplies the gauge-fixing transport, auxiliary compatibility, consistency identity, and the conditional use of the finite minimal source-complex classification. Its <a href="../bridges/ch61-causal-proof.html#proof-11">restoration proof</a> identifies exactly which analytic and coefficient-space hypotheses still have to match this scheme; none follows from graphwise convergence alone.''')
assert 'id="restoration-consistency"' not in s
anchor='<h2 id="sources">'
if anchor not in s:
    anchor=re.search(r'<h2[^>]*>61\.[^<]*[Ss]ources[^<]*</h2>',s).group(0)
new=r'''<h3 id="restoration-consistency">Consistency at a first nonzero breaking</h3>
<p>The all-orders algebra can be separated from the analytic premise without weakening either. In full canonical coordinates let \(\mathcal D(\Gamma)=(\Gamma,\Gamma)/2\) and \(\mathcal B_\Gamma F=(\Gamma,F)\). The effective action is even. Setting all three arguments of the odd Jacobi identity equal to \(\Gamma\) gives three identical terms with coefficient \(-1\); hence \((\Gamma,(\Gamma,\Gamma))=0\). If \(\mathcal D(\Gamma)=\hbar^n\Delta_n+O(\hbar^{n+1})\) and \(\Gamma=\Sigma+O(\hbar)\), the order-\(n\) coefficient of this exact identity is \(\mathcal B_\Sigma\Delta_n=0\). This conclusion does not assume nilpotence at a broken quantum action.</p>
<p>If the analytic construction places \(\Delta_n\) in the stated local polynomial complex, the auxiliary identities transport it to the minimal complex. Its finite ghost-one classification supplies \(\Delta_n=\mathcal B_\Sigma X_n\), with a primitive preserving the linear auxiliary normalizations. Direct expansion gives</p>
\[
\begin{aligned}
\mathcal D(\Gamma-\hbar^nX_n)
={}&\mathcal D(\Gamma)-\hbar^n(\Gamma,X_n)\\
&+\frac{\hbar^{2n}}2(X_n,X_n)
=O(\hbar^{n+1}).
\end{aligned}
\]
<p>Here replacing \(\Gamma\) by \(\Sigma\) in the middle term costs one extra loop, and \(2n\ge n+1\). The induction and the four invariant parameter directions are developed step by step in the <a href="../bridges/ch61-causal-proof.html#proof-11">proof volume</a>. What remains unproved is the complete matching analytic hypothesis for the B12 effective action, including the common nonlinear normalization, localized-to-constant-coupling passage and parameter coefficient class. Calling this a completed B12 all-orders theorem would omit those premises.</p>
'''
s=s.replace(anchor,new+anchor,1);p.write_text(s,encoding='utf-8')
print('Integrated regulator-domain qualification, C61 consistency proof, and original-reading coverage.')
