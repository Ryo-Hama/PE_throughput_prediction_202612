from core import *
import csv,multiprocessing as mp
def jobs():
 return [(r['law'],int(r['width']),int(r['m']),int(r['k'])) for r in csv.DictReader(open('certified.csv')) if r['rule']=='midpoint' and r['m']!='128']
def test(g,w,m,k,a,b):
 A,B=ends(g,w)
 if g=='U':B=F(120)
 def rule(x):
  t=x*a+b;return t,t
 cells=[]
 def point(s):
  _,u=bounds(build(g,s,[k,m-k]),m,k,rule)
  if u>=F(1,20):raise ValueError
  return u
 def run(s,t,l,h):
  u=factor(g,s,t,m)*max(l,h)
  if u<=F(1,20):cells.append((s,t,l,h,u));return
  r=(s+t)/2;v=point(r)
  run(s,r,l,v);run(r,t,v,h)
 try:run(A,B,point(A),point(B))
 except ValueError:return
 with open(f'{g}{w}_{m}.csv','w') as f:csv.writer(f).writerows(cells)
 return max(x[-1] for x in cells)
def check(job):
 g,w,m,h=job
 for line in sorted(open('fits'),key=lambda t:int(t.split()[3])):
  G,W,M,k,a,b,_=line.split()
  if (G,int(W),int(M))!=(g,w,m):continue
  u=test(g,w,m,int(k),int(a),int(b))
  if u is not None:
   print(g,w,m,k,a,b,u,flush=True);return
 print(g,w,m,h,'mid',flush=True)
if __name__=='__main__':
 with mp.Pool(4) as pool:pool.map(check,jobs(),1)
