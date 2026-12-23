from analyze import *
from functools import lru_cache
@lru_cache(None)
def get(g,j):
 if g=='U' and j>0:j=0
 files=sorted([y for y in Path('cache').glob(f'{g}_{j}_*') if not y.name.endswith(('_r','_s'))],key=lambda f:int(f.name.split('_')[-1]))
 v=[]
 for file in files:
  row=dp((g,j,*map(int,file.name.split('_')[2:])))
  if not v:v=row
  else:
   for i,z in enumerate(row):
    if i>=len(v):v.append(z)
    else:
     v[i]=[(min if k%2 else max)(v[i][k],z[k]) for k in range(4)]
 for file in Path('cache').glob(f'{g}_{j}_*_[rs]'):
  err=Q//10**10+1 if file.name.endswith('_r') else 6*Q//10**9+1
  assert I.exp(-24 if file.name.endswith('_r') else -19)*Q<err
  for i,line in enumerate(file.read_text().splitlines()):
   l,u,r,w,z=map(int,line.split());row=[l-err,u+Q-z+err,r-err,w+Q-z+err]
   v[i]=[(min if k%2 else max)(v[i][k],row[k]) for k in range(4)]
 assert all(0<=l<=u and 0<=r<=w for l,u,r,w in v)
 return v
def series(g,a,b,J):
 x=get(g,a);y=get(g,b)
 if min(len(x),len(y))<J:raise ValueError((g,a,b,J,len(x),len(y)))
 h=[min(Q,l[1]+r[3]) for l,r in zip(x[:J],y[:J])]
 for m in range(J-2,-1,-1):h[m]=max(h[m],h[m+1])
 return h
def guess(g,j,h):
 q=mid(law(g,j)[0]);v=np.asarray(h,float)/Q;r=np.arange(1,len(h)+1)
 a=0;b=len(h)
 while a+1<b:
  k=(a+b)//2
  if binom.pmf(r[:k],k,q)@v[:k]>.05:a=k
  else:b=k
 return b
def cell(g,a,b):
 J=base(g,a,b)[0]-1
 return guess(g,b,series(g,a,b,J))
if __name__=='__main__':
 for g,grid in [('U',[-100,-75,-50,-20,0,20,50,100]),('N',[-50,-49,-20,0,20,49,50])]:
  for a,b in zip(grid,grid[1:]):
   try: print(g,a,b,cell(g,a,b),'witness',*[guess(g,j,[l+r for l,_,r,_ in get(g,j)]) for j in [a,b]])
   except ValueError as e:print(e)
