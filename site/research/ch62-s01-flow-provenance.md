# C62-S01 flow figure provenance

## Bound artifacts

- SVG: book/research/ch62-s01-flow.svg
- SVG SHA-256: 35400f0b524ad7dc301616ff4cc11aa1e26448dd882883b08cb89e9166876d84
- Referencing HTML: book/chapters/ch62-s01.html
- HTML SHA-256 at this figure update: c710db3977cbf75978955634ae2050276bfe5312e8a1c867ae6a601c0b3efa1d
- Independent formula/figure check: book/research/ch62-s01-independent-check.py
- Check output: book/research/ch62-s01-independent-check-results.json

## Mathematical map

For the SU(6), n_f=31 example, the ratio-flow polynomial is

    P(Γ)=40(Γ−23/120)(Γ−5/8).

The plotted horizontal coordinate is x=80+650Γ/0.9. The two fixed points therefore occur at x=218.4259259259 and x=531.3888888889. Since the leading coefficient is positive, P is positive below the lower root, negative between the roots, and positive above the upper root.

The green arrow endpoint pairs are:

- 140 → 185, both left of x=218.4259: rightward flow toward the lower root.
- 440 → 320, both between x=218.4259 and x=531.3889: leftward flow toward the lower root.
- 565 → 640, both right of x=531.3889: rightward flow away from the upper root.

No arrow crosses either fixed point. The independent checker computes root coordinates from the exact rational roots and asserts all three interval and orientation conditions. The source SVG and HTML alt text state the same three direction regions.
