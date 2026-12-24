from risk import *
import csv
M=[16,32,64,96,128,160,192,256,384]
out=csv.writer(open('budgets.csv','w',newline=''));out.writerow('law halfwidth_pct m midpoint_k sample_k midpoint_witness_pct sample_witness_pct'.split())
mis=csv.writer(open('mismatch.csv','w',newline=''));mis.writerow('law scale_m k m nominal_fill_risk_pct'.split())
cur=csv.writer(open('grid128.csv','w',newline=''));cur.writerow('law halfwidth_pct scale_m midpoint_k sample_k midpoint_pct sample_pct'.split())
for g,s in [('N',20),('U',120)]:
 for w in [0,2,5,10]:
  a,b=s*(1-w/100),s*(1+w/100);mid=(calc(g,a)[1]+calc(g,b)[1])/2
  S=[b,a]+list(np.linspace(a,b,21)[1:-1]) if w else [s]
  K={m:[0,1] for m in M};W={m:[0,0] for m in M}
  for t in S:
   v,_=laws(g,t,max(M))
   if w==10:
    m,k=(128,52) if g=='N' else (192,0)
    mis.writerow([g+str(s),t,k,m,risk(v,m,k,calc(g,s)[1])])
   for m in M:
    for i,h in enumerate([mid,None]):
     k=K[m][i]
     while (r:=risk(v,m,k,h))>5:
      k+=1;assert k<=m
     K[m][i]=k
   del v
  # Recheck every final candidate at every grid point, since risk need not be monotone.
  for t in S:
   v,_=laws(g,t,max(M))
   for m in M:
    vals=[risk(v,m,K[m][i],h) for i,h in enumerate([mid,None])]
    assert max(vals)<=5,(g,w,t,m,K[m],vals)
    W[m]=np.maximum(W[m],vals)
    if m==128:cur.writerow([g+str(s),w,t,*K[m],*vals])
   del v
  for m in M:out.writerow([g+str(s),w,m,*K[m],*W[m]])
  print(g,w,list(K.values()),flush=True)
