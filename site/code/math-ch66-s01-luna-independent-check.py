from itertools import permutations
from pathlib import Path
import json,hashlib
from sympy import Matrix,eye

# A,B satisfy ABA=BAB; evaluate the six geometric height-order movies.
A=Matrix([[1,1],[0,1]])
B=Matrix([[1,0],[-1,1]])
assert A*B*A==B*A*B

def movie(order, sequence):
    positions=[0,1,2]
    letters=[]
    for i in sequence:
        left,right=positions[i],positions[i+1]
        # A fixed vertical order makes the crossing sign depend on which point is higher.
        sign=1 if order[left]>order[right] else -1
        letters.append((i,sign))
        positions[i],positions[i+1]=positions[i+1],positions[i]
    return letters

def matrix_word(word):
    result=eye(2)
    for index,sign in word:
        result=result*([A,B][index]**sign)
    return result

rows=[]
for h in permutations(range(3)):
    left=movie(h,(0,1,0))
    right=movie(h,(1,0,1))
    assert matrix_word(left)==matrix_word(right),(h,left,right)
    rows.append({'height_ranks':h,'left':left,'right':right,'matrix_equal':True})

# Directly check inverses and swaps used in the chapter's six-case explanation.
identities=[
    ('inverse',A.inv()*B.inv()*A.inv(),B.inv()*A.inv()*B.inv()),
    ('second',A.inv()*B.inv()*A,B*A.inv()*B.inv()),
    ('third',A*B.inv()*A.inv(),B.inv()*A.inv()*B),
    ('fourth',A.inv()*B*A,B*A*B.inv()),
    ('fifth',A*B*A.inv(),B.inv()*A*B),
    ('base',A*B*A,B*A*B),
]
assert all(left==right for _,left,right in identities)

html=Path('book/chapters/ch66-s01.html').read_bytes()
out={'chapter_sha256':hashlib.sha256(html).hexdigest(),'triple_order_movies':rows,'six_artin_identities':{name:True for name,_,_ in identities},'scope':'Finite exact matrix checks support the direct word derivation; the matrices do not replace the topological proof.'}
Path('book/reviews/math-ch66-s01-luna-independent-check.json').write_text(json.dumps(out,indent=2))
print(json.dumps({'chapter_sha256':out['chapter_sha256'],'height_orders':len(rows),'identities':len(identities),'result':'PASS'},indent=2))
