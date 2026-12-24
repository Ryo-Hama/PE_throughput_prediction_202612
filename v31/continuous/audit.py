from core import *
from collections import defaultdict
from decimal import Decimal
import csv
def read(n):return list(csv.DictReader(open(n+'.csv')))
sets=defaultdict(list)
def record(key,a,b,l,u,c,t):
 a,b,l,u,c,t=map(F,[a,b,l,u,c,t]);assert a<b and max(l,u)*c==t and t<=F(1,20)
 assert factor(key[0],a,b,key[2])==c
 sets[key].append((a,b,t))
def check(key):
 a,b=ends(*key[:2])
 if key[0]=='U':b=F(120)
 seq=sorted(sets[key]);assert seq[0][0]==a and seq[-1][1]==b and all(s[1]==t[0] for s,t in zip(seq,seq[1:]))
 return max(t[2] for t in seq)
ex=defaultdict(set)
for r in read('exclude'):
 g=r['law'];w=int(r['width']);k=int(r['k']);a,b=ends(g,w)
 assert a<=F(r['s'])<=b and F(r['lower'])>F(1,20)
 ex[g,w,int(r['m']),r['rule']].add(k)
for row in list(csv.reader(open('cells.csv')))[1:]:
 g,w,m,r,k,*args=row;record((g,int(w),int(m),r,int(k)),*args)
assert len(sets)==108
for key in list(sets):
 check(key);g,w,m,r,k=key
 assert ex[key[:-1]]==set(range(int(r=='sample'),k))
for row in list(csv.reader(open('affine.csv')))[1:]:
 g,w,k,a,b,*args=row;record((g,int(w),128,int(k)),*args)
for g,f,k in [('U','uniform',52),('N','normal',73)]:
 for row in csv.reader(open(f+'.csv')):record((g,10,128,k),*row)
lower={}
for row in open('lower.log'):
 g,w,k,L,i,step,chunk,x,p=row.split();lower[g,int(w),int(k)+1]=F(int(x),Q)
lower['U',2,39]=next(F(r['lower']) for r in read('oracle') if r['g']=='U' and r['scale']=='120' and r['k']=='38')
assert len(lower)==6
with open('minimax.csv','w',newline='') as f:
 z=csv.writer(f);z.writerow('law width m k lower_previous upper_current lower_pct upper_pct cells'.split())
 for g,w,k in sorted(lower):
  l=lower[g,w,k];key=(g,w,128,k);h=check(key)
  assert h<=F(1,20)<l
  z.writerow([g,w,128,k,l,h,float(100*l),float(100*h),len(sets[key])])
  print(g,w,k,100*float(l),100*float(h),len(sets[key]))
