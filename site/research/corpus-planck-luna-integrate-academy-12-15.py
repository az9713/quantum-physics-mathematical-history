from __future__ import annotations

import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
chapter = ROOT / "chapters" / "ch01-s01.html"
snapshot = ROOT / "research" / "corpus-planck-luna-ch01-s01-before-academy-12-15.html"

source_bytes = chapter.read_bytes()
source_hash = hashlib.sha256(source_bytes).hexdigest().upper()
expected_hash = "E93D547CD0AE0FEF7DCC5311B5CB52E8AA208F82E397B406B1DCFC6EE7F8B308"
if source_hash != expected_hash:
    raise SystemExit(f"Refusing unexpected C01-S01 bytes: {source_hash}")

text = source_bytes.decode("utf-8")
nav = re.compile(rb"<!-- CHAPTER-NAV:[^\r\n]+?BEGIN -->.*?<!-- CHAPTER-NAV:[^\r\n]+?END -->", re.S)
nav_before = nav.findall(source_bytes)
if len(nav_before) != 3:
    raise SystemExit(f"Expected three marked navigation blocks, found {len(nav_before)}")
if snapshot.exists():
    raise SystemExit(f"Snapshot already exists: {snapshot}")
snapshot.write_bytes(source_bytes)

old_status = "while the second communication’s equations (28)–(69) now have a bounded reconstruction below; the Academy paper’s equations (12)–(15) remain open."
new_status = "while the second communication’s equations (28)–(69) and the Academy paper’s phase-boundary equations (12)–(16) now have bounded reconstructions below. The Academy’s maximum-radial-kinetic-energy frequency rule remains a separate physical hypothesis."
if text.count(old_status) != 1:
    raise SystemExit("Could not find unique status sentence")
text = text.replace(old_status, new_status)

label_start = "Let \\(\\kappa\\) denote the attractive coupling, \\(\\mu\\) the reduced mass, and \\(q'>q>0\\) the two integer labels appearing in the source’s equation (16):"
label_end = " the source’s equation (16):"
academy_pos = text.find("<p>The Prussian Academy communication")
label_pos = text.find(label_start, academy_pos)
label_finish = text.find(label_end, label_pos)
if academy_pos < 0 or label_pos < 0 or label_finish < 0:
    raise SystemExit("Could not find Academy label scope")
new_label = "Let n,q∈N₀ be the source’s nonnegative labels, with q′=n+q as defined in equation (16). Regular noncollision ellipses have q&gt;0; a nonzero radial-emission line requires n&gt;0. The source’s full label domain does not impose q′&gt;q&gt;0."
text = text[:label_pos] + new_label + text[label_finish + len(label_end):]

old_emit = "This is a consequence of his extra frequency rule, not a derivation of that rule or a modern transition theory. Planck compares the resulting frequency difference with the Rydberg constant and discusses its relation to Bohr’s proposal.</p>"
new_emit = "This is a consequence of his extra frequency rule, not a derivation of that rule or a modern transition theory. Planck compares the resulting frequency difference with the Rydberg constant and discusses its relation to Bohr’s proposal.</p>"
if text.count(old_emit) != 1:
    raise SystemExit("Could not locate Academy emission paragraph")

proof = r'''<details class="proof" id="academy-1915-equations-12-15"><summary>Full reconstruction: Planck’s Academy phase boundaries (12)–(16)</summary>
<p><strong>Source map.</strong> The separate Academy paper’s p.909 equation (4) assigns (g_n=nh) and (g'_q=(qh)^2), with (n,qinmathbb N_0). On p.911, equations (12)–(13) give the radial and angular phase boundaries; equations (14)–(15) apply the cell rule. Equation (16) on p.912 defines (q'=n+q). The original page images were read in the distinct Cornell-attributed volume <a href="https://books.google.com/books?id=n0g8AQAAMAAJ&amp;pg=PA909">Google Books volume n0g8AQAAMAAJ</a>. A source map and the modern derivations are also available in the <a href="../research/corpus-planck-luna-1915-academy-12-15-reconstruction.md">standalone reconstruction note</a>.</p>
<p><strong>Radial boundary.</strong> Write the relative Coulomb Hamiltonian at negative energy and introduce the semimajor axis (a), positive parameter (c), and specific angular momentum (c'):</p>
\[
H=\frac{p_r^2}{2\mu}+\frac{L^2}{2\mu r^2}-\frac{\kappa}{r}=-\frac{\mu c^2}{2},\qquad a=\frac{\kappa}{\mu c^2},\qquad L=\mu c'.
\tag{P15.A1}
\]
<p>For the nondegenerate radial cycle, assume (0\lt e\lt1). Kepler’s relation gives</p>
\[
L^2=\mu\kappa a(1-e^2),\qquad \sqrt{\mu\kappa a}=\frac{\kappa}{c},\qquad \sqrt{1-e^2}=\frac{\mu c'c}{\kappa}.
\tag{P15.A2}
\]
<p>With eccentric anomaly (u), (r=a(1-e\cos u)), (dt/du=(1-e\cos u)/n_K), and (n_K=\sqrt{\kappa/(\mu a^3)}). Hence</p>
\[
\dot r=\frac{a e n_K\sin u}{1-e\cos u},\qquad dr=a e\sin u\,du,
\]
<p>and the radial action around one full oscillation is</p>
\[
J_r=\frac{1}{2\pi}\oint p_r\,dr
=\frac{\sqrt{\mu\kappa a}}{2\pi}\int_0^{2\pi}\frac{e^2\sin^2u}{1-e\cos u}\,du.
\tag{P15.A3}
\]
<p>The integrand separates as</p>
\[
\frac{e^2\sin^2u}{1-e\cos u}=1+e\cos u-\frac{1-e^2}{1-e\cos u},\qquad
\int_0^{2\pi}\frac{du}{1-e\cos u}=\frac{2\pi}{\sqrt{1-e^2}}.
\]
<p>Substitution yields</p>
\[
\int_0^{2\pi}\frac{e^2\sin^2u}{1-e\cos u}\,du=2\pi(1-\sqrt{1-e^2}),\qquad
J_r=\frac{\kappa}{c}-L.
\tag{P15.A4}
\]
<p>Planck’s radial phase boundary is (g=2\pi J_r). Therefore</p>
\[
g=2\pi\left(\frac{\kappa}{c}-\mu c'\right)
=2\pi\kappa\left(\frac1c-\frac{\mu c'}{\kappa}\right)=2\pi\kappa\gamma,
\qquad \gamma=\frac1c-\frac{\mu c'}{\kappa}>0.
\tag{P15.A5}
\]
<p>This recovers equation (12). The calculation assumes two distinct radial turning points. As (e\to0), (J_r\to0), giving the circular (n=0) boundary as a continuous limit; the circular orbit itself is not a nondegenerate radial cycle. The collision boundary (L=0) corresponds to (q=0) and is singular.</p>
<p><strong>Angular boundary.</strong> In spherical coordinates, the angular momentum magnitude obeys (L^2=p_\theta^2+p_\phi^2/\sin^2\theta). At fixed orientation set (P_1=p_\theta), (P_2=p_\phi/\sin\theta); then (dp_\theta\,dp_\phi=\sin\theta\,dP_1\,dP_2). The condition TEMPPLACEHOLDER is the disk (P_1^2+P_2^2\le L^2), of area (\pi L^2). Integrating over orientations gives</p>
\[
\Gamma_{\rm ang}(L)=\int_0^{2\pi}d\phi\int_0^\pi\sin\theta\,d\theta\,\pi L^2
=4\pi^2L^2=4\pi^2\mu^2c'^2.
\tag{P15.A6}
\]
<p>This is the cumulative angular phase volume and recovers equation (13); it is not the radial action.</p>
<p><strong>Apply the source’s cell rule.</strong> Substituting (g_n=nh) and (g'_q=(qh)^2) into the two boundaries gives</p>
\[
\frac{\kappa}{c}-\mu c'=\frac{nh}{2\pi},\qquad \mu c'=\frac{qh}{2\pi},\qquad n,q\in\mathbb N_0.
\tag{P15.A7}
\]
<p>These are equations (14)–(15). Adding them yields (\kappa/c=(n+q)h/(2\pi)); comparing with Planck’s (q'=n+q) gives</p>
\[
q'=n+q\ge q,\qquad e^2=1-\frac{q^2}{q'^2}\quad(q'>0).
\tag{P15.A8}
\]
<p>For regular noncollision ellipses, (q&gt;0); positive radial energy requires (n&gt;0). The (n=0) case is the circular boundary and has zero radial kinetic energy. The separate corner (q=q'=0) cannot represent a finite bound orbit and is excluded from the eccentricity ratio.</p>
<p><strong>Physical boundary.</strong> Planck’s later equations (20)–(21) add the hypothesis that emitted energy (h\nu) equals the maximum radial kinetic energy. The classical orbit and equations (12)–(16) do not derive that emission-frequency rule, justify the boundary-cell postulate, or determine transition probabilities. The inspected source and this conditional calculation support only the claims stated here.</p>
</details>'''

# Keep inline symbols readable and replace the single temporary placeholder.
proof = proof.replace("TEMPPLACEHOLDER", "P_1^2+P_2^2\\le L^2")
proof = proof.replace("(n,qinmathbb N_0)", "n and q nonnegative integers")
for expression in (
    "g_n=nh", "g'_q=(qh)^2", "q'=n+q", "a", "c", "c'",
    "0\\lt e\\lt1", "u", "r=a(1-e\\cos u)", "dt/du=(1-e\\cos u)/n_K",
    "n_K=\\sqrt{\\kappa/(\\mu a^3)}", "g=2\\pi J_r", "e\\to0", "J_r\\to0",
    "n=0", "L=0", "q=0", "L^2=p_\\theta^2+p_\\phi^2/\\sin^2\\theta",
    "P_1=p_\\theta", "P_2=p_\\phi/\\sin\\theta",
    "dp_\\theta\\,dp_\\phi=\\sin\\theta\\,dP_1\\,dP_2",
    "\\pi L^2", "P_1^2+P_2^2\\le L^2", "g'_q=(qh)^2", "\\kappa/c=(n+q)h/(2\\pi)",
    "q'=n+q", "q'\\ge q", "e^2=1-q^2/q'^2", "q'>0",
    "q>0", "n>0", "q=q'=0", "h\\nu", "N_0",
):
    proof = proof.replace(f"({expression})", f"<code>{expression}</code>")
text = text.replace(old_emit, old_emit + "\n" + proof)

old_bib = "Equations (12)–(14) remain incompletely transcribed; Planck’s added maximum-radial-kinetic-energy frequency rule is identified as a hypothesis, not derived from the orbit. See the <a href=\"../research/corpus-planck-luna-1915-communications-reconstruction.md\">source/reconstruction note</a>."
new_bib = "Equations (12)–(16) have a bounded conditional reconstruction in the chapter and <a href=\"../research/corpus-planck-luna-1915-academy-12-15-reconstruction.md\">linked derivation note</a>; the radial-action calculation is for regular ellipses and the singular collision boundary remains excluded. Planck’s maximum-radial-kinetic-energy frequency rule is a separate hypothesis, not derived from the orbit. The five-page source has not received a complete diplomatic collation."
if text.count(old_bib) != 1:
    raise SystemExit("Could not find unique Academy bibliography status")
text = text.replace(old_bib, new_bib)

output_bytes = text.encode("utf-8")
nav_after = nav.findall(output_bytes)
if nav_after != nav_before:
    raise SystemExit("Marked chapter-navigation bytes changed")
if "\\\\" in proof:
    raise SystemExit("Unexpected doubled TeX backslash in inserted proof")
chapter.write_bytes(output_bytes)
print(f"snapshot_sha256={source_hash}")
print(f"chapter_sha256={hashlib.sha256(output_bytes).hexdigest().upper()}")
print(f"navigation_blocks_preserved={len(nav_before)}")
