from pathlib import Path
import hashlib,json,fitz
root=Path(__file__).resolve().parents[1]
master=root/"sources/primary/davisson_germer1927_ch09.pdf"
doc=fitz.open(master)
page=doc[35]
clip=fitz.Rect(125,511,477,694)
out=root/"figures/ch09-davisson-germer-acknowledgments.png"
pix=page.get_pixmap(matrix=fitz.Matrix(3,3),clip=clip)
pix.save(out)
metadata={"source_file":str(master.relative_to(root)),"source_url":"https://www.if.ufrj.br/~maximo/Lab-1_arquivos/Davisson-Germer_Diffraction-Electrons-1927.pdf",
 "master_sha256":hashlib.sha256(master.read_bytes()).hexdigest(),
 "document_authors":["C. Davisson","L. H. Germer"],"document_title":"Diffraction of Electrons by a Crystal of Nickel",
 "journal":"Physical Review","volume":30,"original_page":740,"issue":"December1927",
 "author_enddate":"27August1927","pdf_page_1based":36,"pdf_crop_points":list(clip),
 "raster_scale":3,"pixels":[pix.width,pix.height],"image_sha256":hashlib.sha256(out.read_bytes()).hexdigest(),
 "adjustments":["rectangularcrop","rasterizationonly"],"rights_basis":"U.S.publicdomain:originalU.S.publication1927",
 "rights_reference":"https://guides.library.cornell.edu/copyright/publicdomain",
 "rights_scope":"UnitedStates;notaworldwidereusedetermination",
 "access_date":"2026-12-08","visual_inspection":"pending"}
(root/"research/ch09-archive-provenance.json").write_text(json.dumps(metadata,indent=2),encoding="utf-8")
print(out)
