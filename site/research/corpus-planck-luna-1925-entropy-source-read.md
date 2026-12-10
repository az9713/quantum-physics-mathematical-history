# Planck 1925 Academy entropy article: source read and bounded reconstruction

Status: all primary page images pp.442–451 were opened sequentially in the public Google Books full-view scan and visually rechecked in this author pass. Principal formulas on pp.443–448 and the concluding scope statements on pp.449–451 are now reconstructed in `corpus-planck-luna-1925-entropy-reconstruction.md`. This is not a diplomatic transcription of every intermediate equation; p.442 lower text is partly obscured by the toolbar. The related 1926 Zeitschrift für Physik article is a separate version and remains uncollated.

## Source and version boundary

Max Planck, “Über die statistische Entropiedefinition,” *Sitzungsberichte der Preußischen Akademie der Wissenschaften*, Physikalisch-Mathematische Klasse (1925), pp.442–451; session line on printed p.442: *Gesamtsitzung vom 23. Juli 1925*. Public original volume: Google Books, *Sitzungsberichte … 1925*, Akademie-Verlag scan, original from the University of Minnesota, digitized 11 July 2016, URL https://books.google.com/books?id=9mHi9nMyrGAC. The page-viewer opened p.442 by the article’s table-of-contents entry and then advanced through p.451. This records page-image reading, not acquisition of a local PDF.

The article is distinct from Planck’s “Eine neue statistische Definition der Entropie,” *Zeitschrift für Physik* 35 (1926), pp.155–169, DOI 10.1007/BF01379996. The 1925 opening says it develops investigations Planck had presented in December 1924 and responds to recent discussions by Schrödinger and Einstein. The 1926 publisher record is abstract/metadata only in the current audit; no claim is made that the two texts are identical or that the 1926 paper has been read.

## What the inspected pages establish

### State counting, free energy, and entropy

On p.443, Planck writes the canonical free-energy sum over stationary states,
\[
F=-kT\log\sum_s e^{-E_s/(kT)},\tag{2}
\]
and groups terms with the same energy \(E\). If \(g(E)\) denotes the exact-shell multiplicity, that shell contributes \(g(E)e^{-E/(kT)}\), and if it dominates, \(F\simeq E-kT\log g(E)\) (his displayed (3) and the text immediately below). Planck’s entropy proposal is \(S=k\log P\), but p.451 explicitly says he intends later to explain \(P\) in (1) and (3) more closely. The page-442 opening was partly below the viewer toolbar; neither the exact typography nor the full definition of \(P\) is diplomatically transcribed here.

The formal point is that Planck’s entropy proposal is a logarithm of a state-count quantity, while the precise scope of \(P\) remains to be clarified by the source itself. For multiple energy groups the partition sum includes all terms; replacing it by the largest group requires a concentration/large-system argument. Planck explicitly discusses why the group with the largest term can dominate when many degrees of freedom are present. Do not silently identify the exact finite-system free energy with a single-group approximation or equate the shell count \(g(E)\) with \(P\) without the later definition.

### \(N\) independent harmonic oscillators

On p.444 Planck takes \(N\) identical oscillators, each with levels \(\epsilon_n=nh\nu\), \(n=0,1,2,\dots\). If the total energy is \(E=Rh\nu\), the number of ways to distribute \(R\) indistinguishable energy quanta among \(N\) oscillators is
\[
P=\frac{(N+R-1)!}{R!(N-1)!}=\binom{N+R-1}{R}.\tag{6}
\]
This is a weak-composition count: each oscillator receives a nonnegative integer occupation and the occupations sum to \(R\). Equation (7) substitutes (6) into \(S=k\log P\); the printed expression is the finite-\(N,R\) combinatorial entropy before taking a thermodynamic limit.

On p.445 Planck introduces temperature by \(dS/dE=1/T\) and obtains the canonical level weights
\[
w_n=\frac{N_n}{N}
=\frac{e^{-\epsilon_n/(kT)}}{\sum_{j\ge0}e^{-\epsilon_j/(kT)}}.
\tag{14}
\]
For equally spaced levels this is a geometric law with ratio \(e^{-h\nu/(kT)}\). The article derives the distribution from the entropy/state-count construction; in a modern reading the oscillator independence and equally spaced spectrum are model assumptions.

### Grouped energies and few degrees of freedom

Pages 446–448 count distributions over energy classes and then discuss a system with \(f\) degrees of freedom. The visible equation (20) on p.447 gives the multiplicity for \(n\) energy quanta among \(f\) independent oscillator degrees:
\[
P_n=\frac{(f+n-1)!}{n!(f-1)!}
=\binom{f+n-1}{n}.
\tag{20}
\]
Planck uses the resulting energy weights to show how the most frequent energy depends on the number of degrees of freedom. The one-degree case favors the lowest energy; increasing \(f\) sharpens a peak around a most probable energy. On p.448 he prints the mean energy and the energy-fluctuation relation for the multi-oscillator example. These finite-degree claims are not obtained by assuming the thermodynamic limit at the outset.

The new author note reconstructs the principal oscillator multiplicity, class law, f-degree degeneracy, mean, variance and mode, but does not diplomatically transcribe every intermediate displayed expression (8)–(23). The OCR/text layer does not replace the page-image equation collation. In particular, any later chapter use of the variance formula must state whether it is the variance of one oscillator, a grouped \(f\)-degree element, or the total \(N\)-oscillator system.

### Normal modes and gas limitations

On pp.449–451 Planck explains that a system of many degrees of freedom may sometimes be represented in normal coordinates as independent periodic motions, but an interacting gas of molecules cannot generally be treated as \(N\) mutually independent unchanged molecules. On p.450 he says phase-volume quantization in the ideal-gas case gives the familiar high-temperature Sackur–Tetrode result, whereas at low temperature only a few terms of the state sum may matter and solving the quantized molecular-motion problem is difficult except in very limited cases. Page 451 says a later paper will return to several points in more detail. These are explicit scope limits, not a completed microscopic gas derivation.

## Modern checks under the printed model

For the oscillator count (6), take \(N,R\to\infty\) with \(r=R/N=E/(Nh\nu)\) fixed. Stirling’s formula gives
\[
\frac{S}{Nk}
=(1+r)\log(1+r)-r\log r+O\!\left(\frac{\log N}{N}\right).
\]
Differentiating the leading entropy at fixed \(N\) yields
\[
\frac1T=\frac1{Nh\nu}\frac{\partial S}{\partial r}
=\frac{k}{h\nu}\log\!\left(\frac{1+r}{r}\right),
\qquad
r=\frac1{e^{h\nu/(kT)}-1}.
\]
This is a modern Stirling-limit derivation of the Planck mean occupation, conditional on the equal-spacing oscillator model. It is not the exact finite-\(N\) derivation printed in the article. The exact canonical geometric weights follow directly from (14); summing \(n x^n\) gives the same mean \(r=x/(1-x)\), where \(x=e^{-h\nu/(kT)}\). The variance for one oscillator is \(x/(1-x)^2=r(1+r)\); for \(N\) independent identical oscillators the total-energy variance is \(N(h\nu)^2r(1+r)\). The original page’s precise fluctuation notation and scope should be source-collated before presenting this modern identity as Planck’s exact displayed result.

## Source gaps retained

- The 1925 article’s pp.442–451 images have now all been opened, but a full equation-by-equation transcription and independent reconstruction of (8)–(26) remain.
- The p.442 formula (1) was read in context but its full image was partly obscured by the viewer toolbar; verify its exact print form and P definition in a later source pass. Page 451 itself says \(P\) will receive later clarification.
- Collate this Academy version with the distinct 1926 journal article; its publisher abstract alone is not article-text evidence.
- The 1926 “Über die Begründung des zweiten Hauptsatzes der Thermodynamik,” pp.453–463, is a third independent work and must be reconstructed separately.
- Do not equate Planck’s state-count entropy automatically with modern Gibbs or von Neumann entropy. The correspondence depends on the state space, measure, ensemble and limiting procedure.


## Full-page image recheck and reconstruction pointer — 2026-12-09

All ten original article page images were opened sequentially this pass. Newly observed pages include p.444 (equations (4)–(7), exact stars-and-bars count), p.445 ((12)–(14), temperature and canonical weights), p.446 (grouped distribution count/constraints), p.447 (f-degree multiplicity and adjacent-ratio/mode-root argument), p.448 (nearest-integer peak approximation, mean energy and relative fluctuation), and pp.449–450 (normal coordinates and gas limitations). Page 451 confirms Planck intends a later clarification of P in (1) and (3). The corresponding conditional algebra is in `corpus-planck-luna-1925-entropy-reconstruction.md`; its current hash is recorded in the checkpoint. p.442 equation (1) remains partly obscured; no complete diplomatic transcription is claimed.
