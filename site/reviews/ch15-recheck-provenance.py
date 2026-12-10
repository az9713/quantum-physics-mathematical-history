from pathlib import Path
import hashlib,json,fitz
prefix=Path(__file__).parent
def file(k):return prefix/('ch15-recheck-'+k)
meta=json.loads(file('ia.json').read_text(encoding='utf-8-sig'))
volume=file('zp36.pdf')
article=file('pauli1926-de.pdf')
assert hashlib.sha1(volume.read_bytes()).hexdigest()==meta['sha1']
assert volume.stat().st_size==int(meta['size'])
D=fitz.open(volume);A=fitz.open(article)
assert len(D)==968 and len(A)==28
for i in range(28):
 assert D[i+343].rect==A[i].rect
 assert [D.xref_stream_raw(x[0]) for x in D[i+343].get_images()]==[A.xref_stream_raw(x[0]) for x in A[i].get_images()]
item=meta['name'][:-4]
record={'item':'https://archive.org/details/'+item,'download':'https://archive.org/download/'+item+'/'+meta['name'],'metadata':'https://archive.org/metadata/'+item,'sha1_match':meta['sha1'],'volume_sha256':hashlib.sha256(volume.read_bytes()).hexdigest(),'article_sha256':hashlib.sha256(article.read_bytes()).hexdigest(),'pdf_pages_one_based':[344,371],'printed':[336,363],'issue_contents_printed':'V','issue_contents_pdf_one_based':5,'extract_raw_image_stream_matches':28,'grayscale_render_max_difference_72dpi':1,'pymupdf':fitz.VersionBind,'extraction':'insert_pdf(volume,from_page=343,to_page=370), save(garbage=4,deflate=True)','limits':'Low contrast scan, PDF derivative reports invalid-jp2-headers. All article pages rendered. Local study only, no rights inference.'}
file('provenance.json').write_text(json.dumps(record,indent=2))
print(record)

