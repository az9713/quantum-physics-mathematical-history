"""Render the authentic CC0 title-page scan; no retouching or reconstruction."""
from pathlib import Path
import fitz,hashlib,json
B=Path(__file__).resolve().parents[1]
master=B/'sources/primary/p00_huygens1690.pdf'
out=B/'sources/images/p00-huygens1690-title.png'
out.parent.mkdir(parents=True,exist_ok=True)
d=fitz.open(master)
page=d[8]  # PDF leaf9, unnumbered original title page
pix=page.get_pixmap(matrix=fitz.Matrix(1.3,1.3))
pix.save(out)
record={
'id':'huygens1690-title','file':out.relative_to(B).as_posix(),
'document':'Christiaan Huygens, Traité de la lumière, Leiden: Pierre vander Aa, 1690, original unnumbered title page',
'collection':'Smithsonian Libraries and Archives; Internet Archive identifier traiteydelalumi00huyg',
'source_page':'https://library.si.edu/digital-library/book/traiteydelalumi00huyg',
'doi':'https://doi.org/10.5479/sil.294285.39088000545160',
'master_url':'https://archive.org/download/traiteydelalumi00huyg/traiteydelalumi00huyg.pdf',
'master_file':master.relative_to(B).as_posix(),'master_pdf_pages':len(d),
'master_sha256':hashlib.sha256(master.read_bytes()).hexdigest(),
'pdf_leaf_one_based':9,'original_pagination':'unnumbered title page',
'reuse':'Smithsonian record explicitly CC0 1.0 and public domain; indexed full record retrieved 2026-12-09; direct URL sometimes rejects requests',
'changes':'Only full-page rasterization at 1.3 PDF scale with PyMuPDF; no cropping, retouching, reconstruction or removal of annotations.',
'visible_text_checked':'TRAITE DE LA LVMIERE; A LEIDE, Chez PIERRE vander Aa; M D C X C. The title page also announces a discourse on gravity.',
'annotation_limit':'Visible handwritten annotation is not attributed or dated.',
'visual_inspection':'Root actually inspected full rendered title-page image research/p00-huygens-page9.png, identical rasterization; candidates PDF7/8 were blank and were not used.',
'size':[pix.width,pix.height],'bytes':out.stat().st_size,
'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),
'independent_review':'pending documentary-image addition review; earlier P00 history pass predates image',
'extraction_tool':'PyMuPDF '+fitz.VersionBind}
(B/'research/p00-huygens-document.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'file':str(out),'size':record['size'],'sha256':record['sha256']}))
