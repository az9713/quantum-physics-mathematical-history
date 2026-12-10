# C60 conjugate-doublet reconstruction — Luna independent check

## Exact note and source material

Reviewed `book/research/ch60-conjugate-doublet-reconstruction.md`, SHA-256 `7d44fa862e8fb815506b8f36450a93f3f33b7897ee8a1cd3a8b50040883bfa32`. I inspected the cited local original page captures for printed pp. 1264–1265 (`ch60-weinberg-p1264-hires.png` and `ch60-original-1265-recheck.png`) and verified the source PDF hash stated in the note. No C60 HTML was opened or changed.

## Independent algebra check

For \(\epsilon=i\sigma_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix}\) and an arbitrary (U\in SU(2)), direct multiplication gives \(\epsilon U^*=U\epsilon\). Thus, if \(\chi\mapsto U\chi\), then \(H=\epsilon\chi^*\mapsto UH\). Complex conjugation reverses hypercharge, so (Y_H=+1/2) for (Y_\chi=-1/2). With (Q=T_3+Y), (H=((\chi^-)^*,-(\chi^0)^*)^T) has charges (+1,0). The Yukawa \(-y_e\bar L H R+\mathrm{h.c.}\) is an SU(2) singlet and has total hypercharge \(-Y_L+Y_H+Y_R=0\) for the stated (Y_L=Y_\chi=-1/2, Y_R=-1\).

For \(\langle\chi\rangle=(\lambda/\sqrt2,0)^T\) with real \(\lambda\), (H\)'s lower component is (-\lambda/\sqrt2). The term therefore gives (+(y_e\lambda/\sqrt2)\bar e_L e_R+\mathrm{h.c.}\), whose physical mass magnitude is \(|y_e\lambda|/\sqrt2\); a field phase absorbs the sign. The literal same-index \(\bar L\chi R\) has hypercharge (+1/2-1/2-1=-1\) under these declared conventions and its neutral upper vev couples \(\bar\nu_L\) to (e_R\), so it is not the constructed invariant.

The normalization comparison is algebraically consistent if the source scalar kinetic coefficient is ½ relative to the canonical complex-scalar term: setting \(\chi=\phi_W/\sqrt2\) gives the source vev \(\lambda/\sqrt2\); matching the Yukawa magnitude requires \(|y_e|=\sqrt2|G_e|\), and then the modern mass is \(|\lambda G_e|\). The inspected source pages visibly state the compact Yukawa expression on printed p.1264 and the vev and (m_e=\lambda G_e\) on p.1265. The note correctly avoids treating the modern alternative as a decoding of that compact source notation.

## Bounded verdict

PASS for the explicit modern conjugate-doublet model and the conditional normalization arithmetic. The source-level component map/contraction remains unresolved, as do the source's differing covariant-derivative signs and their representation convention. This note does not infer author intent, an erratum, or a historical correction; its boundaries are accurate.

## Narrow C60 successor transfer

Terra43 inserted the reviewed modern-alternative paragraph into `book/chapters/ch60.html`. I compared the exact preserved predecessor `book/research/ch60-candidate-74a69110.html` (SHA-256 `74a691100eae37bf85ab06e7a8ca4f1e8f9ab63d341dec4bb4b0257dc09dd807`) with `book/research/ch60-candidate-aa1465fc.html` and the live chapter; the successor and live chapter both hash to `aa1465fc3b5651ecc5b922d1870a5f973541e52eb354cd29e6f73a1d18350447`. The supplied `ch60-aa1465fc-successor.diff` and an independent byte-line comparison show exactly one inserted paragraph, with no removals.

That paragraph faithfully limits the claim: it states a concrete fundamental-doublet convention, pseudoreal conjugate map, hypercharge-invariant Yukawa term, resulting electron mass, and conditional kinetic-normalization match. It explicitly says the calculation does not establish Weinberg's intended implicit contraction or explain the compact source notation. I rechecked the inserted equations against the independently reviewed note and inspected printed pp.1264–1265 captures. The exact-hash mathematical/source transfer passes. No C60 HTML rendering or print check was performed.

## Current reconstruction note: exact-hash source/normalization recheck

I reread `book/research/ch60-conjugate-doublet-reconstruction.md` at current SHA-256 `ea5fdf265a43c243b02dc67f632a6515cb65796e1e31c79420c99f5398e34245`, including its added U(1)-charge argument and review-status correction. This is a current-note review, not a claimed byte-diff transfer from the previously reviewed note hash `7d44fa862e8fb815506b8f36450a93f3f33b7897ee8a1cd3a8b50040883bfa32`.

The algebraic conclusions remain correct under the note's explicitly stipulated modern convention `Q=T3+Y`, `Y_L=Y_χ=−1/2`, `Y_R=−1`. The bilinear `bar L χ R` has total hypercharge `−Y_L+Y_χ+Y_R=+1/2−1/2−1=−1`; changing the component order cannot repair a U(1) charge mismatch. With `ε=iσ₂`, direct multiplication gives `εU*=Uε` for `U∈SU(2)`, so `H=εχ*` is a fundamental with `Y_H=+1/2`; `bar L H R` has charge `+1/2+1/2−1=0`. Its component expansion places the neutral-χ upper vev in the `bar e_L e_R` term, while the same-index `bar L χ R` pairs that vev with `bar ν_L e_R` and remains noninvariant in this chosen model.

The source normalization crosswalk is also correct and explicitly conditional. The inspected Weinberg p.1264 Eq. (4) has scalar kinetic coefficient magnitude `1/2`; replacing the source-normalized field by `χ=φ_W/√2` turns `−(1/2)|Dφ_W|²` into the canonical `−|Dχ|²` in the source's mostly-minus convention, with `|⟨χ⁰⟩|=|λ|/√2`. The modern mass is `|y_eλ|/√2`; setting `|y_e|=√2|G_e|` reproduces the magnitude `|λG_e|` printed on p.1265. Original page images `ch60-weinberg-p1264-hires.png` and `ch60-original-1265-recheck.png` visibly support the kinetic coefficient, real-λ statement, and mass relation.

**Bounded PASS** for the current reconstruction note's modern charge algebra and conditional normalization matching. It does not resolve Weinberg's compact contraction, identify his component transformation law, or establish an erratum or intent. No C60 HTML preview/render/print was attempted; its explicit refusal remains in force.
