import fitz

for short, filename in (("diplon", "ch39-bethe-peierls1935diplon-original.pdf"), ("scatter", "ch39-bethe-peierls1935scattering-original.pdf")):
    document = fitz.open(f"book/research/{filename}")
    for page_index in range(2, len(document)):
        pixmap = document[page_index].get_pixmap(matrix=fitz.Matrix(0.8, 0.8), alpha=False)
        pixmap.save(f"book/research/ch39-{short}-page-{page_index-1}.png")
    print(short, "rendered original pages", len(document)-2)
