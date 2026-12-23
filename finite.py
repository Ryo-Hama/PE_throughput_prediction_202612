import numpy as np, csv, math
from scipy.special import ndtr
from scipy.stats import binomtest
rng=np.random.default_rng(20261224)
rates=np.array([26.1,24.4,20.4,15.3,11.9,8.5,5.8,4.7])
x=1/rates
def law(side):
 a=side/2
 area=math.pi*3600
 if a<60:area-=4*(3600*math.acos(a/60)-a*math.sqrt(3600-a*a))
 masses=np.diff(np.r_[math.pi*np.array([0,5,7,9,20,25,40,50])**2,area])/side**2
 q=masses.sum()
 return np.r_[masses,1-q],masses@x/q
l,u=law(108)[1],law(120)[1]
p=2/(l+u);b=(u-l)/(u+l)
def sd(a):
 w,m=law(a);return p*math.sqrt(w[:8]@((x-m)**2))/sum(w[:8])
with open('finite.csv','w') as f:
 out=csv.writer(f);out.writerow('c N side forecast eps_pct trials failures risk_pct low_pct high_pct local_pct minimax_limit_pct'.split())
 for N in [400,1600,6400,25600,102400]:
  for side in (108,120,132):
   w,m=law(side);fs=[0,0];n=0
   for _ in range(20):
    z=rng.multinomial(N,w,size=25000)[:,:8];a=z.sum(axis=1);v=z@x;n+=int((a>0).sum())
    for idx,c in enumerate([-.23,.23]):
     sl,sh=sd(108),sd(120 if c<0 else 132)
     d=c*(sl-sh)/(u*sl+l*sh);pn=p+d/math.sqrt(N);eps=b+c/math.sqrt(N)
     fs[idx]+=int((np.abs(pn*v-a)>eps*a).sum())
   for idx,c in enumerate([-.23,.23]):
    sl,sh=sd(108),sd(120 if c<0 else 132)
    d=c*(sl-sh)/(u*sl+l*sh);pn=p+d/math.sqrt(N);eps=b+c/math.sqrt(N)
    loc=ndtr((-c+(-l if side==108 else u)*d)/sd(side))
    ci=binomtest(fs[idx],n).proportion_ci(.99)
    out.writerow([c,N,side,pn,eps*100,n,fs[idx],100*fs[idx]/n,100*ci.low,100*ci.high,100*loc,100*ndtr(-c*(u+l)/(u*sl+l*sh))])
