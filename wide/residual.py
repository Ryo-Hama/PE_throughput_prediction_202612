from wide import *
from math import isqrt
def corrected(g,j,n,idx):
 file=Path(f'cache/{g}_{j}_{n}_{idx}_r')
 if file.exists():return
 b=grids[idx];h=(x[-1]-x[0])/b[-1];e=[v-x[0]-h*i for v,i in zip(x,b)]
 w=law(g,j)[1];k=[int((v*Q).a) for v in w];assert all(0<=i and i<=v*Q for i,v in zip(k,w))
 E=sum(a*iv(t) for a,t in zip(w,e))
 a=[n]+b+k
 for m in range(1,n+1):
  rad=iv(max(e)-min(e))*I.sqrt(I.mpf(12)/m)
  for u in [False,True]:
   l=m*(mu[g]*19/20-iv(x[0])-E+(rad if u else -rad))/iv(h)
   r=m*(mu[g]*21/20-iv(x[0])-E+(-rad if u else rad))/iv(h)
   c=int(l.a)+1;d=int(r.a)
   assert c-1<l and c>l and d<r and d+1>r
   a.extend([c,d])
 out=check_output(['./bands'],input=' '.join(map(str,a)).encode())
 assert len(out.splitlines())==n
 file.write_bytes(out);print(file,flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(4) as pool:list(pool.map(lambda t:corrected(*t),[('N',-50,2380,4),('U',-100,1140,4),('U',-99.96875,1140,3)]))
