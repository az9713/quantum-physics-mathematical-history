# The determinant phase in the opposite-charge completion

This concerns the chapter's deliberately paired Abelian completion, not the original single-species dynamical example.

Work on a finite flat torus with boundary conditions preserved by the Hermitian Euclidean gamma matrices and gamma5. Take smooth globally defined real A_mu,sigma,pi, in the trivial bundle. Derivatives are anti-Hermitian. For opposite axial charges define

    D_±=slash∂ ∓ i e gamma_mu gamma5 A_mu +sigma±i gamma5 pi.

Because gamma_mu gamma5 is anti-Hermitian, its coefficient -i makes the plus-charge gauge term Hermitian. Thus

    D_+†=-slash∂-i e gamma_mu gamma5 A_mu+sigma-i gamma5 pi,
    D_-=gamma5 D_+† gamma5.

All these are operator identities on the same preserved domain; no constant-background approximation is needed.

At any finite-dimensional paired truncation respecting the adjoint map,

    det D_+ det D_-=det D_+ det D_+†=|det D_+|²≥0.

Thus a paired determinant has no uncancelled complex phase. A zero eigenvalue makes its product zero rather than generating a sign jump. This is an ordinary determinant pair, not a chiral Pfaffian argument.

For the continuum differential operators, define the regulated paired determinant with the positive operator P=D_+†D_+ and the same proper-time cutoffs as the chapter. On a compact volume P is nonnegative elliptic; its heat trace is finite at every s>0. With Λ finite and upper cutoff S finite,

    Gamma_pair =∫_(Λ^-2)^S ds/s Tr exp(-sP)

up to the common field-independent subtraction. This is real. The corresponding exponential weight is positive; define its phase to be zero at the reference background and by this positive expression throughout the domain. Gauge transformations conjugate P unitarily, so the regulated expression is gauge invariant.

The two charge signs give the same heat trace here. Indeed D_-†D_-=gamma5 D_+D_+† gamma5. The nonzero spectra of D_+D_+† and D_+†D_+ agree: D maps a nonzero eigenspace of D†D with eigenvalue a to one of DD† with the same eigenvalue, with inverse D†/a. Their zero-mode difference is the Fredholm index of D_+. In this trivial-bundle setup D_+ differs from the invertible massive free Dirac operator by smooth zeroth-order terms. These are compact as maps H¹→L² on the torus; Fredholm index is unchanged and is zero. Hence their zero-mode multiplicities also agree.

For N/2 opposite-charge pairs the complete regulated fermion contribution is therefore (N/2)Gamma_pair, exactly the parity-even heat-kernel expression already used in the chapter. In this particular paired model it is unnecessary to leave an additional unknown determinant phase. Removing S requires the stated zero-mode/infrared conditions; removing Λ is not established. Nontrivial bundles, unpaired chiral content, and a nonperturbative continuum gauge theory are outside this result.
