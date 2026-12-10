# C18 primary-source inspection ledger

Author pass 2026-12-09. Author checks are not independent historical acceptance.

## Controlling final-pass updates

### Independent-review repair collation, 2026-12-09

The mathematical reviewer independently inspected the original pages and identified two conventions that the initial author draft had misstated. The author then re-viewed Heisenberg printed180 and Kennard printed337–339, and repaired the reader's reconstruction explicitly:

- Heisenberg equation(3) has the negative linear phase `−ip′(q−q′)/hbar`; equation(5) uses the positive-sign Fourier kernel. Our state is the conjugate of that source amplitude after normalization, and our negative-sign transform is the conjugate of his positive-sign transformed amplitude. The two normalized probability densities are preserved. The initial positive-phase source transcription was incorrect; no change in original source is inferred.
- Kennard uses the subscript letter `i` in `q_i,p_i`. Original337 equation(25) gives twice the position variance;338 gives twice the momentum variance. On338 the first amplitude literally prints quadratic phase coefficient `b²`, the prose calls its coefficient `b`, and the width-product display contains `b²`. The repaired reconstruction introduces a separate actual phase coefficient `beta_K`: after conjugation the chirp is `r=−4s² beta_K`, mean momentum `−hbar c_K`, and `p_i²q_i²=hbar²+4hbar² beta_K²q_i⁴`. Reading the printed phase coefficient as `b²` literally would produce `b⁴` in the width product. No cause, unseen erratum, or novelty is asserted. Zero quadratic phase still permits a linear mean-momentum phase; it becomes a real Gaussian only after deboosting.
- Condon574 equation(4) prints `h M_z/(2pi i)`, whereas direct application of his equation(3) and cyclic partners to a local coordinate test gives `[M_x,M_y]x=−hbar²y=i hbar M_z x`. The repaired source note displays this check and notes that Robertson164 prints the compensating minus sign `−h M_z/(2pi i)`. Absolute uncertainty bounds are insensitive to this overall commutator sign. The printed normalization issues and the annotated Schrödinger translation's squared-covariance issue remain separate; nothing is retroactively attributed to the unseen German1930 original.

The extra337 inspection image is `research/ch18-kennard-337.png`. Review source images and independent checking outputs are reviewer-owned under `book/reviews`; the author did not edit them.

- Condon's original has now been acquired and inspected in full (both printed pages573–574). The earlier R1929 acquisition note describing it as unread is superseded. Original issue: https://archive.org/details/sim_science_1929-05-31_69_1796 . Master `sources/primary/ch18_condon1929_issue.pdf`, extracted original `sources/primary/ch18_condon1929_en.pdf`; controlling images `research/ch18-condon-1.png` and `ch18-condon-2.png` actually viewed. Page573 dates the issue31May1929; page574 gives volumeLXIX, number1796 and author's closing date10May1929. The separate standpoints, rms definition, angular examples and acknowledgements are read. His printed opening bound is h/(2pi), whereas the next page defines rms uncertainty; angular variance equation(6) lacks the explicit action-squared factor. These literal expressions are distinguished from our derived constants, without guessing their cause.
- Published Heisenberg172 has now been visually inspected, confirming title, author and receipt23March1927. The earlier pending first-page note is superseded.
- Bohr original580 has now been visually inspected, including the related lecture date16September1927. The earlier pending first-page note is superseded.
- Schrödinger translation PDF4/7/8 have now been visually inspected: equation(9), literal squared-covariance expansion discrepancy, closing dates and original references. This concerns the annotated English translation, not the still unseen German original.
- Ozawa preprintPDF3 has now been visually inspected, including equations(11)–(15), cross-commutator terms and the sufficient independent-intervention condition. PDF2 was previously inspected.
- German Schrödinger original pages and Weyl1928 controlling pages remain unacquired. GoogleBooks image requests returned identical unavailable-image responses for Weyl66/272; no technical inspection is inferred. A Princeton link to a later Weyl edition returned HTTP401. Access restrictions were not bypassed.
- A broader IA search found `weyl-quantum-theory-of-atomic-process`, whose metadata labels1928 but whose actual English prefaces explicitly follow the second German edition and include Robertson's September1931 translator preface. It is retained as `sources/primary/ch18_weyl1931_translation.pdf`, acquired from https://archive.org/download/weyl-quantum-theory-of-atomic-process/H.%20Weyl%20-%20Quantum%20Theory%20of%20Atomic%20Process%20%281928%29_text.pdf . Preface text was read; no controlling technical page images from this edition have been inspected and it does not close the1928original gap. A misleading IA title for the Prussian1930academy instead returned the philosophical-historical Abhandlungen volume; that irrelevant candidate was identified from its title pages and discarded. It is not cited as Schrödinger evidence.

The records below retain the acquisition trail. These controlling updates give final actual inspection status. The manifest records bytes/checksums, not a claim that every acquired page was read.

## H1927 — W. Heisenberg, published original

Über den anschaulichen Inhalt der quantentheoretischen Kinematik und Mechanik. Zeitschrift für Physik43,172–198(1927), DOI10.1007/BF01397280. Sole author. Receipt23March1927 visible printed172; publisher issue designation March1927 is not an independently established actual day of public availability.

Master: sources/primary/ch18_heisenberg1927_published_de.pdf, acquired https://galileo-unbound.blog/wp-content/uploads/2020/05/heisenberg27.pdf .27PDFpages correspond printed172–198. Text extracted research/ch18-heisenberg-published.txt. Controlling page images actually viewed: printed174,175,176,178,180,187,188,197,198 (research/ch18-published-{3,4,5,7,9,16,17,26,27}.png). Original page172 image available but not yet actually viewed from this published master; first page of alternate26pagecopy viewed. Technical text read for §§1–4 selected passages, including sequential transformation182–184, free evolution187–188, fluorescence191–193, rotor193–195. Not every original equation fully reconstructed.

Historical assertions controlled: microscope174–175/eq1 has order-scale widths;180eq3–6 Gaussian with q1p1=h/(2π) and densitywidths√2timesrms;187–188eq10–17 freeunchirped spreading;197–198 proof correction creditsBohr and says divergence, freeelectronCompton and fluorescence arguments require correction. No inventedprivateconversation, emotionalaccount or actualpublicationday.

Alternate master sources/primary/ch18_heisenberg1927_de.pdf acquired https://fisicafundamental.net/relicario/doc/Heisenberg1927.pdf .26pageoffprintstylecopy, handwrittenannotationunverified, no publishedNachtrag. Actualfirstandlastpageimagesviewed. Never use its missingcorrection as evidence correctiondidnotexist; never identify handwritingwithoutcatalogueevidence.

## K1927 — E. H. Kennard original

Zur Quantenmechanik einfacher Bewegungstypen. Zeitschrift für Physik44,326–352(1927), DOI10.1007/BF01391200. Soleauthor. Extracted PDFpages341–367zeroindexed of original932pagevolume held by C17 author at sources/primary/ch17_zphys44_volume.pdf into unique sources/primary/ch18_kennard1927_de.pdf. Source master https://archive.org/download/zeitschrift-fuer-physik-a-atoms-and-nuclei_1927_44/zeitschrift-fuer-physik-a-atoms-and-nuclei_1927_44.pdf . C17author suppliedroute; C18author personallyinspectedcontrollingimages.

Actual pageimagesviewed326,338,339,340,352.326confirms receipt17July1927.338complexGaussianquadraticphaseandwidthproduct;339nonnegativeGaussianresidualproof/eq27;340alternativeobservationsandmeasurementerror;352acknowledgesBohr,Darwin,Heisenbergdiscussions. OCR research/ch18-kennard.txt. Broaderfield/oscillatormodels326–352notfullyreconstructedbyC18.

Publisher https://link.springer.com/article/10.1007/BF01391200 lists issueApril1927 despite receipt17July1927. Originalreceiptconfirmed, actualpublicavailabilityunresolved. FailedpublisherPDFreturnedHTML, renamed research/ch18-kennard-publisher-access.html; notretainedasfakePDF.

## W1928 — Hermann Weyl first edition

Gruppentheorie und Quantenmechanik. Leipzig:S.Hirzel,1928,viii+288pp. Bibliographicidentityverified with https://ndlsearch.ndl.go.jp/books/R100000002-I000003172182 and GoogleBooksmetadata. Robertson164citesoriginal66and272. Those pages remain uninspected. IAsearch found restricted1981reprint, not accepted as1928firstedition. No DOIinvented, nopreciseproofclaimfromunseenpages. Requiredoriginalcollationremainsopen.

## R1929 — H. P. Robertson original

The Uncertainty Principle. PhysicalReview34(1),163–164(1July1929), DOI10.1103/PhysRev.34.163. Soleauthor. Original https://www2.unicamp.br/~chibeni/textosdidaticos/robertson-1929.pdf acquired sources/primary/ch18_robertson1929_en.pdf. Both controllingimagesresearch/ch18-robertson-{1,2}.png actuallyviewed. APSdirectPDFreturned403; fallbackoriginalverifiedvisually.

163rmsdefinition, expectedcommutatorbound, CondonScience69p57331May1929plusconversationsacknowledgement.164differentialproofrestrictsdisplayedsketchlinearmomenta, dropssurfaceintegral, citesWeyl66/272, angularmomentumexample, dated18June1929. Datedletterisnotjournalreceiptdate. Our domain theorem ismodernreconstruction. Condonoriginalnotread; specificacknowledgementattributedtoRobertsononly.

## S1930 — E. Schrödinger original identity / accessed translation

Zum Heisenbergschen Unschärfeprinzip. Sitzungsberichte der Preußischen Akademie der Wissenschaften, Physikalisch-mathematische Klasse(1930),296–303; offprintXIX. Soleauthor. Vienna bibliography https://zbphysik.univie.ac.at/ausstellung/schroedinger/bibliographie/bibliographie.htm and BnF https://catalogue.bnf.fr/ark:/12148/cb41243860k verifybibliographictrail. OriginalGermanpagesnotyetacquiredorinspected. XIX is supportedbycatalogueandtranslation; some latercitationsgive14, so no suchissue14 claim adopted.

Accessed English translation/annotation A.Angelow,M.-C.Batoni, AboutHeisenbergUncertaintyRelation, BulgarianJournalPhysics26(5–6),193–203(1999), arxiv quant-ph/9903100 https://arxiv.org/pdf/quant-ph/9903100 stored sources/primary/ch18_schrodinger1930_translation.pdf,10PDFpages. Extractedtextread includingeq9and§2; controllingimagesstilltoview. FrontpageannotationandlateradditionsnotattributedtoSchrödinger. Closingdates5June/19June/distributed16July1930remaintranslation-derived. TranslationPDFp7displayssquaredcovarianceinfreevarianceexpansion; modernexpansionrequireslinearC. Literaltranslationdiscrepancyonly; noassertionoforiginalerror, cause, unseenerratumornovelty.

## B1928 — N. Bohr original English Nature paper

The Quantum Postulate and the Recent Development of Atomic Theory. Nature121,580–590(14April1928), DOI10.1038/121580a0. Soleauthor. Original https://informationphilosopher.com/solutions/scientists/bohr/Como_Nature.pdf stored sources/primary/ch18_bohr1928_nature.pdf.11pages printed580–590. Textread580and582–583; actualimagesviewed582–583. Firstpage580imagependingvisualinspection.580footnotedrelatedComolecture16September1927,583numericalaperturesinα, resolutionλ/(2sinα), fullmomentuminterval2hsinα/λ. Distinguish1927lecture,1928publishedrevision,andHeisenbergMarchreceipt. No claimliteralComo transcriptorprivateconversation.

## O2003 — Masanao Ozawa original publication / accessed author preprint

Universally valid reformulation of the Heisenberg uncertainty principle on noise and disturbance in measurement. PhysicalReviewA67,042105(11April2003), DOI10.1103/PhysRevA.67.042105; publisherreceived9October2002. https://arxiv.org/abs/quant-ph/0207121 preprintPDF https://arxiv.org/pdf/quant-ph/0207121 stored sources/primary/ch18_ozawa2003_preprint.pdf.6pages. PDF2definitions7/8andcommutatorexpansion9–11actualimageviewed; PDF3textreadineq14/15, imagepending. Modernoperatordifferenceframeworkisnotattributedto1927; ourswapexampleisnotclaimedashisparticularopticalmodel. PublisherPDFfallbackfailedDNS, preprintsuccess.

## Rights and status

No archivalpageembeddedinreader; originalsarelocalresearchcopiesandlinkedforprovenance. Publicavailabilitydoesnotconstitutereuselicence. Originalgeneratedscientificfiguresareourcomputedwork, notfakefacsimiles. Sourcechecksumsandimagedimensionsarein ch18-source-manifest.json. GermanSchrödingerandWeyloriginalsremainhistoricalacceptanceblockersuntilclosedorrootexplicitlytracksremainingcorpusobligation.
