"""Paired layout simulation, no cap. All percentages have denominator M>0."""
import csv, math
import numpy as np
from scipy.stats import binomtest
R=np.array([26.1,24.4,20.4,15.3,11.9,8.5,5.8,4.7])
d=np.array([0.,5,7,9,20,25,40,50,60])
def law(g,t):
 t=np.asarray(t)[...,None]
 if g=='N': F=-np.expm1(-d**2/(2*t**2))
 else:
  a=t/2
  z=np.maximum(d,a)
  seg=z*z*np.arccos(a/z)-a*np.sqrt(np.maximum(z*z-a*a,0))
  F=np.where(d>=a*math.sqrt(2),1.,(np.pi*d*d-4*seg)/(t*t))
  F=np.where(d<=a,np.pi*d*d/(t*t),F)
 P=np.maximum(0,np.diff(F,axis=-1))
 return F[...,8],np.sum(P/R,axis=-1)/F[...,8],P
def run():
 rng=np.random.default_rng(20261223)
 with open('count.csv','w') as f:
  w=csv.writer(f);w.writerow('family nominal halfwidth_pct true_scale N q trials positive blind_fail count_fail blind_pct count_pct gain_pp paired_se_pp blind_lo blind_hi count_lo count_hi'.split())
  for g,h,width in [('N',20,5),('N',20,10),('U',120,10),('U',70,1)]:
   lo,hi=h*(1-width/100),h*(1+width/100)
   blind=2/(law(g,lo)[1]+law(g,hi)[1])
   a,b=law(g,hi)[0],law(g,lo)[0]
   for n in (32,128,512,2315):
    grid=np.linspace(lo,hi,10001)
    q=law(g,grid)[0]
    if a==b: adapt=np.full(n+1,blind)
    else:
     estimates=np.interp(np.clip(np.arange(n+1)/n,a,b),q[::-1],grid[::-1])
     adapt=1/law(g,estimates)[1]
    for t in (lo,h,hi):
     q,mu,p=law(g,t); probs=np.r_[p,1-q]
     m0=x=y=dis=0
     for _ in range(10):
      z=rng.multinomial(n,probs,20000)[:,:8];m=z.sum(1)
      v=z@(1/R)
      A=(m>0)&(abs(blind*v-m)>.05*m)
      B=(m>0)&(abs(adapt[m]*v-m)>.05*m)
      m0+=int((m>0).sum());x+=int(A.sum());y+=int(B.sum());dis+=int((A!=B).sum())
     ci=[100*r for k in [x,y] for r in binomtest(k,m0).proportion_ci(.95)]
     w.writerow([g+str(h),h,width,t,n,q,200000,m0,x,y,100*x/m0,100*y/m0,100*(x-y)/m0,100*math.sqrt((dis-(x-y)**2/m0)/(m0*(m0-1))),*ci])
     f.flush()
if __name__=='__main__':run()
