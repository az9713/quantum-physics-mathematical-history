from pathlib import Path
import fitz
root=Path(r"workspace\book\research")
for name in ["life-salam-kibble-1998.pdf","life-salam-ictp-2004-interviews.pdf","life-salam-nobel-lecture.pdf","life-weinberg-nobel-lecture.pdf","life-weinberg-1967-cern-copy.pdf","life-weinberg-cerncourier-2017.pdf"]:
 p=root/name
 d=fitz.open(p)
 print("\n",name,"pages",len(d))
 for i,page in enumerate(d):
  text=page.get_text().replace("\n"," ")[:180]
  if any(k in text.lower() for k in ["early years","student at cambridge","founding of the ictp","final years","a model of leptons","nobel lecture","abdus salam","steven weinberg"]):
   print(i+1,repr(text))
