from verify import *
from fractions import Fraction
rows=list(csv.DictReader(open('cells.csv')))
with open('at_threshold.csv','w') as out:
 w=csv.writer(out);w.writerow('model width n a b mode bound exact_upper'.split())
 for t in csv.DictReader(open('summary.csv')):
  g=t['model'];d=int(float(t['width']))
  if t['upperN']=='inf':continue
  n=int(t['upperN']);assert n==int(t['lowerN']) and F(t['exactWitness'])>F(1,20)
  high=[];prev=-d
  for r in rows:
   a0,b0=map(float,[r['left_pct'],r['right_pct']])
   if r['model']!=g or a0 < -d or b0>d:continue
   assert a0==prev; prev=b0
   def to_unit(v):
    v=round(v*10*1024)/1024
    return int(v) if v==int(v) else v
   a,b=map(to_unit,[a0,b0]);J=int(r['J']);assert int(r['n'])<=n
   if J>=n:
    h=series(g,a,b,J);z=bound(g,b,n,h,True);mode='finite'
   else:
    q=law(g,b)[0];L=base(g,a,b)[1]
    risk=sum(t[1]**n for t in L)/(1-(1-q)**n)
    z=F(int((risk*Q).b)+1,Q);mode='exponential'
   assert z*20<1
   high.append(z);w.writerow([g,d,n,a0,b0,mode,float(z),str(z)])
  assert prev==d
  print(g,d,n,len(high),float(max(high)),flush=True)
