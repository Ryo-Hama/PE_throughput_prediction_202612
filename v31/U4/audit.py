from fractions import Fraction as F
from math import ceil
import csv
for name in ['first','second']:
 A=sorted([list(map(F,l.split())) for l in open(name+'.txt')])
 assert (A[0][0],A[-1][1])==((18,22) if name=='first' else (F(450,121),F(50,9)))
 out=csv.writer(open(name+'.csv','w'));out.writerow(['left','right','left_risk_upper_pct','right_risk_upper_pct','cell_upper_pct'])
 for i,(l,r,u,v,w) in enumerate(A):
  assert l<r and (not i or (l,u)==(A[i-1][1],A[i-1][3]))
  x=12*(1800/l**2-1800/r**2)**2 if name=='first' else 48*((r-l)/l)**2
  assert 0<x<1 and max(u,v)/(1-x)==w<F(4955,100000)
  out.writerow([float(l),float(r),*[ceil(q*10**10)/10**8 for q in [u,v,w]]])
 print(name,len(A),float(max(a[4] for a in A)*100),float(max(max(a[2:4]) for a in A)*100))
