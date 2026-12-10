from pathlib import Path
from PIL import Image, ImageDraw
import fitz

document = fitz.open("book/research/ch39-chadwick1932long.pdf")
pages = []
for index in range(2, len(document)):
    image_path = Path(f"book/research/ch39-chadwick-page-{index-1}.png")
    document[index].get_pixmap(matrix=fitz.Matrix(1.0, 1.0), alpha=False).save(image_path)
    pages.append(image_path)
for sheet_index, start in enumerate(range(0, len(pages), 8), 1):
    sheet = Image.new("RGB", (4*220, 2*310), (240, 240, 240))
    draw = ImageDraw.Draw(sheet)
    for j, path in enumerate(pages[start:start+8]):
        im = Image.open(path).convert("RGB")
        im.thumbnail((205, 278))
        x, y = (j % 4)*220 + 7, (j // 4)*310 + 24
        sheet.paste(im, (x, y))
        draw.text((x, y-16), f"Scan {start+j+1}", fill=(0, 0, 0))
    sheet.save(f"book/research/ch39-chadwick-contact-{sheet_index}.png")
print(f"Rendered {len(pages)} article scans into {sheet_index} contact sheets")
