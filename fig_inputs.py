from thinning import compute,model
from count import law
from scipy.stats import binom
import numpy as np,csv,json
f=np.array([row[2:] for row in compute('N30')]).mean(1)
_,x,w,P=model('N30')
n=np.arange(1,201)
def values(q):
 B=binom.pmf(n[None,:],n[:,None],q)
 B/=B.sum(axis=1)[:,None]
 return 100*(B@f),100*np.sqrt((w@((P*x-1)**2))*(B[-1]@(1/n)))
left=np.column_stack([n]+[values(q)[0] for q in [1,.75,.5]])[:12]
base=np.diff(values(1)[0]).max()
right=[]
for q in [.1,.25,.4,.5,.6,.75,.8,.85,1-np.exp(-2),.9,.95,.98,.99,.995,1.]:
 r,e=values(q);right.append([q,max(0,np.diff(r).max()),base*q,e])
 if q in [.5,1.]:print(q,right[-1],r[-1])
json.dump([left.tolist(),right],open('thin.json','w'))
with open('bias_curve.csv','w') as f:
 w=csv.writer(f);w.writerow('width_pct N20_fixed N20_minimax U120_fixed U120_minimax tolerance'.split())
 for j in range(101):
  row=[j/10]
  for g,s in [('N',20),('U',120)]:
   l,m,u=law(g,s*np.array([1-j/1000,1,1+j/1000]))[1]
   row.extend([100*max(1-l/m,u/m-1),100*(u-l)/(u+l)])
  w.writerow(row+[5])
