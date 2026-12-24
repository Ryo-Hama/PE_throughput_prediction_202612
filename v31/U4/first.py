from speed import *
from multiprocessing import Pool
Y=np.load('rule.npz')['Y']
def pt(s):
 a,b=joint(s,384,109)
 h,i=np.nonzero(a);j=Y[h,i].astype(np.int64)
 u=(1+(2*(651*384+8*i)+168*j)//152).clip(0,len(b)-1)
 assert j.max()<len(b)-1
 risk=1-F(int(a[h,i].astype(object)@(b[u]-b[j]).astype(object)),Q**2)
 print(s,float(risk),flush=True)
 return risk
if __name__=='__main__':
 with Pool(3) as p,open('first.txt','w') as out:
  intervals=[(F(18)+F(i,2),F(18)+F(i+1,2)) for i in range(8)];vals={}
  while intervals:
   pts=sorted(set(sum(([a,b] for a,b in intervals),[]))-vals.keys())
   vals.update(zip(pts,p.map(pt,pts,1)))
   assert max(vals.values())<F(497,10000)
   nxt=[]
   for a,b in intervals:
    v=factor('N',a,b,384)*max(vals[a],vals[b])
    if v<F(4955,100000):print(a,b,vals[a],vals[b],v,file=out,flush=True)
    else:
     mid=(a+b)/2;nxt.extend([(a,mid),(mid,b)])
   intervals=nxt
