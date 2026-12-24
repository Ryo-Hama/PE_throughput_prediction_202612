from core import *
import csv
rows=list(csv.DictReader(open('budgets.csv')))
summary=csv.writer(open('certified.csv','w',newline=''));summary.writerow('law width m rule k worst_upper_pct closest_excluded_lower_pct cells'.split())
cells=csv.writer(open('cells.csv','w',newline=''));cells.writerow('law width m rule k s_left s_right left_upper right_upper factor upper'.split())
fail=csv.writer(open('exclude.csv','w',newline=''));fail.writerow('law width m rule k s lower'.split())
for g in 'UN':
 for w in [2,5,10]:
  A,B=ends(g,w)
  if g=='U':B=F(120)
  R={}
  for r in rows:
   if r['law'][0]==g and int(r['halfwidth_pct'])==w:
    for name in ['midpoint','sample']:
     m=int(r['m']);k=int(r[name+'_k']);R[m,name,k]=mid(g,w) if name=='midpoint' else None
  misses={key:{i for i in range(int(key[1]=='sample'),key[2])} for key in R}
  bad={key:[] for key in R};good={key:[] for key in R}
  def point(s,keys,exclude=False):
   keep=set()
   for key in keys:
    m,_,k=key;keep.update([k,m-k])
    if exclude:
     for i in misses[key]:keep.update([i,m-i])
   v=build(g,s,keep)
   d={}
   for key in keys:
    m,name,k=key
    if exclude:
     for i in list(misses[key]):
      l,_=bounds(v,m,i,R[key])
      if l>F(1,20):
       fail.writerow([g,w,m,name,i,s,l]);bad[key].append(l);misses[key].remove(i)
    l,u=bounds(v,m,k,R[key])
    assert u<F(1,20),(g,w,s,key,float(l))
    d[key]=u
   return d
  b=point(B,R,True);a=point(A,R,True)
  assert not any(misses.values()),misses
  def cover(s,t,L,U,keys,depth):
   assert depth<25
   rest=[]
   for key in keys:
    m,name,k=key;c=factor(g,s,t,m);up=c*max(L[key],U[key])
    if up<=F(1,20):
     cells.writerow([g,w,m,name,k,s,t,L[key],U[key],c,up]);good[key].append(up)
    else:rest.append(key)
   if rest:
    r=(s+t)/2;V=point(r,rest)
    cover(s,r,L,V,rest,depth+1);cover(r,t,V,U,rest,depth+1)
  cover(A,B,a,b,R,0)
  for key in R:
   summary.writerow([g,w,*key,float(max(good[key])*100),float(min(bad[key])*100) if bad[key] else '',len(good[key])])
  print(g,w,sum(map(len,good.values())),flush=True)
