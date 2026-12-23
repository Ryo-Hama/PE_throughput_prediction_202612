from count import *
from itertools import product
from scipy.optimize import brentq
from scipy.stats import norm
rng=np.random.default_rng(131223)
with open('dcf.csv','w') as f:
 w=csv.writer(f)
 w.writerow('family m tau collision idle success eta50_pct eta95_pct alpha5_pct medianH medianT failH_pct failT_pct'.split())
 for g,h in [('N',20),('U',120)]:
  q,mu,p=law(g,h)
  for m in (8,16,32,64,128):
   def rhs(t):
    c=1-(1-t)**(m-1)
    return 2/(17+16*c*sum((2*c)**i for i in range(6)))
   t=brentq(lambda t:t-rhs(t),0,1)
   c=1-(1-t)**(m-1);idle=(1-t)**m;su=m*t*(1-t)**(m-1)
   a=rng.multinomial(m,p/q,100000)
   u=np.cumsum(a[:,::-1],axis=1)[:,::-1]
   pc=(1-t)**(u-a)-(1-t)**u-a*t*(1-t)**(m-1)
   assert np.max(abs(pc.sum(1)+idle+su-1))<1e-12 and pc.min()>-1e-13
   H=m/(a@(1/R))
   T=su*12000/(9*idle+su*12000/H+pc@(12000/R))
   eta=H/T-1
   w.writerow([g+str(h),m,t,c,idle,su,*np.percentile(eta,[50,95])*100,100*np.mean(eta>.05),np.median(H),np.median(T),100*np.mean(abs(1/(mu*H)-1)>.05),100*np.mean(abs(1/(mu*T)-1)>.05)])
with open('corners.csv','w') as f:
 w=csv.writer(f);w.writerow(['v'+str(i) for i in range(1,9)]+['refit_pct','frozen_pct','refit_gauss','frozen_gauss'])
 q,m,p=law('N',np.array([19.,20.,21.]))
 for dr in list(product([-.05,.05],repeat=8))+[(0,)*8]:
  x=1/(R+dr);avg=(p@x)/q;sd=np.sqrt(np.sum(p*(x-avg[:,None])**2,axis=1))/q
  val=[(max(abs(avg[[0,2]]/r-1))*100,max((norm.ppf(.975)*sd[[0,2]]/r/(.05-abs(avg[[0,2]]/r-1)))**2)) for r in (avg[1],m[1])]
  w.writerow([*dr,*[z[0] for z in val],*[z[1] for z in val]])
with open('normal.csv','w') as f:
 w=csv.writer(f);w.writerow('law width certified split_tail two_tail'.split())
 for g,h,d,n in [('U',120,0,235),('U',120,1,240),('U',120,2,245),('U',120,5,263),('U',120,10,1118),('N',20,2,407),('N',20,5,2315),('U',70,1,170)]:
  q,m,p=law(g,h*np.linspace(1-d/100,1+d/100,1001))
  s=np.sqrt(np.sum(p*(1/R-m[:,None])**2,axis=1))/q/m[500]
  b=m/m[500]-1
  def risk(n):return np.max(norm.sf((.05-b)*np.sqrt(n)/s)+norm.sf((.05+b)*np.sqrt(n)/s))
  w.writerow([g+str(h),d,n,math.ceil(max((norm.ppf(.975)*s/(.05-abs(b)))**2)),math.ceil(brentq(lambda x:risk(x)-.05,1,100000))])
