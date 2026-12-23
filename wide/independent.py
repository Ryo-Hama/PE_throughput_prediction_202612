import numpy as np,csv
from scipy.integrate import quad
from scipy.stats import binomtest
rng=np.random.default_rng(20261223)
def law(g,t):
 s=(20 if g=='N' else 120)*(1+t/100)
 def radial(r):
  if g=='N':return r/s**2*np.exp(-.5*(r/s)**2)
  return r/s**2*(2*np.pi if 2*r<=s else 2*np.pi-8*np.arccos(s/(2*r)))
 a=[0,5,7,9,20,25,40,50,60]
 return np.array([quad(radial,i,j,points=[s/2] if i<s/2<j else None,epsabs=1e-13)[0] for i,j in zip(a,a[1:])])
x=1/np.array([26.1,24.4,20.4,15.3,11.9,8.5,5.8,4.7])
with open('independent.csv','w') as f:
 w=csv.writer(f);w.writerow('model shift n capacity trials failures pct low_pct high_pct'.split())
 for g,j,n in [('U',2,244),('U',-5,262),('U',-10,1117),('N',2,406),('N',-5,2314),('N',-10,0)]:
  p=law(g,j);p0=law(g,0);P=p0.sum()/(p0@x)
  for m,c in ([(n,0),(n+1,0)] if n else [])+[(512,512)]:
   prob=np.r_[p,1-p.sum()] if not c else p/p.sum()
   fail=total=0
   for _ in range(40):
    z=rng.multinomial(m,prob,size=50000)[:,:8];a=z.sum(axis=1)
    total+=int((a>0).sum());fail+=int((abs(P*(z@x)-a)>.05*a).sum())
   ci=binomtest(fail,total).proportion_ci(.99)
   w.writerow([g,j,m,c,total,fail,100*fail/total,100*ci.low,100*ci.high]);f.flush()
