from validate import *
from pathlib import Path
import csv
res={}
for line in open('run.log'):
 tag,g,w,m,k,x=line.split();m,w,k=map(int,[m,w,k]);key=(g,w,m,tag)
 assert key not in res
 if tag=='low':
  x=F(int(x),Q);assert 20*x>1
 else:
  a,b=side(g,w);u=F(0)
  for row in open(f'cells/{g}{w}_{m}'):
   l,h,i,j,r=map(F,row.split());assert a==l<h and factor(g,l,h,m)*max(i,j)==r<=F(1,20)
   a=h;u=max(u,r)
  assert a==b and u==F(x)
  x=u
 res[key]=(k,x)
assert len(res)==89
witness=list(open('witness'));assert len(witness)==41
out=csv.writer(open('WLAN_recheck.csv','w',newline=''))
out.writerow(['family','halfwidth_pct','m','lower_k','upper_k','lower_risk_at_lower_k_minus_1_pct','upper_risk_at_upper_k_pct','rule'])
for g,w,m,l,h,_,_,name,_ in list(csv.reader(open('WLAN_bounds.csv')))[1:]:
 m,w,l,h=map(int,[m,w,l,h])
 if m==128:continue
 k,r=res[g,w,m,'high'];assert k==h
 if l:
  j,x=res[g,w,m,'low'];assert j==l-1
 out.writerow([g,w,m,l,h,(x*10**8//1)/10**6 if l else '',-(-r*10**8//1)/10**6,name])
print('matched',len(res))
