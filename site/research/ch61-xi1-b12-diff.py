from pathlib import Path
import difflib
import hashlib

root = Path(__file__).resolve().parents[2]
old_path = root / "book/research/ch61-xi1-b12-predecessor-e639.html"
new_path = root / "book/chapters/ch61.html"
old = old_path.read_bytes()
new = new_path.read_bytes()
old_hash = hashlib.sha256(old).hexdigest()
new_hash = hashlib.sha256(new).hexdigest()
assert old_hash == "e639deb5c5254310ec349ae858ec523b04eebdaaccf6b1cf054f4301f95ff2a3"
assert new_hash == "43814c5ba58e32d3f5eb0f7ed05762e12ea4bf4040936eb465a031dc6193974a"
old_lines = old.decode("utf-8").splitlines(keepends=True)
new_lines = new.decode("utf-8").splitlines(keepends=True)
diff = "".join(difflib.unified_diff(old_lines, new_lines,
    fromfile=f"E639DEB5 {old_hash}", tofile=f"C61-B12 {new_hash}"))
out = root / "book/research/ch61-xi1-b12-integration.diff"
out.write_text(diff, encoding="utf-8", newline="")
print({"predecessor": old_hash, "candidate": new_hash,
       "diff_sha256": hashlib.sha256(out.read_bytes()).hexdigest(),
       "diff_bytes": out.stat().st_size})
