import json
from pathlib import Path
import fitz
from PIL import Image

root = Path(r"workspace\book\research")
pdf = root / "life-anderson-print-letter.pdf"
doc = fitz.open(pdf)
pages = len(doc)
indices = sorted(set([0, pages // 2, pages - 1]))
records = []
for i in indices:
    page = doc[i]
    pix = page.get_pixmap(matrix=fitz.Matrix(1.3, 1.3), alpha=False)
    out = root / f"life-anderson-print-page-{i+1}.png"
    pix.save(out)
    image = Image.open(out).convert("RGB")
    corners = [image.getpixel((0,0)), image.getpixel((image.width-1,0)),
               image.getpixel((0,image.height-1)), image.getpixel((image.width-1,image.height-1))]
    blocks = [b[:4] for b in page.get_text("blocks") if len(b) >= 5 and str(b[4]).strip()]
    rect = page.rect
    outside = [b for b in blocks if b[0] < 0 or b[1] < 0 or b[2] > rect.width or b[3] > rect.height]
    records.append({"page": i+1, "size_pt":[rect.width,rect.height], "text_blocks":len(blocks),
                    "text_outside_page":len(outside), "corner_rgb":corners,
                    "render":out.name})
print(json.dumps({"pdf_pages":pages,"pdf_bytes":pdf.stat().st_size,"inspected_pages":records},indent=2))
