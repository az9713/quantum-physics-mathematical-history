from pathlib import Path
import fitz
from PIL import Image
b=Path(__file__).resolve().parents[1]
def render(k,pages,width):
 d=fitz.open(b/f'sources/primary/ch34_{k}.pdf')
 for i in pages:
  p=d[i-1];p.get_pixmap(matrix=fitz.Matrix(width/p.rect.width,width/p.rect.width),colorspace=fitz.csGRAY).save(b/f'research/ch34-{k}-{i}.png')
for k,pages,w in [('skmit',range(1,6),930),('nobel',[97,98,100],680),('ea85',[1],850),('tal06',[1,2,3],740),('gt',[1,2,3,4,5,6,7],620),('chen',[1,2,3],650),('guerra',[3,4,5,6,7],670),('pan',[1,2],720)]:render(k,pages,w)
