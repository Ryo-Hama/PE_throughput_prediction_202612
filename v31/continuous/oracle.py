from core import *
from certify import bounds as oracle
import csv
out=csv.writer(open('oracle.csv','w',newline=''));out.writerow('g scale k lower upper'.split())
for g,scales in [('U',[F(120),F(108),F(114),F(588,5)]),('N',[F(20),F(102,5),F(98,5),F(19),F(21),F(18),F(22)])]:
 for s in scales:
  v=build(g,s,range(129))
  p=np.array(inputs(g,s)[0],float)/Q;mu=p@T
  k=int(128-128**2/(1.96*np.sqrt(p@(np.array(T)-mu)**2)/(.05*mu))**2)
  k=max(k-2,0)
  while True:
   l,u=oracle(v[k].tolist(),v[128-k].tolist(),651*128,8)
   assert l*20>Q*Q or u*20<=Q*Q
   out.writerow([g,s,k,F(l,Q*Q),F(u,Q*Q)])
   if u*20<=Q*Q:print(g,s,k,flush=True);break
   k+=1
