from validate import *
import multiprocessing as mp
def low(line):
 g,w,m,k,L,i,step,chunk,A,*_=line.split()
 w,m,k,L,i,chunk=map(int,[w,m,k,L,i,chunk]);B=side(g,w)[1]
 a,b=inputs(g,F(A))[0],inputs(g,B)[0]
 assert int(step)==1 and side(g,w)[0]<=F(A)<=B
 r=C.converse(m,a.ctypes.data,b.ctypes.data,k,L,i,chunk)
 print('low',g,w,m,k,r,flush=True);assert r*20>Q
def high(row):
 g,w,m,_,k,_,_,name,_=row
 w,m,k=map(int,[w,m,k])
 if m==128:return
 a,b=side(g,w);A=B=0;Y=U=np.zeros(1,np.int64)
 if name=='mid':
  mode=5;A=10**8
  s=sum(sum(int(i)*t for i,t in zip(inputs(g,z)[0],[651,691,803,1043,1283,1755,2251,3195])) for z in [a,b])
  B=(s*(m-k)*A+Q)//(2*Q)
 elif name=='affine':
  mode=0;A,B=next((int(t[0]),int(t[1])) for G,W,M,K,*t in map(str.split,open('upper')) if (G,int(W),int(M),int(K))==(g,w,m,k))
 elif name.startswith('win'):mode=4;Y=np.load(name+'.npy');assert Y.max()<65536 and Y.min()>=0
 elif name.startswith('pair'):mode=1;Y=np.load(name+'.npz')['Y'];assert Y.shape==(3*k+1,k*318+1)
 else:mode=2;U=np.loadtxt(name+'.txt',dtype=np.int64);assert len(U)==k+1
 Y=np.ascontiguousarray(Y,dtype=np.uint16)
 def point(t):
  p=inputs(g,t)[0];r=C.direct(m,p.ctypes.data,k,mode,A,B,Y.ctypes.data,U.ctypes.data)
  assert 0<=r<Q//20,(row,t,r)
  return F(r,Q)
 with open(f'cells/{g}{w}_{m}','w') as f:
  def rec(a,b,x,y):
   u=max(x,y)*factor(g,a,b,m)
   if 20*u<=1:
    print(a,b,x,y,u,file=f);return u
   i=(2*a+b)/3;j=(a+2*b)/3;v=point(i);z=point(j)
   return max(rec(a,i,x,v),rec(i,j,v,z),rec(j,b,z,y))
  print('high',g,w,m,k,rec(a,b,point(a),point(b)),flush=True)
if __name__=='__main__':
 with mp.Pool(5) as pool:
  pool.map_async(low,list(open('witness'))).get()
  pool.map(high,sorted(list(csv.reader(open('WLAN_bounds.csv')))[1:],key=lambda r:0 if r[7].startswith('pair') else 1),1)
