from validate import *
from collections import defaultdict
read=lambda p:list(csv.DictReader(open(p)))
intervals=defaultdict(list)
for r in read('intervals.csv'):
 g,w,k=r['g'],int(r['w']),int(r['k'])
 a,b,l,h,v=[F(r[x]) for x in ('start','end','u0','u1','limit')]
 assert a<b and v==max(l,h)*factor(g,a,b) and 20*v<=1
 intervals[g,w,k].append((a,b,v))
lower={}
for s in open('lower.txt'):
 g,w,k,r,_=s.split()
 assert 20*F(r)>1
 lower[g,int(w),int(k)+1]=F(r)
assert len(intervals)==6 and set(lower)==set(intervals)
with open('independent.csv','w',newline='') as f:
 out=csv.writer(f);out.writerow('law width k risk_lower_previous_pct risk_upper_current_pct cells'.split())
 for t in sorted(lower):
  seq=sorted(intervals[t]);a,b=side(*t[:2])
  assert seq[0][0]==a and seq[-1][1]==b and all(x[1]==y[0] for x,y in zip(seq,seq[1:]))
  out.writerow([*t,float(lower[t]*100),float(max(v for l,h,v in seq)*100),len(seq)])
rows=read('check108.csv');assert len(rows)==108
assert len({(t['g'],t['width'],t['m'],t['rule']) for t in rows})==108
assert all(float(t['upper'])<=5 and (not t['lower_excluded'] or float(t['lower_excluded'])>5) for t in rows)
print('certified',len(rows),sum(len(s) for s in intervals.values()))
