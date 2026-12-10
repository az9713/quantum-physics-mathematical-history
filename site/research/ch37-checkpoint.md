# C37 author checkpoint

Owner: /root/author_ch37; saved 2026-12-09.

Saved actual prose: book/chapters/ch37.html sections 37.1–37.5. Includes full bracket definition; conserved quantities; Liouville/Jacobian proof; canonical maps; FI determinant proof; boundary flux; Euler equations from rotating axes; exact low-energy elliptic solution with special functions defined/derived; all-energy quadrature; nonlinear stable axes and separatrix instability; subordinate Poisson proof; statistical and global topology limits.

Saved original sources in book/research/ch37-{nambu1973,takhtajan1993,chatterjee1995,dito1996}.{pdf,txt}. Nambu 1973 all eight pages extracted, original pages2408,2409,2411 images personally inspected using view_image. Pages 2405/2410/2412 images saved for next inspection. NOTE final PDF page contains Nambu references at top and start of a DIFFERENT paper below; do not attribute later text to Nambu.

Saved executed book/code/ch37_checks.py; book/research/ch37-checks.json. Sympy canonical FI example=0; explicit real symmetric 3x3 operator FI counterexample found. Euler independent DOP853 vs elliptic max1.8899e-12, sphere max1.7764e-14, energy max5.9397e-15. Figures book/figures/ch37-euler-{intersection,time}.svg and matching PNG in research. Both PNGs inspected; first needs change to ax.set_proj_type("ortho") as caption already says orthographic; otherwise completed geometry is transparent full wireframe, arrows only on blue branch.

Next: write sections37.6 higher-arity and six-dimensional direct-sum FI failure;37.7 loop-surface action with full variation;37.8 quantum triplecommutator unit/Leibniz/FI exact failures and original Nambu Jordan/Cayley limits;37.9 scoped subsequent attempts; problems full solutions; bibliography/source/claim/notation/result ledgers. Then inspect sources p2405/2410/2412 and Takhtajan/Chatterjee relevant actual PDF pages; browser1440/390 MathJax+print; chapter hash and handoff for independent review.

Exact matrix FI example: T(A,B,C)=ABC+BCA+CAB-BAC-ACB-CBA. Let A=C=E11,B=E22,D=S12=E12+E21,E=S13=E13+E31. T(C,D,E)=-E23+E32; T(A,B,D)=-E12+E21; T(A,B,E)=0; T(A,B,C)=0. LHS FI=0; only nonzero RHS=T(C,T(A,B,D),E)=-S23. Residual=S23. Already tested exact.

Higher-dimensional classical counterexample to implement/test: Π=∂123+∂456 on R6. a=x1*x4,b=x2 gives D_ab=x4∂3. f=x3,g=x5,h=x6: D{fgh}=0, RHS={x4,x5,x6}=1. Thus FI residual=-1; each individual triple and direct-sum vector field volume preservation not enough for bracket FI.

No shared index/plan/CSS/bibliography/state touched. No independent review claimed. Tool update_running_summary absent in this subagent's ALL_TOOLS. User authorization through root permits continued work without skill per-chapter pauses.
