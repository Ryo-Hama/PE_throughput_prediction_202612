from core import *
import csv
out=csv.writer(open('affine.csv','w',newline=''));out.writerow('law width k a b left right risk_L risk_R factor upper'.split())
for row in csv.DictReader(open('candidate.csv')):
 g=row['g'];w=int(row['w']);k=int(row['k'])
 A,B=ends(g,w)
 if g=='U':B=F(120)
 a,b=[F(row[t])*D for t in ['slope','offset']];assert a.denominator==b.denominator==1
 def rule(x):
  t=x*int(a)+int(b);return t,t
 def point(s):
  l,u=bounds(build(g,s,[k,128-k]),128,k,rule)
  assert u<F(1,20),(g,w,s,float(l))
  return u
 def run(s,t,L,U):
  c=factor(g,s,t,128);up=c*max(L,U)
  if up<=F(1,20):
   out.writerow([g,w,k,a/D,b/D,s,t,L,U,c,up]);return up
  r=(s+t)/2;V=point(r)
  return max(run(s,r,L,V),run(r,t,V,U))
 print(g,w,k,float(run(A,B,point(A),point(B))),flush=True)
