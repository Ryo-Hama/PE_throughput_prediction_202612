"""Python 3 + numpy. No floating point in certificate computations."""
import numpy as np
from fractions import Fraction as F
from math import factorial
import csv
if not __debug__: raise RuntimeError("Use normal Python without -O")
Q=1<<60
D=[0,5,7,9,20,25,40,50,60]
def band(g):
 if g=='U120':return [int(Q*F(b*b-a*a,3600)) for a,b in zip(D,D[1:])]
 def expneg(d):
  x=F(d*d,800)
  # After degree 59 the magnitudes decrease even at x=4.5
  u=sum((-x)**j/factorial(j) for j in range(61))
  return u-x**60/factorial(60),u
 t=list(map(expneg,D))
 return [int(Q*(a[0]-b[1])/(1-t[-1][0])) for a,b in zip(t,t[1:])]
def laws(z,p,n):
 assert min(p)>=0 and sum(p)<=Q
 a=[Q];yield a
 for m in range(n):
  b=[0]*(len(a)+max(z))
  for j,w in zip(z,p):
   for i,v in enumerate(a):
    b[i+j]+=v*w
  a=[v//Q for v in b];yield a
def times(name):
 R=[54,48,36,24,18,12,9,6]
 def us2(l,r):return 40+8*((l+22+4*r-1)//(4*r))
 if name=='O':return [235+us2(8464,r)+us2(112,max(j for j in (6,12,24) if j<=r)) for r in R],8
 return [235*432+17376*(432//r) for r in R],17376
def bounds(a,b,base,step):
 # observed and residual sums on index grids i and j. largest upper index floor((2*(base+i*step)+21*j*step)/(19*step))
 c=np.cumsum([0]+b,dtype=np.int64)
 assert int(c[-1])==sum(b)<=Q and sum(a)<=Q
 J=np.flatnonzero(b);start=c[J]
 num=2*base+21*step*J
 assert int(num[-1])+2*step*len(a)<2**63
 success=0
 for i,x in enumerate(a):
  if not x:continue
  h=np.minimum(len(b),1+(num+2*i*step)//(19*step))
  success+=x*int((c[h]-start).max())
 return sum(a)*sum(b)-success,Q*Q-success
def main():
 with open('certificate.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow(['model','law','k','lo_numerator','hi_numerator','denominator','lo_percent','hi_percent','decision'])
  for name,g,k in [('B','N20',61),('B','U120',46),('O','N20',51),('O','U120',39)]:
   t,d=times(name);assert all((x-t[0])%d==0 for x in t)
   j=[(x-t[0])//d for x in t]
   keep={k-1,k,128-k,129-k}
   law={m:v for m,v in enumerate(laws(j,band(g),max(keep))) if m in keep}
   for n in [k-1,k]:
    l,u=bounds(law[n],law[128-n],128*t[0],d)
    assert 0<=l<=u<=Q**2
    assert (20*l>Q**2 if n<k else 20*u<=Q**2)
    def fmt(x):return f'{x//10**9}.{x%10**9:09d}'
    row=[name,g,n,l,u,Q**2,fmt(l*10**11//Q**2),fmt(-(-u*10**11//Q**2)),'fail' if n<k else 'pass']
    w.writerow(row);print(*row[:3],*row[6:],flush=True)
if __name__=='__main__':main()
