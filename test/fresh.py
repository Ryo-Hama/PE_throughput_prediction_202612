from mpmath import iv as t
from pathlib import Path
import subprocess,csv,concurrent.futures as cf
t.dps=42
Z=2**52
M=t.mpf
X=[10/M(k) for k in [261,244,204,153,119,85,58,47]]
def geo(g,s):
 h=M(str(s))/100+1
 a=h*(35 if g=='S' else 60)
 def disk(r):
  if g=='N':return 1-t.exp(-M(r)**2/(800*h*h))
  if a>=r:return t.pi*r*r/(4*a*a)
  if 2*a*a<=r*r:return M(1)
  return t.sqrt(r*r-a*a)/a+(t.pi/4-t.atan2(t.sqrt(r*r-a*a),a))*(r/a)**2
 c=[disk(i) for i in [0,5,7,9,20,25,40,50,60]]
 return c[-1],[(v-u)/c[-1] for u,v in zip(c,c[1:])]
def dot(p,x):return sum(a*b for a,b in zip(p,x))
def mu(g,s):return dot(geo(g,s)[1],X)
G=[[0,7,28,71,120,208,352,458],[0,15,60,152,257,446,754,981],[0,37,148,374,632,1097,1854,2412],[0,82,329,831,1405,2438,4121,5361],[0,280,1123,2837,4796,8322,14067,18300],[0,829,3325,8400,14200,24640,41650,54183],[0,111,445,1124,1900,3297,5573,5573],[0,589,2362,5967,10087,17503,29586,29586],[0,269,1079,2726,4608,7996,13516,17583]]
def run(job):
 g,s,n,k,w=job
 f=Path('records')/('_'.join(map(str,job)))
 if f.exists():return
 p=geo(g,s)[1];target=mu(g,0) if not w else (mu(g,-w)+mu(g,w))/2
 b=G[k];step=(X[6 if g=='S' else 7]-X[0])/b[-1]
 e=[x-X[0]-i*step for i,x in zip(b,X)]
 if g=='S':e[-1]=e[-2]
 avg=dot(p,e);var=dot(p,[(x-avg)**2 for x in e]);lo=min(v.a for v in e);hi=max(v.b for v in e)
 def floor(z):
  v=int(z.a);assert v<=z
  return v
 data=[n]+b+[floor(x*Z) for x in p]
 for m in range(1,n+1):
  l,r=lo,hi
  if k in (4,5):
   rad=t.sqrt(38*var/m)+38*(hi-lo)/(3*m)
   l=max(l,(avg-rad).a);r=min(r,(avg+rad).b)
  L,R,A,B=[m*(target*i/20-X[0]-v)/step for i,v in [(19,r),(21,l),(19,l),(21,r)]]
  data.extend([int(L.a) if int(L.a)==L.a else int(L.a)+1,int(R.b)+1,int(A.b)+1,int(B.a)])
 raw=subprocess.check_output(['./down'],input=' '.join(map(str,data)).encode())
 assert len(raw.splitlines())==n
 f.write_bytes(raw);print(f,flush=True)
if __name__=='__main__':
 Path('records').mkdir(exist_ok=True)
 jobs=[('N',-5,2316,5,0),('U',-10,1120,5,0)]
 nodes={}
 for g,a,b,j,*_ in list(csv.reader(open('design.csv')))[1:]:
  for s in [float(a),float(b)]:
   if g=='U':s=min(0,s)
   nodes[g,s]=max(nodes.get((g,s),512),int(j))
 for (g,s),n in nodes.items():
  if g=='N' and abs(s)>=4.998 or g=='U' and s<=-9.98:jobs.append((g,s,2380 if g=='N' else 1150,4,0))
  jobs.append((g,s,n,0 if n>1100 else 2,0))
  if n>1100:jobs.append((g,s,2400 if g=='N' else 1140,2,0))
  if g=='U' and s>=-5 or g=='N' and abs(s)<=2:jobs.append((g,s,430,3,0))
 for s in [-1,-.9,-.8,-.6,-.4,-.2,0,.2,.4,.6,.8,.9,.95,.975,1]:jobs.append(('S',s,410,6,0))
 jobs.extend([('S',1,169,7,0),('U',0,250,5,0),('U',-1,500,3,0),('U',-2/3,500,3,0),('U',-1/3,500,3,0),('U',0,500,3,0),('N',-10,512,1,0)])
 for g in 'NU':
  for w in (2,5,10):
   for s in ([-w,w] if (g,w)!=('U',10) else list(range(-10,1))+[10]):jobs.append((g,s,512,1,w))
 with cf.ProcessPoolExecutor(5) as pool:list(pool.map(run,jobs))
