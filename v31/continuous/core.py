import numpy as np,ctypes as c
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
Q=1<<60;D=10**8;H=10**33
Z=[0,5,19,49,79,138,200,318]
T=[651+8*i for i in Z]
assert T==[651,691,803,1043,1283,1755,2251,3195] and __debug__
def series(x,atan=False):
 # alternating arctan through degree 161 or exp(-x) through degree 80
 a=y=F(1)
 for i in range(1,81):
  a*=(-x*x if atan else -x/i)
  y+=a/(2*i+1) if atan else a
 if atan:
  assert 0<=x<=F(1,2)
  return y*x-a*x**3/163,y*x
 assert 0<=x<=6
 return y-a*x/81,y
A,B=series(F(1,5),True);C,E=series(F(1,239),True)
piL,piU=16*A-4*E,16*B-4*C
def trunc(l,h):
 return F(l*H//1,H),F(-(-h*H//1),H)
@lru_cache(None)
def inputs(g,s):
 if g=='N':
  t=F(1800)/s**2
  f=[trunc(*series(t*d*d/3600)) for d in [0,5,7,9,20,25,40,50,60]]
  p=[(int(Q*(a[0]-b[1])/(1-f[-1][0]))) for a,b in zip(f,f[1:])]
  par=(t,t)
 else:
  # coverage area divided by disk area, inner radius 50 lies in square
  if s>=120:par=(F(25,36),)*2
  else:
   x=F(14400)/s**2-1
   n=isqrt(x.numerator*H**2//x.denominator)
   l,h=F(n,H),F(n+1,H)
   # angle of circular segment atan(sqrt(x))
   al=series(l,True)[0];ah=series(h,True)[1]
   lower=1-4*(ah-l/(1+x))/piL
   upper=1-4*(al-h/(1+x))/piU
   par=trunc(F(25,36)/upper,F(25,36)/lower)
  ds=[0,5,7,9,20,25,40,50]
  p=[int(Q*par[0]*(b*b-a*a)/2500) for a,b in zip(ds,ds[1:])]+[int(Q*(1-par[1]))]
 assert min(p)>0 and 0<=Q-sum(p)<=10
 L=sum(a*b for a,b in zip(T,p))
 return p,par,(F(L,Q),F(L+(Q-sum(p))*max(T),Q))
lib=c.CDLL('./conv.so');lib.gen.argtypes=[c.c_void_p,c.c_int,c.c_void_p];lib.gen.restype=None
def build(g,s,keep):
 p=inputs(g,s)[0]
 P=np.array(p,dtype=np.int64);v={i:np.zeros(i*318+1,dtype=np.int64) for i in keep}
 ptr=np.array([v[i].ctypes.data if i in v else 0 for i in range(max(keep)+1)],dtype=np.uintp)
 lib.gen(P.ctypes.data,max(keep),ptr.ctypes.data)
 return v
def ends(g,w):
 s=20 if g=='N' else 120
 return F(s*(100-w),100),F(s*(100+w),100)
def mid(g,w):
 return tuple((x+y)/2 for x,y in zip(*(inputs(g,s)[2] for s in ends(g,w))))
def bounds(v,m,k,rule):
 a,b=v[k],v[m-k];i=np.flatnonzero(a);s=651*k+8*i
 assert m<=384 and 0<=k<=m
 if rule is None:
  assert k>0
  L=U=m*s;d=k
 else:
  if callable(rule):L,U=rule(s)
  else:
   l,u=rule;L=s*D+int(l*D*(m-k));U=s*D+int(-(-u*D*(m-k)//1))
  d=D
 assert np.all(L<=U) and max(U)<2*10**14
 c=np.r_[0,b.cumsum()];a=a[i].astype(object)
 def mass(lo,hi):
  start=((19*lo-20*d*(s+651*(m-k))+160*d-1)//(160*d)).clip(0,len(b))
  end=(1+(21*hi-20*d*(s+651*(m-k)))//(160*d)).clip(0,len(b))
  return int(a@np.maximum(0,c[end]-c[start]).astype(object))
 return F(int(a.sum())*int(c[-1])-mass(L,U),Q*Q),1-F(mass(U,L),Q*Q)
def factor(g,s,t,m):
 l,u=inputs(g,s)[1],inputs(g,t)[1]
 h=l[1]-u[0] # both natural coordinate t and inner probability decrease with scale
 if g=='N':M=F(1,4)
 else:M=1/min(u[0],1-l[1])**2
 x=m*M*h*h/8
 return 1/(1-x) if x<1 else F(100)
