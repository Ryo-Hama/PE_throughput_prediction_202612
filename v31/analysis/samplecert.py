from certify import *
from itertools import accumulate
T,h=times('O');z=[(x-T[0])//h for x in T]
assert z==[0,5,19,49,79,138,200,318]
with open('samplecert.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow('law m k lower_num upper_num denom lower_pct upper_pct decision'.split())
 for law in ['N20','U120']:
  V=list(laws(z,band(law),192))
  for m in [64,128,192]:
   for k in range(1,m+1):
    a,b=V[k],V[m-k];c=list(accumulate(b,initial=0))
    success=0;H=(m-k)*651;den=160*k
    for j,p in enumerate(a):
     if not p:continue
     x=k*651+8*j
     lo=((19*m-20*k)*x-20*k*H+den-1)//den
     hi=((21*m-20*k)*x-20*k*H)//den
     if hi>=0 and lo<len(b):success+=p*(c[min(len(b),hi+1)]-c[max(0,lo)])
    l=sum(a)*sum(b)-success;u=Q*Q-success
    assert l*20>Q*Q or u*20<=Q*Q
    w.writerow([law,m,k,l,u,Q*Q,l*10**11//(Q*Q)/1e9,-(-u*10**11//(Q*Q))/1e9,'pass' if u*20<=Q*Q else 'fail'])
    if u*20<=Q*Q:print(law,m,k,flush=True);break
  del V
