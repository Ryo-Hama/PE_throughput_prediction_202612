import numpy as np,math,csv,itertools
from scipy.stats import binom
from scipy.special import gammaln
from multiprocessing import Pool
R=np.array([26.1,24.4,20.4,15.3,11.9,8.5,5.8,4.7])
D=np.array([5.,7,9,20,25,40,50,60])
def model(name):
 t=int(name[1:]);a=t/2
 def square(r):
  if r<=a:return math.pi*r*r/t**2
  if r>=math.sqrt(2)*a:return 1.
  return (math.pi*r*r-4*(r*r*math.acos(a/r)-a*math.sqrt(r*r-a*a)))/t**2
 F=-np.expm1(-.5*(D/t)**2) if name[0]=='N' else np.array([square(r) for r in D])
 p=np.diff(F,prepend=0)/F[-1];x=1/R
 mu=p@x
 if name[0]=='T':
  x=x[[0,-1]];v=(mu-x[0])/(x[1]-x[0]);p=np.array([1-v,v])
 return F[-1],x,p,1/mu
def compute(g):
 q,x,w,P=model(g)
 y=(x-x[0])/(x[-1]-x[0])
 S=np.arange(6000,28001)[:,None];z=S*y;err=z-np.rint(z)
 s=int(S[np.argmin(np.ptp(err,axis=1)/S[:,0]),0])
 if len(x)==2:s=1
 h=(x[-1]-x[0])/s
 b=np.rint(s*y).astype(int);e=x-x[0]-h*b
 u=np.ones(1);offset=0;rows=[]
 for n in range(1,201):
  v=np.zeros(len(u)+b[-1])
  for k,a in zip(b,w):v[k:k+len(u)]+=u*a
  j=np.flatnonzero(v>1e-22)
  offset+=j[0];u=v[j[0]:j[-1]+1]
  def tail(limit,shift,upper):
   cut=n*(limit/P-x[0]-shift)/h-offset
   if upper:return u[max(0,math.floor(cut)+1):].sum()
   return u[:max(0,math.ceil(cut))].sum()
  lo=tail(.95,max(e)+1e-14,False)+tail(1.05,min(e)-1e-14,True)
  hi=tail(.95,min(e)-1e-14,False)+tail(1.05,max(e)+1e-14,True)
  k=len(x)
  if n<=14 or k==2:
   c=np.array(list(itertools.combinations(range(n+k-1),k-1)))
   z=np.diff(c,axis=1,prepend=-1,append=n+k-1)-1
   pr=np.exp(gammaln(n+1)-gammaln(z+1).sum(axis=1)+z@np.log(w))
   er=abs(z@(P*x)/n-1)
   assert min(abs(er-.05))>1e-12
   f=pr[er>.05].sum()
   assert lo-1e-10<=f<=hi+1e-10
   lo=hi=f
  rows.append([g,n,lo,hi])
 return rows
if __name__=='__main__':
 with Pool(4) as pool,open('connected.csv','w') as f:
  writer=csv.writer(f);writer.writerow(['model','M','lo','hi'])
  for res in pool.imap(compute,['N10','N15','N20','N30','N40','U90','U120','T90']):
   writer.writerows(res);f.flush()
