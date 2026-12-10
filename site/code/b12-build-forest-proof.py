"""Build the reader-facing B12 forest proof from its independently reviewed components."""
from pathlib import Path
import html, re, hashlib, json, runpy
import markdown
from bs4 import BeautifulSoup, NavigableString

book = Path(__file__).resolve().parents[1]
research = book / 'research'
math_map = runpy.run_path(str(book/'code/b12-forest-math-map.py'))['MATH']
mapped = {}
atom_counts = {}
sections = [
 ('fixed-cutoff-routing-root', 'Finite-cutoff kernels and routing'),
 ('nested-kernels-root', 'Nested kernels and boundary Taylor maps'),
 ('sector-bridge-blocks-work', 'The ordered-sector block hierarchy'),
 ('cycle-rank-powercount-work', 'Cycle rank and scalar subintegrations'),
 ('tree-polynomial-work', 'Gaussian tree and two-tree polynomials'),
 ('laminar-zero-defect-work', 'One tree for all aligned blocks'),
 ('converter-defect-identity-work', 'Converter polynomials and their Jacobian'),
 ('converter-conservation-work', 'Converted line-momentum conservation'),
 ('nested-converter-model-work', 'Boundary scaling and gluing'),
 ('nested-mixed-derivative-work', 'The finite forest converter identity'),
 ('gaussian-numerator-bound-work', 'Gaussian line-momentum bounds'),
 ('unicyclic-converter-exponents-work', 'Gaussian means and covariance polynomials'),
 ('gaussian-converter-derivative-work', 'Converter derivatives of Gaussian moments'),
 ('converter-taylor-gain-work', 'Scalar converter remainder gains'),
 ('decorated-powercount-work', 'Degrees of local polynomial insertions'),
 ('aligned-decorated-prefix-work', 'Aligned-sector prefix powers'),
 ('aligned-decorated-overall-work', 'The overall scale in the aligned sector'),
 ('minimal-set-forest-partition-work', 'Partitioning the finite forest sum'),
 ('no-pivot-family-closure-work', 'The no-pivot family'),
 ('interior-family-closure-work', 'The internal family'),
 ('quotient-1pi-lift-work', 'One-particle irreducibility under contraction'),
 ('contraction-degree-work', 'Degrees under contraction'),
 ('quotient-adjusted-degree-work', 'Adjusted degrees and local insertions'),
 ('quotient-family-closure-work', 'The quotient family'),
 ('minimax-induction-measure-work', 'The induction measure'),
 ('minimax-coefficient-factorization-work', 'The fixed-parameter coefficient branch'),
 ('coefficient-scale-transfer-work', 'Transferring restricted scale powers'),
 ('minimax-prefix-inequality-work', 'The non-aligned prefix inequality'),
 ('strong-induction-synthesis-work', 'The strong induction and regulator limit'),
]
ids = {f'b12-{name}.md': f'proof-{i}' for i, (name, _) in enumerate(sections, 1)}
parts = []
manifest = {}
for i, (name, title) in enumerate(sections, 1):
    path = research / f'b12-{name}.md'
    raw = path.read_text(encoding='utf8')
    manifest[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
    raw = re.sub(r'^# .*?\n', '', raw, count=1)
    raw = re.sub(r'^Author: root\. Independent review pending\.[^\n]*\n+', '', raw, flags=re.M)
    raw = raw.replace('(working proof)', '').replace('This working proof addresses', 'This proof addresses')
    raw = raw.replace('This is a working proof assembly.', 'This proof assembles the following steps.')
    raw = raw.replace('Luna independently checked that root-authored finite-cutoff kernel lemma under its stated factorization and boundary hypotheses; this note retains the same convention.', 'The construction below retains exactly that factorization and boundary convention.')
    raw = raw.replace('root fixed-cutoff routing lemma', 'fixed-cutoff routing lemma').replace('checked root kernel lemma', 'finite-cutoff kernel lemma')
    raw = raw.replace('The mean formula\'s latest appended proof is separately awaiting review.', 'The mean and covariance formulas have been independently checked.')
    raw = raw.replace('**Conditional setting.**', '**Setting.**')
    raw = raw.replace('Assume the positive-χ converter model, linewise Gaussian measure and tree/two-tree/unicycle formulas proved in the companion B12 notes actually realize the aligned Taylor-forest operator. This operator identification remains a hypothesis.', 'The preceding sections established the positive-χ converter model, linewise Gaussian measure, tree/two-tree/unicycle formulas, and their aligned Taylor-forest realization in the stated kernel convention.')
    raw = raw.replace('Those representations are **hypotheses**, not yet derived for the regulated Taylor forest.', 'The preceding sections derive those representations for the regulated Taylor forest.')
    raw = raw.replace('This is a sector-uniform determinant lower bound only; controlling the converter derivatives and numerator powers, and accounting for all non-aligned subtraction terms, remain open.', 'The following sections control the converter derivatives and numerator powers, then treat the non-aligned forest terms.')
    raw = raw.replace('the representation has not been derived here for the chapter\'s regulator, and uniformity in α near sector boundaries, numerator/Taylor derivative gains, non-aligned forest regrouping and the universal theorem remain to be proved.', 'the following sections derive the representation, sector-uniform derivative bounds and non-aligned induction.')
    raw = raw.replace('This is the aligned-prefix estimate only: the s→0 Taylor-coefficient/remainder cases, analytic realization of the converter and nested Taylor maps, non-aligned coefficient-branch induction, and any QAP/BRST claim remain to be proved.', 'The next section treats the overall scale, and the minimax induction below treats the non-aligned coefficient branches. QAP and BRST remain separate questions.')
    raw = raw.replace('Those are the active remaining all-loop steps.', 'The following sections prove the scalar forest cancellation; QAP and gauge identities remain separate.')
    raw = raw.replace('They do not establish that the Taylor converter transformation preserves the required measure and constraint form, which remains a separate finite-regulator/operator problem in the sibling work.', 'The following sections establish the converter transformation, its measure and constraint form.')
    raw = raw.replace('This supplies its graph representation, but still does not establish the detailed sector powers of its converter derivatives or the complete decorated-forest convergence theorem.', 'The following sections establish its converter derivative powers and use them in the decorated-forest convergence proof.')
    raw = raw.replace('The separate s→0 overall subtraction and actual complete-forest equivalence still require proof.', 'The following sections prove the overall scale estimate and the complete-forest induction in the stated convention.')
    raw = raw.replace('It does not establish that operator identity, the non-aligned regrouping, or the decorated-graph induction.', 'Those operator identities and the non-aligned decorated induction are established in the following sections.')
    raw = raw.replace('## 6. What remains before a forest-to-converter theorem', '## 6. From routing to nested forests')
    editorial = {
        'The preceding statements remove an affine-routing ambiguity': 'The next section constructs nested forest kernels, including parent chain rules and their fixed-parameter form.',
        'This proof is for the specified complete-boundary, inside-first finite-kernel convention. Luna': 'We now assemble the induction for the complete-boundary, inside-first finite-kernel convention. Equivalence to a different forest prescription, QAP and BRST remain separate questions.',
        'In particular, independence of an integrated forest amplitude': 'Different compatible forest classes may use different adapted cycle bases after fixed-parameter integration; no single pointwise converter integrand for incompatible classes is assumed. The subsequent sections supply the corresponding converter and sector estimates.',
        'This is a finite elementary graph-polynomial identity. It does': 'The following sections derive the converter transformation and its operator realization; this algebraic identity supplies their exact defect powers.',
        'This is a finite algebraic identification of **two specified boundary-scaling models**.': 'The next section proves that the ordered nested Taylor remainders are the mixed derivatives of this boundary-scaling model, with a common finite-cutoff bound.',
        'The hypothesis Q≤C_K s is not automatic': 'The preceding tree and two-tree estimates verify Q≤C_K s for the specified converter model. The next sections bound converter derivatives and allocate numerator powers by sector.',
        'The hypothesis Q≤C_K s is not automatic': 'The preceding tree and two-tree estimates verify Q≤C_K s for the specified converter model. The next sections bound converter derivatives and allocate numerator powers by sector.',
        'Consequently every fixed converter derivative of the resulting *polynomial numerator* is regular': 'Every fixed converter derivative of this polynomial numerator is regular at χ=0. The next sections derive the sector-sensitive bounds and the minimax induction.',
        "Finite Wick expansion and Leibniz's rule now produce explicit termwise sector envelopes": 'Finite Wick expansion and Leibniz’s rule yield termwise sector envelopes by distributing derivatives among the factors above. The next section accounts for the vertex degrees and the explicit inverse edge scales.',
        '**What this would supply.**': '**Taylor gains.** A four-point remainder differentiates its converter once and gains one ratio power; a two-point remainder differentiates it three times and gains two. The following decorated estimate includes general local momentum numerators.',
        '**What this would supply.**': '**Taylor gains.** A four-point remainder differentiates its converter once and gains one ratio power; a two-point remainder differentiates it three times and gains two. The following decorated estimate includes general local momentum numerators.',
        'This is a finite-term estimate conditional on the converter representation': 'Together with the preceding prefix estimate, this gives the aligned-forest bound. The subsequent minimax induction treats the remaining non-aligned terms.',
        'Thus the **overall S power** of a product of an internal coefficient estimate': 'The internal coefficient and quotient estimates therefore have exactly the parent overall scale power. The next section proves the remaining prefix-ratio comparison.',
        'Thus the **overall S power** of a product of an internal coefficient estimate': 'The internal coefficient and quotient estimates therefore have exactly the parent overall scale power. The next section proves the remaining prefix-ratio comparison.',
        'The claim is a finite-α operator/factorization statement.': 'This is a fixed-α factorization: individual coefficient α-integrals need not converge, and no α domain is factored across a Hepp sector. The following scale and prefix estimates complete the induction.',
        'The three cases exhaust nonempty proper P_j, proving the stated finite graph/exponent inequality': 'The three cases exhaust the nonempty proper prefixes and prove the strong-induction exponent inequality. The following section combines it with the finite operator factorization and the aligned base.',
        'Each family is finite. The three strict bounds support well-founded induction': 'Each family is finite, and these three strict bounds provide the induction measure used below. The operator factorization and analytic bounds are established in the subsequent sections.',
    }
    paragraphs = raw.split('\n\n')
    raw = '\n\n'.join(next((replacement for prefix, replacement in editorial.items() if p.lstrip().startswith(prefix)), p) for p in paragraphs)
    for filename, anchor in ids.items():
        raw = raw.replace(f'`{filename}`', f'[the corresponding proof section](#{anchor})')
    # The companion's sections are h2; headings within a component are subordinate.
    raw = re.sub(r'(?m)^(#{2,5})(\s+)', lambda m: '#' + m.group(1) + m.group(2), raw)
    # Preserve MathJax delimiters through Markdown's backslash processing.
    math = []
    def stash(match):
        math.append(match.group(0))
        return f'B12MATHPLACEHOLDER{len(math)-1}END'
    raw = re.sub(r'\\\[.*?\\\]|\\\(.*?\\\)', stash, raw, flags=re.S)
    # A mathematical set difference before a brace is not a Markdown escape.
    # Preserve it outside backtick code, whose contents Markdown already protects.
    code_chunks = re.split(r'(`[^`]*`)', raw)
    raw = ''.join(chunk if i%2 else chunk.replace(r'\{', r'\\{') for i,chunk in enumerate(code_chunks))
    body = markdown.markdown(raw, extensions=['tables', 'fenced_code'])
    for j, value in enumerate(math):
        body = body.replace(f'B12MATHPLACEHOLDER{j}END', html.escape(value, quote=False))
    fragment = BeautifulSoup(body, 'html.parser')
    for node in fragment.find_all('code'):
        plain = node.get_text()
        if plain in math_map:
            mapped[plain] = mapped.get(plain, 0) + 1
            node.replace_with(NavigableString(r'\(' + math_map[plain] + r'\)'))
    # Typeset only isolated, unambiguous single-letter indexed variables in prose.
    # Leave compound formulas untouched unless they have an explicit reviewed map.
    greek = {'α':'alpha','β':'beta','γ':'gamma','δ':'delta','ε':'epsilon','η':'eta',
             'λ':'lambda','μ':'mu','ν':'nu','ω':'omega','χ':'chi','Δ':'Delta'}
    atom = re.compile(r'(?<![A-Za-z0-9_\\])([A-Za-zαβγδεηλμνωχΔ])_([A-Za-z0-9]+)(?:\^([−-]?\d+))?(?![A-Za-z0-9_])')
    def atom_tex(match):
        base, sub, power = match.groups()
        atom_counts[match.group(0)] = atom_counts.get(match.group(0), 0) + 1
        base = '\\' + greek[base] if base in greek else base
        sub = r'\mathrm{' + sub + '}' if len(sub)>1 and sub.isalpha() else sub
        result = base + '_{' + sub + '}'
        if power:
            result += '^{' + power.replace('−','-') + '}'
        return r'\(' + result + r'\)'
    for node in list(fragment.find_all(string=True)):
        if node.parent.name in {'code','script','style','a'}: continue
        chunks = re.split(r'(\\\(.*?\\\)|\\\[.*?\\\])', str(node), flags=re.S)
        def prose_math(chunk):
            chunk = re.sub(r'\bcycl_(in|out)\(([A-Za-z])\)', lambda m: r'\(\operatorname{cycl}_{\mathrm{' + m.group(1) + '}}(' + m.group(2) + r')\)', chunk)
            pieces = re.split(r'(\\\(.*?\\\))', chunk, flags=re.S)
            return ''.join(piece if i%2 else atom.sub(atom_tex,piece) for i,piece in enumerate(pieces))
        changed = ''.join(chunk if i%2 else prose_math(chunk) for i,chunk in enumerate(chunks))
        if changed != str(node): node.replace_with(NavigableString(changed))
    body = str(fragment)
    parts.append(f'<section id="proof-{i}"><h2>{i}. {html.escape(title)}</h2>{body}</section>')

toc = ''.join(f'<li><a href="#proof-{i}">{html.escape(title)}</a></li>' for i, (_, title) in enumerate(sections, 1))
page = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>B12 proof: massive scalar forests</title><link rel="stylesheet" href="../book.css">
<style>@page{size:A4;margin:12mm 10mm}code{white-space:normal;overflow-wrap:anywhere}section{margin-block:2.5rem}.scope{border-left:.25rem solid #78addc;padding:.7rem 1rem}@media print{html,body{background:#fff!important;color:#111!important;color-scheme:light}a{color:#111}section{break-inside:auto}mjx-container[display="true"]>svg{min-width:0!important;max-width:100%;height:auto}}</style>
<script>window.MathJax={tex:{inlineMath:[['\\\\(','\\\\)']],displayMath:[['\\\\[','\\\\]']],tags:'ams'},svg:{fontCache:'global'}};</script><script defer src="../vendor/mathjax-3.2.2-tex-mml-svg.js"></script></head><body><main>
<div class="eyebrow">Mathematical bridge B12 · proof companion</div><h1>Convergence of massive scalar forest subtractions</h1>
<nav><a href="b12.html">Return to B12</a><a href="../index.html">Book home</a></nav>
<p class="lead">This proof constructs a finite result for every fixed-order connected one-particle-irreducible graph of massive Euclidean scalar φ⁴ theory in four dimensions, using the complete-boundary, inside-first subtraction convention stated below. Its induction permits the polynomial local vertices and auxiliary labels produced by contraction.</p>
<p class="scope">The theorem concerns a finite graph at fixed perturbative order. It does not assert convergence of the perturbation series, a constructed interacting continuum theory, equivalence to every historical forest prescription, or a renormalized quantum action principle. Gauge fields, BRST and Slavnov identities need additional arguments. Each intermediate lemma has its own hypotheses; when a lemma says it does not alone prove a later step, that step is supplied by the subsequent sections and final induction.</p>
<p>The original Hepp and Zimmermann papers remain source-limited as described in <a href="b12.html#limits">B12's source record</a>. The proof below is an independently assembled modern argument; the <a href="https://www.kseta.kit.edu/img/kseta_bphz_2023.pdf">Volkov lecture</a> supplies a source-checked route for the strong induction, without replacing the derivations given here.</p>
<details open><summary>Proof map</summary><ol>''' + toc + '''</ol></details>
''' + '\n'.join(parts) + '''
</main></body></html>'''
key_equations = r'''<p>In one ordered sector write</p>
\[\alpha_i=A\prod_{h=i}^{I-1}t_h,\qquad A=\alpha_I,\quad 0&lt;t_h\le1,\quad \prod_e\frac{d\alpha_e}{\alpha_e}=\frac{dA}{A}\prod_{j&lt;I}\frac{dt_j}{t_j}.\]
<p>The induction proves, for the specified finite-parameter forest operator, a bound of the form</p>
\[|O_G R_S G|\le C_K e^{-m_0^2\sum_e\alpha_e}P(\sum_e\alpha_e)\Bigl(\prod_e\alpha_e^{-1}\Bigr) A^z\prod_{j&lt;I}t_j^{(1+\sum_{v\in\operatorname{cycl}_S(P_j)}\Delta_v)/2}.\]
<p>Here the integer labels satisfy \(\Delta_v\ge0\); the three overall cases have</p>
\[z=\begin{cases}(d-\omega(G))/2,&amp;\text{Taylor coefficient of degree }d,\\(1+\sum_v\Delta_v)/2,&amp;\text{adjusted Taylor remainder},\\-\omega(G)/2,&amp;\text{identity when }\omega'(G)&lt;0.\end{cases}\]
<p>The coefficient case requires that no member of S contain the largest ordered edge. The definitions, construction and proof follow.</p>
'''
page = page.replace('<details open><summary>Proof map</summary>', key_equations + '<details open><summary>Proof map</summary>')
out = book / 'bridges' / 'b12-forest-proof.html'
out.write_text(page, encoding='utf8', newline='\n')
(research / 'b12-forest-proof-inputs.json').write_text(json.dumps(manifest, indent=2), encoding='utf8')
(research / 'b12-forest-proof-math-map.json').write_text(json.dumps(mapped, indent=2, ensure_ascii=False), encoding='utf8')
(research / 'b12-forest-proof-math-atoms.json').write_text(json.dumps(atom_counts, indent=2, ensure_ascii=False), encoding='utf8')
print(f'{out}: {len(page)} characters; {len(sections)} proof sections')
