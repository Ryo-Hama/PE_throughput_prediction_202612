from validate import *
import sys
k=int(sys.argv[1]);unit=1000
z=np.rint(np.array([0,.00976268,.0208994,.08670745,.19715456,.40029579,.77929354,1.16213478])*unit).astype(np.int32)
times=[651,691,803,1043,1283,1755,2251,3195]
fn=c.CDLL('./terminal.so').con;fn.argtypes=[c.c_int,P,P,P];fn.restype=None
def mean(s):
 p=inputs('N',s)[0];return sum(int(x)*t for x,t in zip(p,times))
def bracket(x):
 l=F(18);h=F(22)
 for _ in range(28):
  a=(l+h)/2
  if mean(a)>=x*Q:h=a
  else:l=a
 assert mean(l)+31950<x*Q and mean(h)>=x*Q
 return l,h
def cdf(s):
 p=inputs('N',s)[0];v=np.zeros(k*z[-1]+1,np.int64)
 fn(k,p.ctypes.data,z.ctypes.data,v.ctypes.data)
 return np.r_[0,v.cumsum()]
def one(d,e,margin):
 a=bracket((19*e+margin)/20)[1]
 b=bracket((21*d-margin)/20)[0]
 u=cdf(a);v=cdf(b)
 i=np.searchsorted(u+v,v[-1])
 i=min([i,i-1],key=lambda t:max(Q-u[t],Q-v[-1]+v[t]))
 risk=max(Q-u[i],Q-v[-1]+v[i])
 print(k,d,e,a,b,i,risk,100*risk/Q,flush=True)
 return risk,i
if __name__=='__main__':
 margin=F(1,10);d=F(14761,10);bottom=F(14413,10)
 assert 21*d-margin>20*F(mean(F(22))+31950,Q) and 19*bottom+margin<20*F(mean(F(18)),Q)
 step=F(1,10);last=10**9
 while d>bottom:
  a=max(d-step,bottom);r,i=one(a,d,margin)
  if r*20>=Q:
   step/=2
   if step<F(1,1000):break
  else:
   assert i<=last;last=i;d=a;step*=F(3,2)
 if d==bottom:print('done')
