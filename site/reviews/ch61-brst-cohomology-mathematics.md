# Independent mathematics review — C61 BRST doublet lemma

**Reviewed artifact:** `book/research/ch61-brst-cohomology-terra-work.md`  
**Exact SHA-256:** `8e8182d35be98f7b95efcf2ab997502feea86fe9fabc953d9440793dfd813f67`  
**Reviewer:** Luna, independent model review  
**Disposition:** Bounded PASS for the stated off-shell polynomial jet complex and coefficientwise (s,d) convention. This does not pass or imply the remaining C61 all-orders renormalization program.

## Independent proof check

Let (N) count total occurrences of the antighost jets (u_I^a) and auxiliary jets (v_I^a). With (h=u_I^a\partial^L/\partial v_I^a), the graded anticommutator ({s,h}=sh+hs) is an even derivation. On generators: (u) maps to (h(su)=h(v)=u); (v) maps to (s(hv)=s(u)=v); on every other generator both terms vanish because it and its (s)-variation are independent of the doublet. Hence ({s,h}=N) on the polynomial algebra. Finite polynomial degree makes the sum defining (h) finite on each element.

Both (s) and total differentiation preserve N-degree: (s u_I=v_I) preserves the count, (s v_I=0), other transformations stay in the N=0 algebra, and total derivatives only shift jet indices. The stated coefficientwise extension also gives (hd=dh). Thus the homogeneous components of (s a+d b_{\rm form}=0) obey the same equation separately. For each (n>0), applying (h) and using ({s,h}=N) yields

\[
 n a_n=s(h a_n)-d(h b_n),
\]

so (a-a_0=s\sum_{n>0}h a_n/n-d\sum_{n>0}h b_n/n). These are local polynomial forms in the same complex. The N=0 part remains a cocycle, proving surjectivity on (H(s|d)). If an N=0 representative is trivial in the full algebra, projecting (a_0=s r+d t) to N=0 gives (a_0=s r_0+d t_0) because both operators preserve N. This proves injectivity. Setting (d b_{\rm form}=0) gives the same argument for (H(s)).

The proof correctly depends on the off-shell pair (s\bar c=b, sb=0), independence of all other (s)-variations from ̅c and b, nilpotence, commutation of (s) with total derivatives, polynomial finite-jet closure, and no quotient by equations of motion. The stated dimension caveat is also correct: a dimension-filtered subcomplex inherits the contraction only if (h) preserves its bound.

## Scope and limits

This result removes a contractible antighost/auxiliary pair from the specified off-shell polynomial complex, including relative cohomology modulo (d). It does not classify the remaining SU(2) cohomology, source-extended or on-shell cohomology, anomaly coefficients, stability, QAP, forest locality or all-orders induction. The cited Barnich–Brandt–Henneaux section is described as web-extracted text rather than page-image verified; this review checks the displayed proof independently and does not certify that source transcription or historical attribution.

For convention clarity in later reuse, explicitly state that (s) acts coefficientwise on forms and fixes the (dx^\mu), so the declared (sd=ds) is distinguished from a total-grading convention in which one packages the bicomplex differentials with an extra sign. This is notation precision; the displayed proof is correct under the convention already specified in the note.

## Convention clarification transfer

The current note is SHA-256 `8e8182d35be98f7b95efcf2ab997502feea86fe9fabc953d9440793dfd813f67`. The author reports this successor changes only the (s,d) convention sentence; the current text now explicitly says (s) and (h) act coefficientwise on forms and fix (dx), so they commute with (d) as ordinary operators, while total-grading conventions introduce the corresponding signs. I re-read the current note: the doublet proof and assumptions are unchanged, and (hd=dh) and the displayed (d)-exact sign agree with that convention. The bounded proof verdict transfers to this exact hash. Source-text access remains web-extracted only.
