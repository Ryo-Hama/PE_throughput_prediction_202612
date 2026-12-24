from validate import *
import sys
from scipy.optimize import minimize
import time
fast=c.CDLL('./fast.so')
fast.joint.argtypes=[c.c_int,P,P,P,c.c_int];fast.joint.restype=None
fast.opt.argtypes=[c.c_int]*3+[P]*4+[c.c_int]*2+[P]*2;fast.opt.restype=None
def ptr(*a):return [x.ctypes.data for x in a]
z=np.array([0,5,19,49,79,138,200,318])
def dist(p,n):
 v=np.zeros(318*n+2,np.int64);C.sumlaw(c.c_void_p(p.ctypes.data),n,c.c_void_p(v.ctypes.data));return v
def joint(s,m,k):
 p=inputs('N',F(str(s)))[0]
 g=np.array([3,3,2,1,1,0,3,2],np.int32)
 U=np.zeros((3*k+1,k*318+1),np.int64)
 fast.joint(k,*ptr(p,U,g),3)
 return U,dist(p,m-k)
def search(m,k,ss,p0):
 V=[joint(s,m,k) for s in ss]
 H,I=np.nonzero(np.maximum.reduce([a for a,b in V])>1000000)
 X=(651*m+8*I).astype(np.int32)
 A=np.array([a[H,I] for a,b in V])/Q;B=np.array([b for a,b in V])/Q
 Y=np.zeros(len(I),np.int32);r=m-k
 def obj(p):
  R=np.zeros(len(ss));fast.opt(len(I),len(ss),B.shape[1],*ptr(X,A,B,p),int(2.8*r),int(6.3*r),*ptr(Y,R))
  return R@p,R
 res=minimize(obj,np.array(p0),jac=True,method='SLSQP',bounds=[(0,1)]*len(ss),constraints=[dict(type='eq',fun=lambda p:p.sum()-1)],options={'ftol':1e-11,'maxiter':18})
 v,R=obj(res.x)
 print(m,k,ss,res.x,1-R,1-v,flush=True)
 if max(1-R)<.05:
  t=np.zeros_like(V[0][0],dtype=np.uint32);t[H,I]=Y
  np.savez_compressed(f'r{m}_{k}.npz',Y=t)
if __name__=='__main__':
 m,k=map(int,sys.argv[1:])
 if m<=192:search(m,k,[18,19.55,22],[.28,.25,.47])
 else:search(m,k,[18,19.15,20.4,22],[.22,.23,.09,.46])
