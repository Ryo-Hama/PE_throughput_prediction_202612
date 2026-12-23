from fractions import Fraction as F
from subprocess import check_output
from mpmath import iv as I
import csv,os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
I.dps=50
Q=2**60
D=[0,5,7,9,20,25,40,50,60]
x=[F(10,r) for r in [261,244,204,153,119,85,58,47]]
def iv(a):return I.mpf(a.numerator)/a.denominator
def law(g,j):
 s=I.mpf(1000+j)/1000*(20 if g=='N' else 120)
 if g=='N':
  c=[1-I.exp(-d*d/(2*s*s)) for d in D]
  q=c[-1];p=[(b-a)/q for a,b in zip(c,c[1:])]
 else:
  a=s/2;A=3600*I.pi
  if j<0:
   z=I.sqrt(3600-a*a);A-=4*(3600*I.atan2(z,a)-a*z)
  q=A/(s*s);p=[I.pi*(v*v-u*u)/A for u,v in zip(D,D[1:8])]+[(A-2500*I.pi)/A]
 assert len(p)==8 and sum(p).a<=1<=sum(p).b
 return q,p
def mean(p):return sum(iv(t)*w for t,w in zip(x,p))
mu={g:mean(law(g,0)[1]) for g in 'NU'}
grids=[[0,7,28,71,120,208,352,458],[0,15,60,152,257,446,754,981],[0,37,148,374,632,1097,1854,2412],[0,82,329,831,1405,2438,4121,5361],[0,280,1123,2837,4796,8322,14067,18300]]
def prepare(g,j,n,idx):
 b=grids[idx];h=(x[-1]-x[0])/b[-1];e=[v-x[0]-h*i for v,i in zip(x,b)]
 w=law(g,j)[1];k=[int((v*Q).a) for v in w];assert all(0<=i and i<=v*Q for i,v in zip(k,w))
 a=[n]+b+k
 for m in range(1,n+1):
  for u in [False,True]:
   l=m*(mu[g]*19/20-iv(x[0]+(min(e) if u else max(e))))/iv(h)
   r=m*(mu[g]*21/20-iv(x[0]+(max(e) if u else min(e))))/iv(h)
   c=int(l.a)+1;d=int(r.a)
   assert c-1<l and c>l and d<r and d+1>r
   a.extend([c,d])
 return ' '.join(map(str,a)).encode()
def dp(job):
 g,j,n,idx=job
 file=Path(f'cache/{g}_{j}_{n}_{idx}')
 if not file.exists():
  data=prepare(*job)
  out=check_output(['./bands'],input=data);assert len(out.splitlines())==n
  file.write_bytes(out);print(job,flush=True)
 return [[l,u+Q-z,r,v+Q-z] for l,u,r,v,z in [map(int,t.split()) for t in file.read_text().splitlines()]]
os.makedirs('cache',exist_ok=True)
jobs=[('N',-50,5500,1),('N',50,5200,1),('U',-100,2600,2),('N',20,970,3),('N',-20,970,3),('U',0,460,3),('U',-20,460,3),('U',-50,580,3)]
if __name__=='__main__':
 with ThreadPoolExecutor(4) as pool:list(pool.map(dp,jobs))
