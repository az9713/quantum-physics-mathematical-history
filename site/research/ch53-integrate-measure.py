from pathlib import Path
import difflib

p = Path('book/chapters/ch53.html')
old = p.read_text(encoding='utf-8')
new = old.replace('For the unsmeared two-point distribution below, assume the momentum spectral matrix element is a tempered, locally finite complex vector measure away from \\(p=0\\); its disintegration over \\(s=p^2\\) exists', 'For the momentum spectral measure derived below, assume its disintegration over \\(s=p^2\\) exists')
new = new.replace('Exclude exceptional distributions supported only at \\(p=0\\), and assume the indicated spectral and test-function interchanges.', 'Assume the indicated spectral and test-function interchanges.')
new = new.replace('These measure and domain conditions are extra hypotheses, not consequences of formal current conservation alone.', 'The orbit and domain conditions are extra hypotheses, not consequences of formal current conservation alone.')
new = new.replace('This proves the forward support without inserting \\(E(dp)\\) through an unbounded field; the further assumption that the resulting distribution is the specified locally finite vector measure remains in force.', 'This proves forward support without inserting \\(E(dp)\\) through an unbounded field.')
anchor = '<p><strong>Step 2: Lorentz covariance and orbit decomposition.</strong>'
assert old.count(anchor) == 1
insert = Path('book/research/ch53-positive-spectral-measure-insert.html').read_text(encoding='utf-8')
new = new.replace(anchor, insert + '\n' + anchor)
new = new.replace('Here orbit disintegration and its tempered measure class are the stated mathematical input; they exclude derivatives of shell measures and exceptional zero-momentum distributions.', 'Here orbit disintegration and its tempered mass-measure class are the stated mathematical input. The preceding positive-matrix argument excludes derivative distributions and the exceptional vector atom at zero momentum.')
new = new.replace('If \\(A=0\\), both orderings vanish under the no-exceptional-term hypothesis,', 'If \\(A=0\\), both orderings vanish because the exceptional vector atom is absent,')
assert new != old and 'the further assumption that the resulting distribution' not in new
p.write_text(new, encoding='utf-8', newline='')
Path('book/research/ch53-positive-measure-successor.diff').write_text(''.join(difflib.unified_diff(old.splitlines(keepends=True), new.splitlines(keepends=True), fromfile='245536c7', tofile='positive-measure-successor')), encoding='utf-8')
