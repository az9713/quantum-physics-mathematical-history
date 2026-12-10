from pathlib import Path
import re

path = Path(__file__).parents[1] / "chapters" / "ch70-s01.html"
html = path.read_text(encoding="utf-8")
formula_hint = re.compile(r"(?:\\|[=<>]|\^|_|\b(?:alpha|beta|eta|delta|epsilon|mathrm|mathcal|mathrm|sum|prod|dim|ker|im|gh|DDF|BRST)\b)")

def fix_text_node(node: str) -> str:
    out = []
    i = 0
    while i < len(node):
        if node[i] != "(":
            out.append(node[i])
            i += 1
            continue
        start = i
        depth = 0
        j = i
        while j < len(node):
            if node[j] == "(":
                depth += 1
            elif node[j] == ")":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        if j == len(node):
            out.append(node[i])
            i += 1
            continue
        inside = node[start + 1:j]
        previous = node[start - 1] if start else ""
        if formula_hint.search(inside) and previous != "\\":
            out.extend((r"\(", inside, r"\)"))
        else:
            out.append(node[start:j + 1])
        i = j + 1
    return "".join(out)

# Only visible text nodes are changed; tags and their attributes remain byte-stable.
parts = re.split(r"(<[^>]*>)", html)
fixed = "".join(part if part.startswith("<") and part.endswith(">") else fix_text_node(part) for part in parts)
path.write_text(fixed, encoding="utf-8", newline="")
print({"inline_open": fixed.count(r"\("), "inline_close": fixed.count(r"\)"), "display_open": fixed.count(r"\["), "display_close": fixed.count(r"\]")})
