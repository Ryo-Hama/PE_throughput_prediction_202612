# Cross-check the explicit solution against numerical minimization
# of the maximum over both active sets, on a dense grid of square sides.
import numpy as np,csv
from scipy.special import ndtr
from scipy.optimize import minimize_scalar
import math
from scipy.integrate import quad
rates=np.array([26.1,24.4,20.4,15.3,11.9,8.5,5.8,4.7])
d=[0,5,7,9,20,25,40,50,60]
def stats(g,x):
 a=60*(1+x/100);s=20*(1+x/100)
 def density(r):
  if g=='N':return r/s**2*math.exp(-.5*(r/s)**2)
  return r*(2*math.pi-8*math.acos(min(1,a/r)))/(4*a*a)
 p=np.array([quad(density,i,j,points=[a] if i<a<j else None,epsabs=1e-13)[0] for i,j in zip(d,d[1:])])
 q=p.sum();p/=q;m=p@(1/rates)
 return m,np.sqrt((p@((1/rates-m)**2))/q)
errors=[]
for g,w,*values in list(csv.reader(open('scales.csv')))[1:]:
 w=float(w)
 l,sd=stats(g,-w);u,upper=stats(g,w);p=2/(u+l)
 active=np.linspace(0,w,121) if g=='U' else [w]
 sig=np.array([stats(g,j)[1]*p for j in active])
 for c in np.arange(-80,81)/100:
  def objective(t):return ndtr(max((-c-l*t)/(sd*p),np.max((-c+u*t)/sig)))
  opt=minimize_scalar(objective,method='bounded',bounds=(-25,25),options={'xatol':1e-12})
  target=ndtr(-c/float(values[-1 if c>=0 else -2]))
  errors.append(abs(opt.fun-target))
assert max(errors)<1e-7
print(len(errors),'local optimization checks. Max absolute risk difference',max(errors))
