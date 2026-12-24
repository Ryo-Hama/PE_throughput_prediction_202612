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
fn.argtypes=[P,I,P,I,I,I,D,P];fn.restype=D
def write(n,rows):
 with open(n+'.csv','w') as f:csv.writer(f).writerows(rows)
pr=[['Model','Law','k','opt_pct','plug_pct','normal_mean_pct','N128_risk_pct','N128_normal_pct']]
comp=[['Model','Law','width_pct','normal_N','certified_N']]
for g,F in [('N20',1-np.exp(-d*d/800)),('U120',np.pi*d*d/14400)]:
 q=F[-1];p=np.diff(np.r_[0,F/q])
 for name,x,base,step in [('B',b,235*432+17376*8,17376),('O',alt,int(2*alt[0]),8)]:
  z=np.rint((x/x[0]-1)*base/step).astype(int);assert np.allclose(x/x[0],1+z*step/base)
  v=[np.array([1.])];f=[]
  for m in range(1,129):
   t=np.zeros(len(v[-1])+max(z))
   for j,w in zip(z,p):t[j:j+len(v[-1])]+=w*v[-1]
   v.append(t);f.append(t[abs((base+np.arange(len(t))*step/m)/(base+step*(p@z))-1)>.05].sum())
  mix=binom.pmf(np.arange(1,129),128,q)@f/(1-(1-q)**128)
  cv=np.sqrt(p@(x-p@x)**2)/(p@x)
  for k in range(129):
   t=D();a=v[k];u=v[128-k]
   opt=fn(a.ctypes.data_as(P),len(a),u.ctypes.data_as(P),len(u),128*base,step,(128-k)*step*(p@z),c.byref(t))
   assert opt<=t.value+1e-10
   pr.append([name,g,k,100*max(0,opt),100*max(0,t.value),200*norm.sf(.05*128/(cv*np.sqrt(128-k))) if k<128 else 0,100*mix,200*norm.sf(.05*np.sqrt(128*q)/cv)])
  a=np.array([r[3:5] for r in pr[-129:]])
  assert max(np.diff(a[:,0]))<1e-9
  print(name,g,np.argmax(a<=5,axis=0),a[::32].round(4),pr[-1][-2:],flush=True)
write('partial',pr)
