import numpy as np
z=np.array([0,5,19,49,79,138,200,318])
def calc(g,s):
 r=np.array([5,7,9,20,25,40,50,60])/s
 t=np.sqrt(np.maximum(r*r*4-1,0))
 F=1-np.exp(-r*r/2) if g=='N' else np.pi*r*r-4*r*r*np.arctan(t)+t
 p=np.diff(np.r_[0,F/F[-1]])
 return p,651+8*p@z
def laws(g,s,m):
 p,mu=calc(g,s);v=[np.ones(1)]
 for i in range(m):
  a=np.zeros(len(v[-1])+318)
  for j,q in zip(z,p):a[j:j+len(v[-1])]+=q*v[-1]
  v.append(a)
 return v,mu
def risk(v,m,k,mu):
 a=v[k];b=v[m-k];u=np.where(a>0)[0];x=651*k+8*u
 h=651*(m-k);c=np.r_[0,b.cumsum()]
 if mu is None:
  l=((19*m-20*k)*x-20*k*h+160*k-1)//(160*k)
  r=((21*m-20*k)*x-20*k*h)//(160*k)
 else:
  w=x+(m-k)*mu
  l=np.ceil((.95*w-x-h)/8).astype(int);r=np.floor((1.05*w-x-h)/8).astype(int)
 return 100*(1-a[u]@(c[(r+1).clip(0,len(b))]-c[l.clip(0,len(b))]))
