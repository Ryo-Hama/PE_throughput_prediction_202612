from core import *
from math import comb
import csv
import sys
m,k=map(int,sys.argv[1:]);f=open(f"u{m}.csv","w");out=csv.writer(f)
v=[np.array([Q],dtype=np.int64)]
ds=[0,5,7,9,20,25,40,50]
for n in range(k):
 a=np.zeros(len(v[-1])+200,dtype=np.int64)
 for j,r,t in zip(Z,ds,ds[1:]):
  x=r*r;y=t*t
  a[j:j+len(v[-1])]+=(v[-1].astype(object)*(y-x)//2500).astype(np.int64)
 v.append(a)
R=[int(i) for i in open(f"u{m}.txt")]
def point(s):
 l,h=inputs('U',s)[1];c=np.r_[0,build('U',s,[(m-k)])[(m-k)].cumsum()]
 success=F(0)
 for j,y in enumerate(R):
  a=v[k-j];i=np.flatnonzero(a);X=651*k+8*i+2544*j
  B=(X*1000+y)
  start=((19*B-20000*(X+651*(m-k))+159999)//160000).clip(0,len(c)-1)
  end=(1+(21*B-20000*(X+651*(m-k)))//160000).clip(0,len(c)-1)
  p=comb(k,j)*l**(k-j)*(1-h)**j
  success+=int(p*Q)*int(a[i].astype(object)@(c[end]-c[start]).astype(object))
 risk=1-success/Q**3
 assert risk<F(1,20),(s,float(risk))
 return risk
def run(a,b,l,h):
 c=factor('U',a,b,m);u=max(l,h)*c
 if u<=F(1,20):
  out.writerow([a,b,l,h,c,u]);return u
 t=(a+b)/2;v=point(t)
 return max(run(a,t,l,v),run(t,b,v,h))
z=run(F(108),F(120),point(F(108)),point(F(120)));print("U",10,m,k,z)
