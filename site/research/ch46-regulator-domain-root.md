# What a regulated species formula determines

This is a correction to the inference drawn in the earlier Chapter 46 prefactor audit. It does not authenticate a page image or identify an original-paper erratum.

## The coefficient domain

Suppose a regulated quantity is represented by

    R(c,a)=P sum_i c_i K(a_i),   sum_i c_i=0.

For every constant b, replacing K(a) by K(a)+b leaves R unchanged:

    P sum_i c_i [K(a_i)+b]
      =R(c,a)+P b sum_i c_i=R(c,a).

Thus R determines a representative K only modulo an additive constant. Evaluating a single species with c_0=1 and all other c_i=0 leaves the domain of the identity. The value of that evaluation changes by P b even though every admissible regulated answer stays fixed. More generally, if several moment conditions sum_i c_i a_i^r=0 hold, any polynomial in the span of those moments can be added to K without changing the constrained answer.

This is a statement about the domain of an identity. It does not assert that a particular historical derivation actually dropped such a term.

## Application to the extracted magnetic coefficient

The extracted expression gives

    K(a)=1/3-(a/2) log(1+1/a),
    K(0)=1/3,   lim_(a->infinity) K(a)=-1/6,
    P=pi/(4m^2).

For the admissible coefficients (1,-1), its regulator-removal value is P(1/3+1/6)=pi/(8m^2). Now choose the equally admissible representative K_tilde=K+1/3. Its physical-species value is P K_tilde(0)=pi/(6m^2), while its regulated difference remains exactly pi/(8m^2) at infinite heavy mass and remains unchanged at EVERY finite heavy mass.

Consequently the reported unregulated pi/(6m^2) and regulated pi/(8m^2) do not, by themselves, contradict a formula initially established only on the coefficient constraint. The earlier arithmetic statement that a single multiplicative factor cannot fit the two naive evaluations is true, but it does not establish a source error: an additive representative freedom was omitted from that inference.

A fully reconciled original calculation would still need to track which expression was derived without the coefficient constraints, which changes of variables were legal for the original divergent tensor, and the original page's equation numbering and notation. The APS text layer for pp.443–444 explicitly warns that tensor decomposition before invariant regularization is not justified and discusses an alternative evaluation in additional remark A. Its column order and symbols are imperfectly extracted. No precise cause of the remaining literal text difference is claimed here.

## Order of limits is a second, distinct issue

Even when an auxiliary kernel tends pointwise to zero, its integral need not tend to zero. On x>=0 let f_A(x)=A^(-1) exp(-x/A). For each fixed x it tends to zero as A tends to infinity, but its integral is one by x=A u. No A-independent integrable majorant can dominate the family: otherwise dominated convergence would make the integral tend to zero. This elementary example explains why deletion of regulator terms before integration needs a separate uniform-integrability proof.

In Chapter 46's actual magnetic calculation the heavy contribution tends to a nonzero integrated constant in this representative. Its survival is shown by the explicit antiderivative, not inferred from this illustrative example.

## Source access

Primary source: W. Pauli and F. Villars, “On the Invariant Regularization in Relativistic Quantum Theory,” Reviews of Modern Physics 21 (1949), 434–444, DOI 10.1103/RevModPhys.21.434, section 5 and additional remarks. The APS PDF's normal web text extraction was read. A screenshot reference returned by a tool did not deliver visible pixels in this interface; it is not recorded as visual inspection. A separate direct request returned 403 and was not retried through another client or mirror.
