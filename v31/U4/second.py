import numpy as np,ctypes as c
from fractions import Fraction as F
from multiprocessing import Pool
Y=np.ascontiguousarray(np.load('rule.npz')['Y'])
assert Y.shape==(328,34663) and Y.dtype==np.uint16 and Y.max()<275*318
f=c.CDLL('./libsecond.so').alternate;f.argtypes=[c.c_void_p]*3+[c.c_bool];f.restype=None
Q=2**61
def exp(x):
 assert 0<=x<=6
 s=v=F(1)
 for i in range(1,80):
  v*=-x/i;s+=v
 return s,s-v*x/80
def pt(t):
 u=[exp(t*F(i*i,3600)) for i in [0,5,7,9,20,25,40,50,60]]
 a=[int(Q*(x[0]-y[1])/(1-u[-1][0])) for x,y in zip(u,u[1:])]
 assert min(a)>0 and 0<=Q-sum(a)<=8
 ans=(c.c_uint64*2)()
 f((c.c_uint64*8)(*a),Y.ctypes.data,ans,False)
 r=1-F((ans[0]<<64)+ans[1],Q*Q)
 print(t,float(r),flush=True);assert 0<r<F(497,10000)
 return r
if __name__=='__main__':
 with Pool(2) as p,open('second.txt','w') as out:
  T=[F(450,121)+(F(50,9)-F(450,121))*i/16 for i in range(17)]
  parts=list(zip(T,T[1:]));vals={}
  while parts:
   pts=sorted(set(x for part in parts for x in part)-vals.keys())
   vals.update(zip(pts,p.map(pt,pts,1)))
   new=[]
   for l,r in parts:
    x=48*((r-l)/l)**2;assert x<1
    v=max(vals[l],vals[r])/(1-x)
    if v<F(4955,100000):print(l,r,vals[l],vals[r],v,file=out,flush=True)
    else:new.extend([(l,(l+r)/2),((l+r)/2,r)])
   parts=new
