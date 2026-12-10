import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
labels=['u d s','u d s c','u d s c b','u d s c b t'];charges=[2/3,-1/3,-1/3,2/3,-1/3,2/3];values=[3*sum(q*q for q in charges[:n]) for n in (3,4,5,6)]
f,ax=plt.subplots(figsize=(7,4.0),layout='constrained');ax.bar(labels,values,color='#146aba');ax.set(ylabel='Ideal leading-order R',ylim=(0,5.7));ax.grid(axis='y',alpha=.2)
for i,y in enumerate(values):ax.text(i,y+.08,f'{y:.4g}',ha='center')
f.savefig('book/research/ch59-figure.svg');f.savefig('book/research/ch59-figure.png',dpi=160);print('Nc=3; charges=',charges,'; values=',values)
