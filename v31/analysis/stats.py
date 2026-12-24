exec(open('run.py').read().split('fn=c.')[0])
def write(f,rows):
 with open(f+'.csv','w',newline='') as out:csv.writer(out).writerows(rows)
M=[['law','N','MAE_Mbps','MAPE_pct','RMS_pct','risk_pct','no_sample_fixed_m_pct','opt_fixed_m_pct','conditional_m_mean','normal_k_cont','normal_k_ceil']]
A=[['law','sigma_width_pct','b_star_pct','forecast','q']]
for g,F in [('N20',1-np.exp(-d*d/800)),('U120',np.pi*d*d/14400)]:
 q=F[-1];p=np.diff(np.r_[0,F/q]);x=alt;mu=p@x
 cv=np.sqrt(p@(x-mu)**2)/mu;M0=(norm.ppf(.975)*cv/.05)**2
 print(g,mu,cv,M0)
 for width in [0,2,5,10]:
  scales=1+np.array([-width,width])[:,None]/100
  if g=='N20':G=1-np.exp(-d*d/(800*scales**2))
  else:
   r=d/(60*scales);s=np.sqrt(np.maximum(0,r*r-1))
   G=np.pi*r*r/4-(r*r*np.arctan(s)-s)
  l,u=np.diff(G,axis=1,prepend=0)@x/G[:,-1]
  A.append([g,width,100*(u-l)/(u+l),8000/mu,q])
 z=np.rint((alt-x[0])/4).astype(int)
 v=np.array([1.]);vals=[]
 for n in range(1,257):
  t=np.zeros(len(v)+max(z))
  for j,w in zip(z,p):t[j:j+len(v)]+=w*v
  v=t;idx=np.flatnonzero(t>0);prob=t[idx];S=651*n+8*idx
  err=np.abs(S/(2*n*mu)-1)
  cs=np.r_[0,np.cumsum(prob)]
  opt=1-max(cs[1:]-cs[np.searchsorted(21*S,19*S)])
  vals.append([prob@np.abs(8000/mu-16000*n/S),100*(prob@err),10000*(prob@err**2),100*prob[err>.05].sum()])
  w=binom.pmf(np.arange(1,n+1),n,q)/(1-(1-q)**n)
  mae,mape,ms,risk=w@np.array(vals)
  f=max(0,n-n*n/M0)
  M.append([g,n,mae,mape,np.sqrt(ms),risk,vals[-1][-1],100*opt,w@np.arange(1,n+1),f,int(np.ceil(f))])
write('metrics',M);write('scale',A)
