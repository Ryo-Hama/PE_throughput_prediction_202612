from up import *
import bayes,subprocess,sys
from window import verify
def replay(line):
 g,w,m,k,L,i,step,chunk,A,x,v=line.split()
 bayes.ends=lambda g,w:(F(A),ends(g,w)[1])
 y=bayes.bayes(int(m),g,int(w),int(k),int(L),int(i),int(step),int(chunk))
 assert y==int(x) and 20*y>Q
def upper(row):
 g,w,m,_,k,_,_,name,_=row;w,m,k=map(int,[w,m,k])
 if m==128:return
 if name.startswith('pair'):
  subprocess.run([sys.executable,'tri.py' if m==96 else 'pair.py',str(m),str(k),'check'],check=True)
 elif name.startswith('win'):verify(g,w,m,k)
 elif name.startswith('u'):
  r=subprocess.check_output([sys.executable,'utest.py',str(m),str(k)])
  with open('extraU','ab') as f:f.write(r)
 elif name=='affine':
  a,b=next((int(args[0]),int(args[1])) for G,W,M,K,*args in map(str.split,open('upper')) if (G,int(W),int(M),int(K))==(g,w,m,k))
  assert test(g,w,m,k,a,b)<=F(1,20)
 elif name=='mid':
  for G,W,M,rule,K,s,t,l,h,*_ in list(csv.reader(open('cells.csv')))[1:]:
   if (G,int(W),int(M),rule,int(K))!=(g,w,m,'midpoint',k):continue
   for z,v in [(s,l),(t,h)]:assert bounds(build(g,F(z),[k,m-k]),m,k,mid(g,w))[1]==F(v)
 else:raise ValueError(name)
if __name__=='__main__':
 for name in ('extra','extraU','extraPair'):open(name,'w').close()
 with mp.Pool(3) as pool:
  pool.map(replay,list(open('witness')),1)
  pool.map(upper,list(csv.reader(open('WLAN_bounds.csv')))[1:],1)
 print('Replayed all new decisions')
