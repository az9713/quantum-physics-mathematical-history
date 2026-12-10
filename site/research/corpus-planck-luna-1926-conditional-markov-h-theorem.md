# A conditional finite-state entropy theorem relevant to the 1926 second-law question

**Status and boundary.** This note proves a modern finite-state Markov result. It is not a reconstruction or attribution of Planck's unread 1926 paper, *Über die Begründung des zweiten Hauptsatzes der Thermodynamik*. The Google Books volume endpoint returned an automated-traffic CAPTCHA, and the source log records that the volume will not be retried through another route. The theorem below clarifies exactly what an assumed stochastic coarse-graining can prove; it does not derive that coarse-graining from reversible mechanics.

## Theorem: relative entropy decreases under a stationary Markov map

Let \(\Omega=\{1,\ldots,n\}\), let \(K=(K_{ij})\) be a row-stochastic matrix, and let \(\pi\) be a stationary probability vector with \(\pi K=\pi\) and \(\pi_i>0\). For any probability vector \(p\), set \(p'=pK\). Define
\[
D(p\Vert\pi)=\sum_{i:p_i>0}p_i\log\frac{p_i}{\pi_i}.
\]
Then
\[
D(pK\Vert\pi)\le D(p\Vert\pi).
\tag{1}
\]

**Proof.** For each output state \(j\), apply the log-sum inequality to \(a_i=p_iK_{ij}\), \(b_i=\pi_iK_{ij}\):
\[
\sum_i p_iK_{ij}\log\frac{p_iK_{ij}}{\pi_iK_{ij}}
\ge
\left(\sum_i p_iK_{ij}\right)
\log\frac{\sum_i p_iK_{ij}}{\sum_i\pi_iK_{ij}}.
\]
Terms with \(K_{ij}=0\) are omitted. Since \(\sum_i p_iK_{ij}=p'_j\) and stationarity gives \(\sum_i\pi_iK_{ij}=\pi_j\), the right side is \(p'_j\log(p'_j/\pi_j)\). Sum over \(j\). The left side becomes
\[
\sum_{i,j}p_iK_{ij}\log\frac{p_i}{\pi_i}
=\sum_i p_i\log\frac{p_i}{\pi_i},
\]
because each row of \(K\) sums to one. The right side is \(D(pK\Vert\pi)\), proving (1). Equality holds exactly when, for every \(j\) with nonzero incoming probability, \(p_i/\pi_i\) is constant over the indices \(i\) for which \(K_{ij}>0\). \(\square\)

## Gibbs equilibrium and free-energy form

If the states have energies \(E_i\) and
\[
\pi_i=\frac{e^{-\beta E_i}}{Z},\qquad Z=\sum_i e^{-\beta E_i},\qquad \beta=(kT)^{-1},
\]
then
\[
kT D(p\Vert\pi)
=\sum_i p_iE_i-kT\left(-\sum_i p_i\log p_i\right)+kT\log Z
=F[p]-F_{\rm eq},
\tag{2}
\]
where \(S[p]=-k\sum_i p_i\log p_i\), \(F[p]=\langle E\rangle_p-TS[p]\), and \(F_{\rm eq}=-kT\log Z\). Therefore (1) implies
\[
F[pK]\le F[p].
\tag{3}
\]
If, in addition, the Markov map conserves the mean energy of the particular state \(p\), then (3) gives \(S[pK]\ge S[p]\). If it conserves energy for every input distribution, this conclusion holds for every \(p\). Stationarity of \(\pi\) alone does **not** imply conservation of mean energy, so in general (1) proves free-energy decrease, not entropy increase.

For a finite irreducible and aperiodic chain, \(pK^m\to\pi\) as \(m\to\infty\); thus \(D(pK^m\Vert\pi)\) and the excess free energy \(F[pK^m]-F_{\rm eq}=kT D(pK^m\Vert\pi)\) converge to zero. The free energy itself converges to \(F_{\rm eq}\), not generally to zero. Without these mixing hypotheses, (1) still holds at each step but convergence need not follow. In particular, a deterministic permutation can preserve relative entropy exactly.

## What this does and does not establish

The result is exact for a finite stochastic map with a stationary reference distribution. It assumes the Markov transition matrix, the chosen coarse-grained states, and equilibrium law as inputs. It does not prove that an isolated Hamiltonian trajectory generates this map, that a microscopic entropy must increase, or that a particular macroscopic partition is physically privileged. Reversibility and recurrence remain compatible with exact microscopic dynamics; the theorem's direction enters through the stochastic coarse-graining and the loss of information it entails.

Accordingly, this theorem is only a useful conditional comparator for a historical discussion of the second law. The actual content, assumptions, and equations of Planck's 1926 paper remain unread; no correspondence between its argument and (1)–(3) is asserted.
