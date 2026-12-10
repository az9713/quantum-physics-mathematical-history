# Planck’s 1915 phase-space communications: source record and bounded reconstruction

Updated 2026-12-09. This note distinguishes the three original communications cited in Planck’s 1916 phase-space paper from later summaries and from Planck’s 1916 elaboration. It records page-image inspection and gives two bounded modern derivations. Page inspection does not imply complete diplomatic transcription or proof of every formula in these short papers.

## Original-source access and read limits

### First DPG communication

Max Planck, “Die Quantenhypothese für Molekeln mit mehreren Freiheitsgraden” (“First Communication”), *Verhandlungen der Deutschen Physikalischen Gesellschaft* 17 (1915), issue 22, printed pp. 407–418. Public Google Books scan: volume ID `7MfiAsHbP5IC`, original attributed by Google Books to Harvard University, direct page locator `https://books.google.com/books?id=7MfiAsHbP5IC&pg=PA407`.

I visually inspected the original page images for every printed page 407–418 in the viewer. Page 407 identifies the paper as “Erste Mitteilung” and says it was presented in the 5 November 1915 meeting. I also checked printed p.419: the first communication has already ended on p.418; the separate title “Bemerkung über die Entropiekonstante zweiatomiger Gase” begins in the lower part of p.418 and continues on p.419. The BBAW author bibliography lists the first paper as pp.407–419, while the Princeton CPAE bibliography and Google Books scan support pp.407–418. The visible original article boundary supports pp.407–418. I do not know whether the BBAW range is a catalogue error or reflects a bound/offprint unit that includes the adjacent note; it should not be repeated as the article’s page span without this qualification.

The original states \(S=k\ln W\) (eq. 2), proposes phase-space elemental regions bounded by selected \((2f-1)\)-surfaces, and assumes the simplest multi-degree case in which these boundaries are also constant-energy surfaces (pp.408–410). It defines \(G_n=[(n+1)^f-n^f]h^f\) and \(G_0=h^f\) (eqs. 4–7), then \(p_n=G_n/G_0\) (eq. 9), the multiplicity/probability construction (eqs. 10–14), and the stationary Boltzmann weights and thermodynamic formulas (eqs. 18–20). The source explicitly says this constant-energy boundary assumption need not hold generally for systems with several freedoms (p.409). For the one-dimensional oscillator, it obtains the half-cell mean and

\[
\bar U=N h\nu\left(\frac{1}{e^{h\nu/(kT)}-1}+\frac12\right)
\tag{24}
\]

from the equal phase-volume cells (pp.413–415). The residual \(h\nu/2\) is Planck’s continuous phase-cell mean in this source, not a modern quantum eigenstate theorem. The paper next treats a fixed-axis rotor and a freely rotating rigid line; at low temperature it reports a residual \(5/3\) times the one-dimensional oscillator residual for the latter (pp.415–416). On p.418 Planck says he will treat the general case, where probabilities are not represented by constant-energy hyperplanes, in a second communication. The image read was page-complete, but I have not yet performed a complete line-by-line transcription of all displayed equations.

### Second DPG communication

Max Planck, “Die Quantenhypothese für Molekeln mit mehreren Freiheitsgraden. Zweite Mitteilung (Schluß),” *Verhandlungen der Deutschen Physikalischen Gesellschaft* 17 (1915), issue 24, printed pp.438–451. Same public Google Books Harvard scan, direct page locator `https://books.google.com/books?id=7MfiAsHbP5IC&pg=PA438`.

I visually inspected all original page images pp.438–451. Page 438 visibly labels this “Zweite Mitteilung (Schluß)” and opens by saying the first communication restricted itself to the simplest case: multi-dimensional elemental regions bounded by constant-energy surfaces. The second paper develops a more general family of boundaries \(g,g',g'',\ldots\), constrained by invariance under the unperturbed dynamical flow (pp.439–442); derives the general entropy, energy, and free-energy expressions (pp.443–444); and applies the construction to a mass point in an attractive center, a harmonic central force, and a spatial oscillator (pp.445–451). For the harmonic central example, Planck assigns coherent and incoherent freedoms different boundary functions; the low-temperature result gives \(5/3\) times the one-dimensional oscillator residual, while the high-temperature limit gives \(3NkT\) (pp.447–451). These are Planck’s model calculations, under his phase-space cell hypothesis.

The page images were inspected, but I have not independently reconstructed every one of the paper’s general boundary-function equations (28)–(69), checked all coordinate transformations, or collated this communication against a separate reprint. I do not infer a publication or issue-distribution date from the meeting date.

### Prussian Academy communication on line emission

Max Planck, “Bemerkung über die Emission von Spektrallinien,” *Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin* (1915), pp.909–913. Public Google Books scan: volume ID `n0g8AQAAMAAJ`, original attributed by Google Books to Cornell University, direct page locator `https://books.google.com/books?id=n0g8AQAAMAAJ&pg=PA909`.

I visually inspected the original page images pp.909–913. The title page says “Gesamtsitzung vom 16. Dezember 1915.” Page 909 states that Planck had recently applied his multiple-degree phase-space hypothesis to a point mass in a periodic orbit around an attractive center; its footnote identifies the two prior DPG meetings (5 November and 3 December). The paper proposes boundary intersections as special emission points, then applies the model to a Coulomb orbit. Equations (5)–(11), the boundary relation (16), the spectral hypothesis and equations (19)–(21) were read in the page images. The intervening equations (12)–(15) have not yet been fully transcribed or independently reconstructed. The source is only five pages; this is a bounded reading and a modern derivation below, not a diplomatic equation collation.

## Bounded reconstruction: first-communication oscillator

Let a one-dimensional harmonic oscillator have Hamiltonian

\[
H=\frac{p^2}{2m}+\frac12m\omega^2q^2,\qquad \nu=\frac{\omega}{2\pi}.
\]

Its closed orbit encloses phase area

\[
G(U)=\oint p\,dq=\frac{2\pi U}{\omega}=\frac{U}{\nu}.
\]

Under Planck’s separately postulated boundary rule \(G_n=nh\), the elemental cells have width \(\Delta G=h\), hence energy width \(\Delta U=h\nu\), and the boundaries are \(U_n=nh\nu\). A uniform phase-volume average inside the \(n\)th cell gives

\[
\bar U_n=\frac1h\int_{nh}^{(n+1)h}\nu G\,dG=h\nu\left(n+\frac12\right).
\]

For the source’s stationary weights \(w_n\propto e^{-nh\nu/(kT)}\), put \(x=e^{-h\nu/(kT)}\). The geometric sums satisfy \(\sum_{n\ge0}x^n=(1-x)^{-1}\) and \(\sum_{n\ge0}nx^n=x(1-x)^{-2}\); therefore

\[
\frac UN=h\nu\left(\frac12+\frac{\sum n x^n}{\sum x^n}\right)
=h\nu\left(\frac12+\frac{x}{1-x}\right)
=h\nu\left(\frac12+\frac{1}{e^{h\nu/(kT)}-1}\right).
\]

This reproduces Planck’s equation (24) from the original phase-area calculation and the stated cell/weight model. The (1/2) follows from a continuous within-cell average. Neither the classical action calculation nor this source model proves a modern oscillator eigenvalue spectrum or a field zero-point theorem. Multi-degree generalization additionally depends on Planck’s chosen elemental boundaries; the first communication explicitly says these need not be constant-energy surfaces in general.

## Bounded reconstruction: Academy line formula

Write the attractive Coulomb coupling as \(\kappa\), reduced mass as \(\mu\), energy as \(u<0\), and angular momentum magnitude as \(L\). Planck’s phase-space construction for the Kepler orbit supplies two integer boundary labels \(q,q'\); his equation (16) is

\[
\frac{\kappa}{c}=\frac{q'h}{2\pi},\qquad L=\mu c'=\frac{qh}{2\pi},\qquad q'>q>0,
\tag{A1}
\]

where \(c=\sqrt{\kappa/(\mu a)}\), \(a\) is the semimajor axis, and \(c'=L/\mu\). This is Planck’s boundary hypothesis for this model, not a consequence of classical mechanics alone.

For a Kepler ellipse, \(L^2=\mu\kappa a(1-e^2)\) and \(\kappa/c=\sqrt{\mu\kappa a}\), so

\[
e^2=1-\frac{L^2}{(\kappa/c)^2}=1-\frac{q^2}{q'^2}.
\tag{A2}
\]

With true anomaly \(f\) and semilatus rectum \(p=L^2/(\mu\kappa)\), the orbit is \(r=p/(1+e\cos f)\), and angular momentum gives \(\dot f=L/(\mu r^2)\). Differentiating \(r(f)\),

\[
\dot r=\frac{L}{\mu p}e\sin f=\frac{\kappa}{L}e\sin f.
\]

Thus the maximum radial kinetic energy is

\[
K_{r,\max}=\frac12\mu\left(\frac{\kappa e}{L}\right)^2
=\frac{2\pi^2\mu\kappa^2}{h^2}\left(\frac1{q^2}-\frac1{q'^2}\right).
\tag{A3}
\]

The classical orbit and the phase-boundary rule do not choose the emitted radiation frequency. Planck explicitly adds the hypothesis \(h\nu=K_{r,\max}\) (his p.913, equations (20)–(21)). Under that extra hypothesis,

\[
\nu=\frac{2\pi^2\mu\kappa^2}{h^3}\left(\frac1{q^2}-\frac1{q'^2}\right).
\tag{A4}
\]

This is the Rydberg-form frequency difference expressed by the two integer labels, with Planck’s proposed emission mechanism attached. Planck notes the agreement with the Rydberg constant and cites Bohr, while distinguishing his model from emission that requires a jump between stationary Bohr orbits. The algebra establishes the consequence of the source’s additional frequency hypothesis; it does not derive that hypothesis, the phase-space lattice, observed line intensities, or a modern quantum dynamics.

## Remaining author obligations

1. Transcribe and independently derive the second communication’s general equations (28)–(69), separating source statements from the modern derivation and stating the invariant-boundary assumptions.
2. Finish the Academy paper’s equations (12)–(15) and check the exact mapping between Planck’s symbols and (A1) against enlarged original page images. Then reconcile every factor in his equation (7) and its reduction to the Kepler radial/angular boundaries.
3. Inspect the separate original *Über die Energieverteilung in einem System rotierender Dipole* (Festschrift, 1915, pp.313–317) and other candidate 1915 quantum-relevant papers; no content claim about them is made here.
4. Keep the exact source distinction: the 1916 Annalen article is a later, fuller treatment, not a facsimile of either DPG communication or the Academy note. The source scans establish the page texts and date statements, but this work does not establish when each issue was distributed to readers.
