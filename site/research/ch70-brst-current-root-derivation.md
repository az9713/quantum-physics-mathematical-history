# Explicit BRST-current Wick calculation and the intercept boundary

Root author derivation for independent Terra/Luna verification. This is not yet an accepted reader proof. Work in the formal free-field/Fock algebra; products at one point below are normal ordered. This calculation avoids importing a precomputed BRST-current OPE.

## Conventions

Put \(r=z-w\). The odd fields obey
\[
b(z)c(w)\sim c(z)b(w)\sim r^{-1},\qquad
b(z)b(w)\sim c(z)c(w)\sim0.
\]
The contraction of \(a\) derivatives at \(z\) and \(b\) at \(w\) is
\[
\partial_z^a b(z)\,\partial_w^b c(w)
\sim(-1)^a(a+b)!\,r^{-a-b-1},
\]
and the same formula holds with \(b,c\) interchanged. It follows directly by differentiating \(1/r\); there is no separate contour sign convention in this formula.

The even matter tensor commutes with both ghosts and satisfies
\[
T(z)T(w)\sim \frac{c_{\rm m}/2}{r^4}
+\frac{2T(w)}{r^2}+\frac{\partial T(w)}r.
\]
This is the already-derived matter Virasoro input, with \(c_{\rm m}=D\) for the free bosons used in C70. Define
\[
A=:cT:,\qquad B=:bc\partial c:,\qquad
C=\beta\,\partial^2c,\qquad j=A+B+C .
\tag{BR.1}
\]
Primes on \(c\) below denote derivatives at \(w\).

## 1. Matter-containing terms

Expand the odd product with its order retained:
\[
:c(z)c(w):=-r\,cc'-\frac{r^2}{2}cc''
-\frac{r^3}{6}cc'''+O(r^4).
\tag{BR.2}
\]
The minus signs come from \(c^{(n)}c=-cc^{(n)}\). Consequently
\[
A(z)A(w)\sim
-\frac{c_{\rm m}}2\frac{cc'}{r^3}
-\frac{c_{\rm m}}4\frac{cc''}{r^2}
-\frac{c_{\rm m}}{12}\frac{cc'''}r
-2\frac{cc'T}r.
\tag{BR.3}
\]
The last term is the \(r^1\) Taylor coefficient times \(2T/r^2\); the \(T'/r\) term multiplies \(c(w)^2=0\) at its only possible singular order.

In \(A(z)B(w)\), contract \(c(z)\) with \(b(w)\), leaving \(T(z)c(w)c'(w)/r\). In \(B(z)A(w)\), contracting \(b(z)\) with \(c(w)\) crosses the two intervening odd fields and therefore has positive sign. At the singular order this leaves \(c(w)c'(w)T(w)/r\). Thus
\[
A(z)B(w)+B(z)A(w)\sim2cc'T/r.
\tag{BR.4}
\]
The matter-operator terms cancel. Neither \(AC\) nor \(CA\) has a contraction.

## 2. The four double contractions in \(B(z)B(w)\)

Order the six odd fields as
\[
(b_z,c_z,c'_z,b_w,c_w,c'_w).
\]
For a single contraction of positions \(i<j\), moving them adjacent contributes
\((-1)^{j-i-1}\). Apply this rule again to the reduced list for the second contraction. There are exactly four cross-point double matchings, since each point has only one \(b\). Their complete contributions are:

| Contracted pairs | Remaining normal product and coefficient |
|---|---|
| \(b_z\!-\!c_w,\ c_z\!-\!b_w\) | \(+:c'_z c'_w:/r^2\) |
| \(b_z\!-\!c_w,\ c'_z\!-\!b_w\) | \(+:c_z c'_w:/r^3\) |
| \(b_z\!-\!c'_w,\ c_z\!-\!b_w\) | \(-:c'_z c_w:/r^3\) |
| \(b_z\!-\!c'_w,\ c'_z\!-\!b_w\) | \(-:c_z c_w:/r^4\) |

For example the first matching has signs \((-1)^3\) and \((-1)^1\), giving plus. The second also uses the derivative contraction \(c'_z b_w\sim-r^{-2}\), so its product of signs is plus. For the third, the first pair is separated by four odd fields and the second by one, giving minus. For the fourth, the derivative contraction supplies its minus.

The four single-contraction terms are, in the same field-order convention,
\[
-\frac{:c_zc'_zb_wc'_w:}r,\quad
+\frac{:c_zc'_zb_wc_w:}{r^2},\quad
-\frac{:b_zc'_zc_wc'_w:}r,\quad
-\frac{:b_zc_zc_wc'_w:}{r^2}.
\tag{BR.5}
\]
The leading coefficient of each \(1/r\) term vanishes because it contains two identical \(c'\)'s. In either \(1/r^2\) term both the constant coefficient and the first Taylor coefficient vanish: the latter contains either \(c'^2\) or a repeated \(c\) or \(c'\). Hence these single contractions supply no singular term. The uncontracted six-field term is regular; a triple contraction is impossible with only two \(b\)'s.

Expand the four double contributions:
\[
\begin{aligned}
\frac{:c'_zc'_w:}{r^2}&\sim-\frac{c'c''}r,\\
\frac{:c_zc'_w:}{r^3}&\sim\frac{cc'}{r^3}-\frac{c'c''}{2r},\\
-\frac{:c'_zc_w:}{r^3}&\sim
\frac{cc'}{r^3}+\frac{cc''}{r^2}+\frac{cc'''}{2r},\\
-\frac{:c_zc_w:}{r^4}&\sim
\frac{cc'}{r^3}+\frac{cc''}{2r^2}+\frac{cc'''}{6r}.
\end{aligned}
\tag{BR.6}
\]
Adding gives
\[
B(z)B(w)\sim
3\frac{cc'}{r^3}+\frac32\frac{cc''}{r^2}
+\frac{\frac23cc'''-\frac32c'c''}{r}.
\tag{BR.7}
\]

## 3. Improvement terms

In \(B(z)C(w)\) the sole contraction is
\(b_z c''_w=2/r^3\), with positive crossing sign. In \(C(z)B(w)\), \(c''_zb_w=2/r^3\). Since
\[
c(z)c'(z)=cc'+r\,cc''
+\frac{r^2}{2}(c'c''+cc''')+O(r^3),
\]
we obtain
\[
BC+CB\sim
4\beta\frac{cc'}{r^3}
+2\beta\frac{cc''}{r^2}
+\beta\frac{c'c''+cc'''}r.
\tag{BR.8}
\]
There is no \(CC\) contraction. Set \(\beta=3/2\). Equations (BR.3), (BR.4), (BR.7), and (BR.8) cancel the \(c'c''\) simple pole and give the full singular result
\[
j(z)j(w)\sim
\frac{18-c_{\rm m}}2\frac{cc'}{r^3}
+\frac{18-c_{\rm m}}4\frac{cc''}{r^2}
+\frac{26-c_{\rm m}}{12}\frac{cc'''}r.
\tag{BR.9}
\]
The numbers 18 and 26 have thus been derived by the displayed Wick contractions; no precomputed ghost-BRST OPE is an input. At \(c_{\rm m}=26\) the current still has higher-order poles, but its residue vanishes.

Let \(Q_1=\oint j(z)dz/(2\pi i)\). The graded contour identity gives
\[
Q_1^2=\frac12\oint\frac{dw}{2\pi i}
\operatorname{Res}_{z=w}j(z)j(w)
=\frac{26-c_{\rm m}}{24}
\oint\frac{dw}{2\pi i}\,c\partial^3c.
\tag{BR.10}
\]
With \(c(z)=\sum_n c_nz^{-n+1}\),
\(\partial^3c_nz^{-n+1}=-(n^3-n)c_nz^{-n-2}\). Therefore
\[
\oint\frac{dw}{2\pi i}c\partial^3c
=-2\sum_{n>0}(n^3-n)c_{-n}c_n,
\qquad
Q_1^2=\frac{c_{\rm m}-26}{12}
\sum_{n>0}(n^3-n)c_{-n}c_n .
\tag{BR.11}
\]

## 4. Why this charge has intercept one

This step distinguishes two normal orders. The conformal/SL(2) ghost vacuum \(|0\rangle\) is annihilated by \(b_n\) for \(n\geq-1\) and \(c_n\) for \(n\geq2\). The oscillator vacuum \(|\downarrow\rangle=c_1|0\rangle\) is annihilated by \(b_n\) for \(n\geq0\) and \(c_n\) for \(n\geq1\). Use \(c_0\) as a creation mode in both. These orders differ only in the pair \(b_{-1},c_1\).

The contour of the improvement \(\partial^2c\) is zero: the possible \(c_0\) residue has coefficient \((1-0)(-0)=0\). Direct mode expansion of the conformally normal-ordered \(B\) gives
\[
\oint B=\sum_{s,t}(1-t):b_{-s-t}c_sc_t:_{\rm SL2}
=\frac12\sum_{s,t}(s-t):c_sc_tb_{-s-t}:_{\rm SL2}.
\tag{BR.12}
\]
The second equality antisymmetrizes \(s,t\); moving \(b\) across two odd fields has positive sign. Under \(s=-m,t=-n\) this is the usual cubic coefficient \(-\frac12(m-n)\).

Only terms containing both switched modes \(b_{-1}\) and \(c_1\) can change when the normal order changes. Total mode number zero forces the remaining ghost to be \(c_0\). The two terms \(s=1,t=0\) and \(s=0,t=1\) combine to \(c_1c_0b_{-1}\). Using \(\{c_1,b_{-1}\}=1\),
\[
c_1c_0b_{-1}
=-c_0+c_0b_{-1}c_1.
\tag{BR.13}
\]
The second term is its oscillator-normal-ordered product. Thus the conformal contour differs by exactly \(-c_0\), with no inferred or omitted boundary constant:
\[
Q_1=\sum_n c_{-n}L_n^{\rm m}
-\frac12\sum_{m,n}(m-n)
:c_{-m}c_{-n}b_{m+n}:_{\downarrow}
-c_0.
\tag{BR.14}
\]

For general intercept \(a\), \(Q_a=Q_1+(1-a)c_0\). Only the \(b_0\) cubic terms contribute to its anticommutator with \(c_0\), giving
\[
\{Q_1,c_0\}=-2\sum_{n>0}n c_{-n}c_n.
\tag{BR.15}
\]
Since \(c_0^2=0\), (BR.11) yields
\[
Q_a^2=\sum_{n>0}
\left[\frac{c_{\rm m}-26}{12}(n^3-n)+2(a-1)n\right]c_{-n}c_n.
\tag{BR.16}
\]

These sums are locally finite on finite-level oscillator states. Acting on \(b_{-n}|\downarrow\rangle\) isolates the \(n\)-th coefficient, since the other positive \(c_m\) annihilate that state. Thus zero as an operator requires \(a=1\) from \(n=1\), then \(c_{\rm m}=26\) from \(n=2\). These conditions also suffice by (BR.16). This is a nilpotency statement on the whole formal complex, independent of the later on-shell relative cohomology and its \(p^+\neq0\) restriction.
