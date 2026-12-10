# Klein–Nishina source access and image collation

Reviewer: GPT-6 Luna. Status: partial; no final acceptance.

## Nature letter, 1928

Public source: [Wrocław Digital Library issue scan](https://dbc.wroc.pl/Content/31534/PDF/34650.pdf), a scan of the complete 40-page *Nature* issue dated 15 September 1928. Local file `history-ch44-luna-nature122-issue-1928-09-15.pdf`, SHA-256 `815413877874a7cead90dbabcc16f88e7c4e1a75c659bb259644cbad0bd9c422`. Printed p. 398 is one-based PDF p. 10; printed p. 399 is PDF p. 11. The extracted images are saved unaltered at `history-ch44-luna-nature122-printed-398.png` and `history-ch44-luna-nature122-printed-399.png`.

I inspected both original page images. P. 398 places the Klein–Nishina letter under “Letters to the Editor,” dates the issue 15 September 1928, identifies the paper title and authors near the bottom, says its displayed formula applies to unpolarized incident radiation, and prints Eq. (1) for energy intensity. P. 399 continues the explanation of that intensity, compares the formula with Dirac–Gordon and Compton measurements, prints Eq. (2) for the scattering coefficient `s` of a material with electron number density `N`, and gives the small-parameter expansion Eq. (3), `1 − 2a + 26a²/5`. The note added in proof says the experiments were too uncertain to decide between the formulas after revising the assumption about the RaC gamma spectrum. The letter dates its Copenhagen dateline Aug. 3. It says a detailed account, including polarization, is under preparation. This is a bounded primary-source observation; it is not the full 1929 derivation.

The manuscript's energy-intensity distinction checks out. The original Eq. (1) has the shape `r² I/I₀ = (r_e²/2)[(1+u²)/v³ + (v−1)²/v⁴]`, with `u=cos θ`, `v=1+a(1−u)`. For photon-count differential cross section, the scattered-to-incident photon-energy ratio `y=ν′/ν=1/v` gives `r²I/I₀ = y (dσ/dΩ)`. Substituting the chapter's Eq. (44.15) reproduces the two printed powers. The original Eq. (2)'s prefactor is `2π N e⁴/(m²c⁴)` in the paper's Gaussian conventions, and its bracket agrees with Eq. (44.16a) after dividing by `N` and translating to the chapter's units. Eq. (3)'s expansion matches Eq. (44.17). The note's contemporary experimental caution is accurately bounded and is not a modern reanalysis.

## Zeitschrift für Physik article, 1929

Public volume scan inspected in Google Books: https://books.google.com/books?id=u81EAQAAIAAJ&pg=PA853. The viewer visibly presents original printed p. 853 of *Zeitschrift für Physik*, volume 52. I inspected this first page only: title, Klein and Nishina byline, receipt date 30 October 1928, and abstract. It says the new Dirac relativistic quantum dynamics is used to calculate Compton-scattering intensity and that deviations from the Dirac–Gordon formula are second order in the ratio of primary photon energy to electron rest energy. No local page image or full volume PDF was downloaded from Google Books. Pages 854–868 and the technical derivation remain uninspected. The local `klein-nishina1929-zphys.pdf` is a Springer web-page preview (HTML saved as PDF), not the original article.

## Remaining boundary

The 1928 letter is now primary-image inspected, but its scope is a two-page note. The 1929 paper's technical argument, full Klein–Nishina source relationship, and experimental trail remain open. No priority conclusion or full-corpus claim follows from this source collation.

A direct unauthenticated GET to the Google Books page's exposed “Download PDF” link (`https://books.google.com/books/download/Zeitschrift_f%C3%BCr_Physik.pdf?id=u81EAQAAIAAJ&output=pdf`) returned HTTP 429. No original volume PDF was retrieved; the inspected evidence remains the visible first-page scan only.
