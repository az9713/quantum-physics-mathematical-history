import numpy as np,json
out=[]
for n in (2,3,4):
 ts=[]
 for i in range(n):
  for j in range(i+1,n):
   a=np.zeros((n,n),complex);a[i,j]=a[j,i]=.5;ts.append(a)
   b=np.zeros((n,n),complex);b[i,j]=-.5j;b[j,i]=.5j;ts.append(b)
 for k in range(1,n):
  d=np.zeros((n,n),complex);d[np.arange(k),np.arange(k)]=1;d[k,k]=-k;d/=np.sqrt(2*k*(k+1));ts.append(d)
 f=np.array([[[-2j*np.trace((a@b-b@a)@c) for c in ts] for b in ts]for a in ts]).real
 gram=np.array([[np.trace(a@b) for b in ts] for a in ts]);adj=np.einsum('acd,bcd->ab',f,f);cas=sum(t@t for t in ts)
 out.append({'N':n,'number_generators':len(ts),'normalization_error':float(np.max(np.abs(gram-.5*np.eye(n*n-1)))),'adjoint_error':float(np.max(np.abs(adj-n*np.eye(n*n-1)))),'fundamental_casimir_error':float(np.max(np.abs(cas-(n*n-1)/(2*n)*np.eye(n))))})
print(json.dumps(out,indent=2));open('book/reviews/ch62-terra-group-results.json','w').write(json.dumps(out,indent=2))
