from wide import *
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import binom
def mid(z):return float(z.mid)
def base(g,a,b):
 q=law(g,b)[0];out=[]
 for s,j in [(-1,a),(1,b)]:
  w=law(g,j)[1];z=[s*(iv(v)/mu[g]-1)-I.mpf(1)/20 for v in x]
  if sum(zz*ww for zz,ww in zip(z,w))>0:return None
  y=np.array(list(map(mid,z)));p=np.array(list(map(mid,w)))
  t=round(minimize_scalar(lambda t:p@np.exp(t*y),bounds=(0,5),method='bounded').x,7)
  r=1-q+q*sum(ww*I.exp(strt*I.mpf(str(t))) for ww,strt in zip(w,z))
  assert r.b<1
  out.append((t,r))
 n=1
 def ok(n):return (out[0][1]**n+out[1][1]**n)*20<1-(1-q)**n
 while not ok(n):n*=2
 lo=n//2
 while lo+1<n:
  m=(lo+n)//2
  if ok(m):n=m
  else:lo=m
 return n,out
if __name__=='__main__':
 for g in 'NU':
  for a,b in [(-20,20),(-50,50),(-100,100),(-50,-20),(20,50),(-100,-50),(-20,0),(0,20),(-50,0),(0,50),(-100,0),(0,100)]:
   z=base(g,a,b);print(g,a,b,z[0] if z else '-')
 for job in jobs:
  g,j,n,idx=job;ar=dp(job);v=np.array(ar,dtype=float)/Q
  for p in ([20,50,100] if g=='U' and j==0 else [j]):
   q=mid(law(g,p)[0]);r=np.arange(n+1)
   def solve(t):
    a=1;b=n
    while a+1<b:
     k=(a+b)//2
     if binom.pmf(r[1:k+1],k,q)@t[:k]>.05:a=k
     else:b=k
    return b
   print(g,p,solve(v[:,0]+v[:,2]),solve(np.maximum.accumulate((v[:,1]+v[:,3])[::-1])[::-1]))
