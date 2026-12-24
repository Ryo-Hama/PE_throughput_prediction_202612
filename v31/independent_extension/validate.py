import ctypes as c, numpy as np, csv
from decimal import Decimal as D,getcontext
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache
getcontext().prec=65
assert __debug__
Q=10**18
C=c.CDLL('./verify.so')
I=c.c_int64;P=c.c_void_p
C.direct.argtypes=[c.c_int,P,c.c_int,c.c_int,I,I,P,P];C.direct.restype=I
C.converse.argtypes=[c.c_int,P,P,c.c_int,c.c_int,c.c_int,c.c_int];C.converse.restype=I
def pi_part(x):
 return sum(F((-1)**j,(2*j+1)*x**(2*j+1)) for j in range(120))
lo=4*(pi_part(2)+pi_part(3));hi=lo+F(1,10**65)
@lru_cache(None)
def inputs(g,s):
 s=F(s)
 if g=='N':
  y=F(1800)/s**2
  surv=[]
  for d in [0,5,7,9,20,25,40,50,60]:
   x=-F(d*d,2)/s**2
   # Decimal division and exp are correctly rounded. Error per survival <1e-60
   surv.append(F((D(x.numerator)/D(x.denominator)).exp()))
  e=F(1,10**60)
  p=[(a-b-2*e)/(1-surv[-1]+e) for a,b in zip(surv,surv[1:])]
  par=y,y
 else:
  x=max(F(0),F(120**2)/s**2-1);assert x<=F(1,4)
  n=isqrt(x.numerator*10**100//x.denominator)
  a=sum((-1)**(j+1)*x**j*F(2*j,2*j+1) for j in range(1,71))
  L=4*F(n,10**50)*a/hi; H=4*F(n+1,10**50)*(a+x**71)/lo
  u,v=par=(F(25,36)/(1-L),F(25,36)/(1-H))
  p=[u*F(j,2500) for j in [25,24,32,319,225,975,900]]+[1-v]
 z=np.array([int(q*Q) for q in p],dtype=np.int64)
 assert 0<=Q-sum(map(int,z))<=9
 return z,par
def side(g,w):return (F(20 if g=='N' else 120)*(1-F(w,100)),F(120) if g=='U' else F(20)*(1+F(w,100)))
def factor(g,l,h,m):
 a,b=inputs(g,l)[1];u,v=inputs(g,h)[1]
 # U log odds parameter, derivative bounded by 1/(a*(1-b)) using interval bounds
 width=b-u if g=='N' else (b-u)/(u*(1-b))
 x=F(m,32)*width**2
 return 1/(1-x) if x<1 else 100
