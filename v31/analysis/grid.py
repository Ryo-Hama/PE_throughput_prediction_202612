import numpy as np
from scipy.optimize import brentq
from scipy.stats import binom,norm
R=np.array([54,48,36,24,18,12,9,6])
d=np.array([5,7,9,20,25,40,50,60])
b=117.5+8688/R
data=20+4*np.ceil((8464+22)/(4*R))
ack=20+4*np.ceil((112+22)/(4*np.where(R>=24,24,np.where(R>=12,12,6))))
alt=117.5+data+ack
import csv,ctypes as c
fn=c.CDLL('./window.so').calc
D=c.c_double;P=c.POINTER(D);I=c.c_int
fn.argtypes=[P,I,P,I,I,I,D,P,P];fn.restype=D
def write(n,rows):
 with open(n+'.csv','w') as f:csv.writer(f).writerows(rows)
pr=[['Model','Law','k','opt_pct','plug_pct','normal_mean_pct','N128_risk_pct','N128_normal_pct']]
comp=[['Model','Law','width_pct','normal_N','certified_N']]
for g,F in [('N20',1-np.exp(-d*d/800)),('U120',np.pi*d*d/14400)]:
 q=F[-1];p=np.diff(np.r_[0,F/q])
 for name,x,base,step in [('B',b,235*432+17376*8,17376),('O',alt,int(2*alt[0]),8)]:
  z=np.rint((x/x[0]-1)*base/step).astype(int);assert np.allclose(x/x[0],1+z*step/base)
  v=[np.array([1.])];f=[]
  for m in range(1,193):
   t=np.zeros(len(v[-1])+max(z))
   for j,w in zip(z,p):t[j:j+len(v[-1])]+=w*v[-1]
   v.append(t);f.append(t[abs((base+np.arange(len(t))*step/m)/(base+step*(p@z))-1)>.05].sum())
  cv=np.sqrt(p@(x-p@x)**2)/(p@x);M=(norm.ppf(.975)*cv/.05)**2
  print(name,g,M,M/2,M/4,flush=True)
  for m in [16,32,64,96,128,160,192]:
   est=max(0,int(np.ceil(m-m*m/M)))
   def calc(k):
    a=v[k];u=v[m-k];out=np.zeros_like(a)
    r=fn(a.ctypes.data_as(P),len(a),u.ctypes.data_as(P),len(u),m*base,step,(m-k)*step*(p@z),c.byref(D()),out.ctypes.data_as(P))
    return r,out
   k=est
   while calc(k)[0]>.05:k+=1
   while k and calc(k-1)[0]<=.05:k-=1
   risk,o=calc(k);idx=np.argsort(o);a=v[k]
   print(m,k,est,round(100*risk,5),round(100*a[o>.05].sum(),4),100*o[idx[np.searchsorted(np.cumsum(a[idx]),[.05,.95])]],flush=True)
