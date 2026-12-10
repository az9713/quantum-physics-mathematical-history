from pathlib import Path
import hashlib
p=Path('book/chapters/ch45.html');s=p.read_bytes().decode('utf8');lines=s.splitlines(keepends=True)
indices=[i for i,line in enumerate(lines) if '<li>A. A. Albert, “A Note on the Exceptional Jordan Algebra' in line]
assert len(indices)==1
i=indices[0]
lines[i]='<li>A. A. Albert, “A Note on the Exceptional Jordan Algebra,” <em>Proceedings of the National Academy of Sciences</em> <strong>36</strong>(7) (1950), 372–374, DOI <a href="https://doi.org/10.1073/pnas.36.7.372">10.1073/pnas.36.7.372</a>. Original pages 372–374 inspected; Albert states the broader associative-algebra definition and supplies the Peirce-corner obstruction. The expanded corner map in §45.6 makes the multiplication and injectivity steps explicit.</li>\r\n'
prev=hashlib.sha256(''.join(lines).encode('utf8')).hexdigest();now=hashlib.sha256(p.read_bytes()).hexdigest()
assert prev=='e4c2906828f81bbb4d1a8a815b316831142967b857625486555da02d99fb7fe6'
assert now=='40faea72c6f7a32896f424d4902d3190876203b96d7d1eb6939063d5154e6773'
print('PASS: replacing one bibliography line exactly reconstructs previous reviewed SHA-256',prev,'current',now)
