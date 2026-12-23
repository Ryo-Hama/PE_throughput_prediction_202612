from fractions import Fraction as F
from math import comb
import csv
def d(n,q):return 1-(1-q)**n
checks=0
for p in [F(1),F(3,4),F(1,2)]:
 for r in [F(1,4),F(1,2),F(9,10)]:
  q=p*r
  def u(n):return n*q*(1-q)**(n-1)/d(n,q)
  def row(n):return [comb(n,m)*r**m*(1-r)**(n-m)*d(m,p)/d(n,q) for m in range(1,n+1)]
  for L in range(2,15):
   rows=[row(n)+[0]*(L-n) for n in range(1,L+1)]
   assert all(sum(v)==1 for v in rows)
   T=[[sum(b[j:])-sum(a[j:]) for j in range(1,L)] for a,b in zip(rows,rows[1:])]
   assert min(map(min,T))>=0
   assert max(map(sum,T))==max(r+(1-r)*(u(n+1)-u(n)) for n in range(1,L))
   assert max(map(sum,zip(*T)))==1-L*q*(1-r)**(L-1)/d(L,q)
   checks+=1
print('exact kernel tests',checks)
def read(name):return list(csv.DictReader(open(name+'.csv')))
Q=2**60
A=read('limits');B=read('cap');D=read('rescue')
assert len(A)==len(B)==30
n=m=0
for a,b in zip(A,B):
 assert all(a[k]==b[k] for k in ['model','width','C'])
 impossible=20*min(int(a['lower_L']),int(a['lower_R']))>Q
 nominal=bool(b['persistent_upper_pct']) and float(b['persistent_upper_pct'])<5
 assert nominal or F(b['exact_lower'])>F(1,20)
 assert not(impossible and nominal)
 if not (impossible or nominal):assert (a['model'],float(a['width']),int(a['C']))==('U',10,512)
 n+=impossible;m+=nominal
assert (n,m)==(24,5)
assert D[0]['left']=='-10.0' and D[-1]['right']=='10.0' and all(a['right']==b['left'] for a,b in zip(D,D[1:]))
assert all((int(x['low'])+int(x['high']))*100000<1554*Q for x in D)
print('all comparisons passed')
