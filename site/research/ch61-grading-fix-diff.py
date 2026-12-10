from pathlib import Path
import difflib
import hashlib

root = Path(__file__).resolve().parents[2]
html = root / "book/chapters/ch61.html"
current = html.read_bytes()
new_hash = hashlib.sha256(current).hexdigest()
assert new_hash == "b3d6f0344d63d002e8454523f1cd158f99ce030c019871ffa42dc457eb6b6c0b"
old_text = current.decode("utf-8").replace(
    "By assumption (iii), \\(\\Delta_n=\\mathcal B_{\\Gamma_0}\\Xi_n\\) for a local ghost-number-zero functional \\(\\Xi_n\\) of cohomological dimension at most four. Its symmetric dimension is therefore also at most four; the ghost-number-one breaking \\(\\Delta_n\\) has symmetric dimension at most five by (61.39).",
    "By assumption (iii), \\(\\Delta_n=\\mathcal B_{\\Gamma_0}\\Xi_n\\) for a local cohomological-dimension-at-most-four functional \\(\\Xi_n\\) (symmetric dimension at most five)."
)
assert old_text != current.decode("utf-8")
predecessor = old_text.encode("utf-8")
old_hash = hashlib.sha256(predecessor).hexdigest()
assert old_hash == "43814c5ba58e32d3f5eb0f7ed05762e12ea4bf4040936eb465a031dc6193974a"
predecessor_path = root / "book/research/ch61-xi1-b12-successor-43814.html"
predecessor_path.write_bytes(predecessor)
diff = "".join(difflib.unified_diff(
    old_text.splitlines(keepends=True), current.decode("utf-8").splitlines(keepends=True),
    fromfile=f"43814C5B {old_hash}", tofile=f"B3D6F034 {new_hash}"))
diff_path = root / "book/research/ch61-grading-fix.diff"
diff_path.write_text(diff, encoding="utf-8", newline="")
print({"predecessor": old_hash, "candidate": new_hash,
       "predecessor_bytes": len(predecessor),
       "diff_sha256": hashlib.sha256(diff_path.read_bytes()).hexdigest(),
       "diff_bytes": diff_path.stat().st_size})
