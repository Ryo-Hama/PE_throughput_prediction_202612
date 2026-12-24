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
C.direct.argtypes=[P,c.c_int,c.c_int,I,I,P,P];C.direct.restype=I
C.converse.argtypes=[P,P,c.c_int,c.c_int,c.c_int,c.c_int];C.converse.restype=I
Y=np.ascontiguousarray(np.load('decision.npz')['Y'],dtype=np.uint16)
U=np.loadtxt('u_rule.txt',dtype=np.int64)
assert Y.shape==(220,23215) and len(U)==53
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
def factor(g,l,h):
 a,b=inputs(g,l)[1];u,v=inputs(g,h)[1]
 # U log odds parameter, derivative bounded by 1/(a*(1-b)) using interval bounds
 width=b-u if g=='N' else (b-u)/(u*(1-b))
 x=4*width**2
 return 1/(1-x) if x<1 else 100
def direct(g,t,k,mode,A=0,B=0):
 return F(C.direct(inputs(g,t)[0].ctypes.data,k,mode,A,B,Y.ctypes.data,U.ctypes.data),Q)
def lower():
 for g,w,k,L,h,bins in [('U',2,38,0,0,0),('U',5,40,48,24,16),('U',10,51,72,36,13),('N',2,56,80,35,9),('N',5,67,80,35,11),('N',10,72,100,41,7)]:
  a,b=side(g,w)
  if (g,w)==('N',10):a=F(37,2)
  r=direct(g,b,k,3) if not L else F(C.converse(inputs(g,a)[0].ctypes.data,inputs(g,b)[0].ctypes.data,k,L,h,bins),Q)
  print(g,w,k,r,float(r*100),flush=True);assert 20*r>1
def upper():
 with open('intervals.csv','w',newline='') as f:
  writer=csv.writer(f);writer.writerow('g w k start end u0 u1 limit'.split())
  for g,w,k,mode,A,B in [('N',2,57,0,107507,9794605500),('N',5,68,0,126934,6141999900),('U',2,39,0,100055,19586839600),('U',5,41,0,102707,18821272000),('U',10,52,2,0,0),('N',10,73,1,0,0)]:
   def val(t):
    r=direct(g,t,k,mode,A,B);assert 20*r<1,(t,float(r));return r
   def work(a,b,x,y):
    r=factor(g,a,b)*max(x,y)
    if 20*r<=1:
     writer.writerow([g,w,k,a,b,x,y,r]);f.flush();return r
    i=(2*a+b)/3;j=(a+2*b)/3;u=val(i);v=val(j)
    return max(work(a,i,x,u),work(i,j,u,v),work(j,b,v,y))
   a,b=side(g,w);print(g,w,k,float(100*work(a,b,val(a),val(b))),flush=True)
if __name__=='__main__':
 import sys
 (lower if sys.argv[1]=='lower' else upper)()
