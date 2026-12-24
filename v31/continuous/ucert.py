from core import *
from math import comb
import csv
out=csv.writer(open('uniform.csv','w',newline=''))
v=[np.array([Q],dtype=np.int64)]
ds=[0,5,7,9,20,25,40,50]
for n in range(52):
 a=np.zeros(len(v[-1])+200,dtype=np.int64)
 for j,r,t in zip(Z,ds,ds[1:]):
  x=r*r;y=t*t
  a[j:j+len(v[-1])]+=(v[-1].astype(object)*(y-x)//2500).astype(np.int64)
 v.append(a)
R=[int(i) for i in open('u_rule.txt')]
def point(s):
 l,h=inputs('U',s)[1];c=np.r_[0,build('U',s,[76])[76].cumsum()]
 success=F(0)
 for j,y in enumerate(R):
  a=v[52-j];i=np.flatnonzero(a);X=651*52+8*i+2544*j
  B=(X*1000+y)
  start=((19*B-20000*(X+651*76)+159999)//160000).clip(0,len(c)-1)
  end=(1+(21*B-20000*(X+651*76))//160000).clip(0,len(c)-1)
  p=comb(52,j)*l**(52-j)*(1-h)**j
  success+=int(p*Q)*int(a[i].astype(object)@(c[end]-c[start]).astype(object))
 risk=1-success/Q**3
 assert risk<F(1,20),(s,float(risk))
 return risk
def run(a,b,l,h):
 c=factor('U',a,b,128);u=max(l,h)*c
 if u<=F(1,20):
  out.writerow([a,b,l,h,c,u]);return u
 m=(a+b)/2;v=point(m)
 return max(run(a,m,l,v),run(m,b,v,h))
print(float(run(F(108),F(120),point(F(108)),point(F(120)))))
