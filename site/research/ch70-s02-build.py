from pathlib import Path
import markdown
import re

ROOT = Path(__file__).resolve().parents[1]
NOTES = ROOT / "research" / "ch70-s02-proof-notes.md"
OUT = ROOT / "chapters" / "ch70-s02.html"

notes = NOTES.read_text(encoding="utf-8")
body = notes.split("## A. Classification theorem and scope", 1)[1].split("## G. Worked-problem targets", 1)[0]
body = "## A. Classification theorem and scope" + body
slash=chr(92)
math_fragments=[]
math_re=re.compile(slash+r"\\[.*?"+slash+r"\\]|"+slash+r"\\(.*?"+slash+r"\\)",re.S)
def hide_math(match):
    token=f"ZZQTMATH{len(math_fragments)}QQZ"
    math_fragments.append(match.group(0).replace("<","&lt;"))
    return token
body=math_re.sub(hide_math,body)
content = markdown.markdown(body, extensions=["extra", "toc"])
for i, fragment in enumerate(math_fragments):
    content=content.replace(f"ZZQTMATH{i}QQZ",fragment)
content=content.replace('id="e-determinants-and-the-unique-mathinlineopend_16mathinlineclose-even-gluing"','id="e-determinants-and-the-unique-d16-even-gluing"')

solutions = r"""
<section id="worked"><h2>G. Worked problems with complete solutions</h2>
<details><summary>Problem 1 — the first theta coefficient</summary>
<p><strong>Problem.</strong> Given E₄ = 1 + 240q + O(q²), find the q coefficient of E₄² and explain its lattice meaning.</p>
<p><strong>Solution.</strong> A degree-one term in the square comes only from 1·240q or 240q·1. Thus [q]E₄² = 240 + 240 = 480. The theta series is ΘΛ = Σₓ∈Λ q^(x²/2). Evenness makes its exponents integral, and exponent 1 is equivalent to x² = 2. So 480 is exactly the norm-two vector count.</p></details>
<details><summary>Problem 2 — root counts and equality cases</summary>
<p><strong>Problem.</strong> Count E₈ and D₁₆ roots and verify the rank-16 totals.</p>
<p><strong>Solution.</strong> E₈ integer roots choose 2 of 8 positions and 4 sign pairs: 4·C(8,2)=112. Half-integer roots have eight ±½ entries; even minus parity leaves 2⁷=128. Therefore E₈ has 112+128=240 roots and E₈⊕E₈ has 480. D₁₆ roots likewise choose two positions and two signs: 4·C(16,2)=480. The proved rank bound says equality at 480 occurs only for these two root systems; the height descent ensures the simple-root graph determines every root, not only the simple ones.</p></details>
<details><summary>Problem 3 — the D₁₆ discriminant form</summary>
<p><strong>Problem.</strong> Find D₁₆*/D₁₆ and the even index-two gluings.</p>
<p><strong>Solution.</strong> Pairing a dual vector with every eᵢ−eⱼ forces all coordinate differences integral; hence coordinates are all integral or all half-integral. Modulo D₁₆ these give four classes: 0, v=e₁, s=(½,…,½), c=(½,…,½,−½). Each nonzero class has order two. Their squared norms modulo 2 are q(v)=1 and q(s)=q(c)=16/4=4≡0. An even extension must choose an isotropic order-two class, so it adjoins s or c. Reflecting one coordinate preserves D₁₆ and exchanges these classes. Thus both choices are isometric and yield the unique extension D₁₆⁺=D₁₆∪(s+D₁₆), with determinant 4/2²=1.</p></details>
<details><summary>Problem 4 — vertex weights and root-current poles</summary>
<p><strong>Problem.</strong> Derive the vertex weight and the opposite-root poles from Xᴵ(z)Xᴶ(w) ~ −δᴵᴶ log(z−w).</p>
<p><strong>Solution.</strong> Contracting ∂Xᵢ once into exp(iα·X) gives −iαᵢ/(z−w). The double contraction with T=−½:∂X·∂X: is −½(−i)²α²/(z−w)² = α²/[2(z−w)²]. The single contractions give ∂V/(z−w), so h=α²/2. Hᵢ=i∂Xᵢ then gives Hᵢ(z)Vα(w)~αᵢVα/(z−w). For α²=2, VαV−α has leading (z−w)⁻²; expanding the uncontracted exponential gives 1+(z−w)α·H+…, and ε(α,−α)=1 yields the simple pole α·H/(z−w).</p></details>
<details><summary>Problem 5 — massless internal sectors</summary>
<p><strong>Problem.</strong> Solve N = Ñ−1+p²/2 and α′M²/2=2N for M²=0, with N,Ñ nonnegative integers and p²≥0.</p>
<p><strong>Solution.</strong> M²=0 forces N=0, so p²/2=1−Ñ. Nonnegativity permits only Ñ=0 or 1. If Ñ=0, p²=2, giving 480 norm-two lattice momenta. If Ñ=1, p²=0, and positive definiteness forces p=0, giving 16 Cartan oscillator directions. Ñ≥2 would require p²<0 and is impossible. The free internal current count is therefore 480+16=496.</p></details></section>
"""

history = r"""
<section id="sources"><h2>H. Original papers and what they establish</h2>
<p>Gross, Harvey, Martinec and Rohm’s four-page “Heterotic String” letter (<em>Physical Review Letters</em> 54 (1985), 502–505; received 21 November 1984) introduces the left/right construction. Its p.503 equations give the compactification momenta and level matching; p.504 counts 480 nonzero-weight vectors plus 16 neutral vectors and explicitly marks some interacting diagrams as not yet computed. The letter announces the lattice choices; it does not supply the classification proof given here.</p>
<p>The subsequent paper, “Heterotic String Theory I: The Free Heterotic String,” <em>Nuclear Physics B</em> 256 (1985), 253–284, states the even self-dual lattice conditions and the two rank-16 choices on p.264, constructs the Spin(32)/Z₂ weight lattice and root count on pp.265–266, and develops lattice translation operators/current generators on pp.269–271. This supplement independently supplies the classification and cocycle calculations. Part I Eq. (2.59), p.270, prints ε(K,0)=1 and ε(K,−K)=−1; this supplement uses the coboundary-rephased convention ε(λ,−λ)=+1 for its opposite-root OPE and does not present its phase as the printed source convention. Part II, “The Interacting Heterotic String,” <em>Nuclear Physics B</em> 267 (1986), 75–124, discusses the self-dual lattice in its one-loop modular transformation on p.116. The theta transformation proved above is one factor in that story, not the complete interacting amplitude.</p>
<ul><li><a href="../research/ch70-heterotic1985-prl.pdf">Gross et al., 1985 PRL scan</a> (all four pages visually inspected; SHA-256 <code>c00d69656ffbb9d3ec9647fe578af9e285b4c307604d2e14248a57333a7bb00f</code>).</li><li><a href="../research/ch70-heterotic1985-I.pdf">Gross et al., 1985 Part I scan</a> (selected pages 262, 264–266, 269–271 visually inspected; SHA-256 <code>fb02ad92498c05356851808c544eb4f881827dabe18b6d97273a403f42b26175</code>).</li><li><a href="../research/ch70-heterotic1986-II.pdf">Gross et al., 1986 Part II scan</a> (pp.75 and 116 visually inspected; SHA-256 <code>f725298ae27b0d81ff64a3aea2bee3d37cf6ac8271b63deeff90917f5989d42d</code>).</li></ul>
<p>Conventions: the original free-string paper uses α′ = 1/2 and writes its internal vertex as exp(2iK·X<sub>GMR</sub>); its product has factor (z−w)<sup>K·L</sup>. The rescaled field X = 2X<sub>GMR</sub> has contraction X(z)X(w) ∼ −log(z−w), so lattice momentum λ corresponds to source momentum K, and root vectors have λ² = 2.</p>
<p>Here we prove the rank-16 lattice classification and the level-one currents of the stated free chiral theory. This does not prove the full interacting heterotic construction. The source links above record selected inspected pages, not full line-by-line collation of either long paper.</p></section>
"""

figure = r"""
<figure class="proof-map" aria-labelledby="proof-map-caption">
<div class="proof-step"><strong>1 · Theta series</strong><span>Modularity fixes the weight-8 form.</span></div>
<div class="proof-arrow" aria-hidden="true">↓</div>
<div class="proof-step"><strong>2 · Root count</strong><span>The coefficient of q is 480 norm-two roots.</span></div>
<div class="proof-arrow" aria-hidden="true">↓</div>
<div class="proof-step"><strong>3 · Root geometry</strong><span>ADE graphs and explicit counts leave E₈⊕E₈ or D₁₆.</span></div>
<div class="proof-arrow" aria-hidden="true">↓</div>
<div class="proof-step"><strong>4 · Even gluing</strong><span>Determinants give E₈⊕E₈ or the unique D₁₆⁺ extension.</span></div>
<div class="proof-arrow" aria-hidden="true">↓</div>
<div class="proof-step"><strong>5 · Free currents</strong><span>480 root currents plus 16 Cartan currents make 496.</span></div>
<figcaption id="proof-map-caption">The classification proof’s dependency chain. Each step is justified below; the schematic is not itself a proof.</figcaption>
</figure>
"""

html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>C70-S02. Rank-16 heterotic lattices and their current algebra</title>
<link rel="icon" href="data:,"><link rel="stylesheet" href="../book.css">
<style>
@page{{size:A4;margin:12mm 11mm}}
main{{max-width:1050px;margin:auto;padding:1rem}}
nav.section-nav{{display:flex;flex-wrap:wrap;gap:.65rem 1rem;margin:1rem 0;padding:.75rem;border:1px solid #466079;border-radius:.6rem}}
.theorem,.source-note{{border-left:4px solid #65b5c9;padding:.8rem 1rem;background:rgba(70,120,150,.12);margin:1rem 0}}
.proof-map{{display:grid;grid-template-columns:1fr;gap:.25rem;max-width:850px;margin:1.25rem auto;padding:1rem;border:1px solid #58728a;border-radius:.75rem}}
.proof-step{{display:grid;grid-template-columns:minmax(9rem,15rem) 1fr;gap:1rem;align-items:center;padding:.85rem 1rem;border:1px solid #708799;border-radius:.5rem;background:rgba(73,121,148,.12)}}
.proof-arrow{{text-align:center;font-size:1.35rem;color:#2a829d;line-height:1}}
@media screen and (min-width:800px){{.proof-map{{grid-template-columns:repeat(5,1fr);align-items:stretch}}.proof-step{{display:flex;flex-direction:column;align-items:flex-start;justify-content:center;min-height:8rem}}.proof-arrow{{display:none}}}}
details{{border:1px solid #516273;border-radius:.5rem;padding:.65rem .9rem;margin:.8rem 0}}
summary{{cursor:pointer;font-weight:650}}
table{{border-collapse:collapse;width:100%;margin:.8rem 0}}th,td{{border:1px solid #687988;padding:.45rem;text-align:left}}code{{overflow-wrap:anywhere;word-break:break-word}}
ul,ol{{line-height:1.55}}
@media screen and (max-width:680px){{main{{padding:.8rem}}mjx-container[display="true"]{{max-width:100%;overflow-x:auto;overflow-y:hidden}}}}
@media print{{:root{{color-scheme:light!important}}html,body{{background:white!important;color:#111!important}}main{{max-width:none;padding:0}}a{{color:#111;text-decoration:none}}details[open]>summary{{display:list-item}}details:not([open])>*{{display:block!important}}}}
</style>
<script>let ch70s02PrintStates=null;window.addEventListener('beforeprint',()=>{{ch70s02PrintStates=[...document.querySelectorAll('details')].map(d=>d.open);document.querySelectorAll('details').forEach(d=>d.open=true)}});window.addEventListener('afterprint',()=>{{if(ch70s02PrintStates){{document.querySelectorAll('details').forEach((d,i)=>d.open=ch70s02PrintStates[i]);ch70s02PrintStates=null}}}});</script>
<script>window.MathJax={{tex:{{inlineMath:[['\\\\(','\\\\)']],displayMath:[['\\\\[','\\\\]']],tags:'ams'}},svg:{{fontCache:'global'}}}};</script><script defer src="../vendor/mathjax-3.2.2-tex-mml-svg.js"></script>
<!-- CHAPTER-NAV:head:BEGIN -->
<link rel="stylesheet" href="../chapter-navigation.css">
<!-- CHAPTER-NAV:head:END -->
</head><body data-chapter="70"><main>
<!-- CHAPTER-NAV:top:BEGIN -->
<nav class="chapter-nav" aria-label="Chapter navigation, beginning"><a rel="prev" href="ch70-s01.html">Previous · C70-S01: Why the covariant string has no negative-norm states</a><a class="chapter-nav-index" href="../index.html">Index</a><a class="chapter-nav-index" href="../history.html">History &amp; lives</a><a class="chapter-nav-index" href="ch70.html">Parent: Chapter 70</a><a rel="next" href="ch71.html">Next · Chapter 71</a><div class="chapter-nav-supplements"><a href="ch70-s01.html">C70-S01</a><a href="ch70-s02.html">C70-S02</a></div></nav>
<!-- CHAPTER-NAV:top:END -->
<div class="eyebrow">Chapter 70 supplement · C70-S02</div>
<h1>Rank-16 heterotic lattices and their current algebra</h1>
<p class="lead">The free heterotic construction selects a sixteen-dimensional even self-dual Euclidean lattice. This supplement proves that only two isometry classes meet that condition, then derives how their norm-two vectors and sixteen Cartan directions become a level-one current algebra.</p>
<aside class="theorem"><strong>The theorem and boundary.</strong> Every positive-definite, even, integral, unimodular lattice of rank 16 is isometric to E₈ ⊕ E₈ or D₁₆⁺. In the free chiral-boson theory explicitly defined below, these produce the Lie algebras 𝔢₈ ⊕ 𝔢₈ and 𝔰𝔬(32) at level one; the spinor coset fixes the global form in the second case. These statements do not prove the complete interacting heterotic string.</aside>
{figure}
<nav class="section-nav"><a href="#a-classification-theorem-and-scope">Theorem</a><a href="#b-theta-series-modularity-weight-eight-and-480-roots">Theta proof</a><a href="#c-deriving-the-finite-ade-root-system-list">ADE derivation</a><a href="#d-root-counts-and-the-sharp-rank-16-bound">Root counts</a><a href="#e-determinants-and-the-unique-d16-even-gluing">Gluing</a><a href="#f-free-chiral-bosons-and-the-physical-current-algebra">Currents</a><a href="#worked">Worked problems</a><a href="#sources">Sources</a><a href="ch70.html">Parent C70</a><a href="ch70-s01.html">C70-S01</a></nav>
{content}
{solutions}
{history}
<!-- CHAPTER-NAV:bottom:BEGIN -->
<nav class="chapter-nav" aria-label="Chapter navigation, end"><a rel="prev" href="ch70-s01.html">Previous · C70-S01</a><a class="chapter-nav-index" href="../index.html">Index</a><a class="chapter-nav-index" href="../history.html">History &amp; lives</a><a class="chapter-nav-index" href="ch70.html">Parent: Chapter 70</a><a rel="next" href="ch71.html">Next · Chapter 71</a></nav>
<!-- CHAPTER-NAV:bottom:END -->
</main></body></html>'''

if OUT.exists():
    previous = OUT.read_text(encoding="utf-8")
    for name in ("head", "top", "bottom"):
        pattern = re.compile(rf"<!-- CHAPTER-NAV:{name}:BEGIN -->.*?<!-- CHAPTER-NAV:{name}:END -->", re.S)
        match = pattern.search(previous)
        if match:
            html = re.sub(rf"<!-- CHAPTER-NAV:{name}:BEGIN -->.*?<!-- CHAPTER-NAV:{name}:END -->", lambda _: match.group(0), html, count=1, flags=re.S)
OUT.write_text(html, encoding="utf-8", newline="")
print(f"Wrote {OUT} ({len(html)} characters)")
