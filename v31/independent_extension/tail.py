from validate import *
def bound(s='18.6894',L=10000,weight=4700):
 p=inputs('N',F(s))[0];q=inputs('N',22)[0]
 times=[651,691,803,1043,1283,1755,2251,3195]
 def mu(v):return sum(int(x)*y for x,y in zip(v,times))
 assert 21*(mu(p)+3195*(Q-sum(map(int,p))))<19*mu(q)
 a=np.zeros(L+1,np.int64);a[weight]=Q
 tr=[]
 for i in range(L+1):
  for x,y in zip(p,q):
   A=i*int(x);B=(L-i)*int(y);j,t=divmod(L*A,A+B)
   for h,v in [(j,(A+B-t)//L),(j+1,t//L)]:
    if v:tr.append((i,h,v))
 for k in range(1,161):
  b=[0]*(L+1)
  for i,j,v in tr:b[j]+=int(a[i])*v
  a=[v//Q for v in b]
  r=sum(v*min(i,L-i) for i,v in enumerate(a))//L
  if k>=140:print(s,L,weight,k,r,100*r/Q,flush=True)
if __name__=='__main__':tail=bound()
