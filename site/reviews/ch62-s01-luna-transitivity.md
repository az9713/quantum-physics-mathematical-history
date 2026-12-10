# C62-S01 quartic-closure lemma — Luna independent check

**Predecessor:** `book/chapters/ch62-s01.html`, SHA-256 `c710db3977cbf75978955634ae2050276bfe5312e8a1c867ae6a601c0b3efa1d`, preserved byte-for-byte as `book/research/ch62-s01-pre-quartic-closure-c710db39.html`.

**Successor:** `book/chapters/ch62-s01.html`, SHA-256 `b5630c7eb38322f584b66aad2c4ad95f661709bc70a18c2dff3b7f54a4e381b5`.

The exact HTML delta replaces only the paragraph asserting closure of the one-quartic ansatz. For unit vectors (x,y\in\mathbb C^N), extending each to an orthonormal basis yields a unitary (W) with (Wx=y). Its determinant can be corrected without changing (y): choose a unitary (Q) equal to the identity on (\mathbb C y) and having determinant ((\det W)^{-1}) on (y^\perp), which is possible because (N\ge2). Then (QW\in SU(N)) maps (x) to (y), proving transitivity on the unit sphere. An invariant real homogeneous polynomial of degree four is constant (c) on that sphere; homogeneity gives (P(\phi)=c\|\phi\|^4=c(\phi^\dagger\phi)^2), including at φ=0. The argument establishes the claimed uniqueness of the quartic invariant in this model. The existing flow SVG remains at SHA-256 `35400f0b524ad7dc301616ff4cc11aa1e26448dd882883b08cb89e9166876d84`.

**Bounded result:** the added transitivity and homogeneity proof is correct. It does not enlarge the chapter’s one-loop, one-complex-fundamental scope or establish closure for general representations or multiple invariants. The prior Terra39 artifact review applies to the predecessor; the successor still needs their independent exact-hash transfer and any required reader/print rerun. No other files were edited by this reviewer in this repair.
