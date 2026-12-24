exec(open('run.py').read().split('fn=c.')[0])
rng=np.random.default_rng(270128)
rows=[['law','k','replicates','serial_vs_DCF_pct','plug_pct','expected_time_pct','plug_SE_pp','expected_SE_pp']]
for g,F,old in [('N20',1-np.exp(-d*d/800),[32.9117,124.9]),('U120',np.pi*d*d/14400,[31.5,119.3])]:
 p=np.diff(np.r_[0,F/F[-1]])
 for m,o in [(128,None)]:
  def eq(t):
   c=1-(1-t)**(m-1)
   return t-2/(17+16*c*sum((2*c)**i for i in range(6)))
  t=brentq(eq,0,1); idle=(1-t)**m;su=m*t*(1-t)**(m-1)
  power=(1-t)**np.arange(129)
  def T(a):
   u=np.cumsum(a[:,::-1],axis=1)[:,::-1]
   pc=(power[u-a]-power[u] if a.dtype.kind=="i" else (1-t)**(u-a)-(1-t)**u)-a*t*(1-t)**(m-1)
   return su*8000/(9*idle+su*(a@(data+ack+50)/m)+pc@(data+50))
  for k in [0,32,51 if g=="N20" else 39,64,96]:
   N=8000000
   cnt=np.zeros(3,dtype=np.int64)
   r=np.cumsum(p[::-1])[::-1]
   for j in range(80):
    a=rng.multinomial(k,p,100000);b=rng.multinomial(m-k,p,100000)
    u=np.cumsum(a[:,::-1],axis=1)[:,::-1]
    def pred(l,h):
     pc=power[u-a]*l-power[u]*h-(a+(m-k)*p)*t*(1-t)**(m-1)
     assert np.allclose(pc.sum(1)+su+idle,1)
     return su*8000/(9*idle+su*((a+(m-k)*p)@(data+ack+50)/m)+pc@(data+50))
    truth=T(a+b)
    plug=pred((1-t)**((m-k)*(r-p)),(1-t)**((m-k)*r))
    exp=pred((1-t*(r-p))**(m-k),(1-t*r)**(m-k))
    if not j:assert np.allclose(plug,T(a+(m-k)*p))
    cnt+=[np.count_nonzero(abs(h/truth-1)>.05) for h in (8000/(p@alt),plug,exp)]
   rows.append([g,k,N,*list(100*cnt/N),*list(100*np.sqrt((cnt[1:]/N)*(1-cnt[1:]/N)/N))])
   print(rows[-1],flush=True)
  rows.append([g,128,0,"",0,0,0,0])
with open('dcf.csv','w') as file:csv.writer(file).writerows(rows)
