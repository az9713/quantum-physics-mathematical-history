# Canonical dimensions after local insertions (working lemma)

Consider a connected four-dimensional scalar graph H with I selected internal lines, E external half-edges, L=I−V+1, and at each incident vertex v a polynomial momentum factor of homogeneous degree d_v and valence n_v (count every half-edge incident to v, including those external to H). Its simultaneous formal UV degree is

`ω(H)=4L−2I+Σ_v d_v = 4−E−Σ_v δ_v`, with `δ_v=4−n_v−d_v`.

The proof is the incidence identity `Σ_v n_v=2I+E` inserted into Euler's loop formula. This is algebraic power counting, not by itself an integration estimate. If every vertex obeys δ_v≥0, only E≤4 can have ω≥0. In particular a local Taylor monomial produced by a pure φ⁴ two-point part has n=2 and d≤2, while one produced by a four-point part has n=4 and d=0, so both satisfy the same nonnegative-deficit condition. A two-point odd-degree monomial, if retained without invoking rotation symmetry, has δ=1 and can produce an odd subgraph degree. The pure φ⁴ proof's restriction to ω∈2ℤ must therefore not be silently carried into a decorated induction.

For any integer ω≥0, a subtraction through degree ω formally differentiates a converter ω+1 times, and the elementary identity

`ceil((ω+1)/2)−ω/2 = 1` for even ω, `=1/2` for odd ω

is positive. A negative integer ω contributes `−ω/2≥1/2` before subtraction. Hence, **if** a decorated sector bound really has the same defect-derived gain per converter as in `b12-converter-taylor-gain-work.md`, these numerical degrees would still yield strictly positive prefix exponents. This arithmetic does not prove that hypothesis: vertex numerator factors, their Gaussian contractions, χ derivatives, and converter/quotient routing must themselves be bounded. In particular the scalar denominator-only estimates cannot simply be reused for decorated graphs.
