from validate import *
H=c.CDLL('./fixed.so');H.fixed.argtypes=[P,P,c.c_int,P];H.fixed.restype=None
rows=list(csv.DictReader(open('budgets.csv')))
T=[651,691,803,1043,1283,1755,2251,3195]
def mu(g,t):
 p=list(map(int,inputs(g,t)[0]));m=sum(x*y for x,y in zip(p,T))
 return m,m+max(T)*(Q-sum(p))
def run(g,s,items):
 a=np.array(items,dtype=np.int64);r=np.zeros((len(items),2),np.int64)
 H.fixed(inputs(g,s)[0].ctypes.data,a.ctypes.data,len(items),r.ctypes.data)
 return {k:tuple(F(int(t),Q) for t in v) for k,v in zip(items,r)}
with open('check108.csv','w',newline='') as f:
 out=csv.writer(f);out.writerow('g width m k rule upper lower_excluded cells'.split())
 for g in 'UN':
  for w in (2,5,10):
   a,b=side(g,w)
   L,V=zip(mu(g,a),mu(g,b))
   xy=(sum(L)//(2*10**9),-(-sum(V)//(2*10**9)))
   targets=[];trials=[]
   for row in rows:
    if row['law'][0]==g and int(row['halfwidth_pct'])==w:
     for key,pp in [('sample_k',(0,0)),('midpoint_k',xy)]:
      m,k=int(row['m']),int(row[key])
      targets.append((m,k,*pp))
      trials.extend((m,i,*pp) for i in range(int(not pp[0]),k+1))
   left=run(g,a,trials);right=run(g,b,trials)
   failed={t:max(left[t][0],right[t][0]) for t in trials if t not in targets}
   assert min(failed.values())>F(1,20)
   acc={t:[] for t in targets}
   def rec(l,h,A,B,active):
    more=[]
    for t in active:
     m=t[0];low=inputs(g,h)[1][0];high=inputs(g,l)[1][1]
     span=high-low
     if g=='U':span/=low*(1-high)
     u=max(A[t][1],B[t][1]);x=F(m,32)*span**2
     if x<1 and 20*u<=1-x:acc[t].append(u/(1-x))
     else:more.append(t)
    if more:
     s=(l+h)/2;d=run(g,s,more)
     rec(l,s,A,d,more);rec(s,h,d,B,more)
   rec(a,b,left,right,targets)
   for t in targets:
    m,k,x,y=t;bad=[v for (n,i,l,h),v in failed.items() if n==m and x==l]
    out.writerow([g,w,m,k,'fill' if x else 'sample',float(100*max(acc[t])),float(100*min(bad)) if bad else '',len(acc[t])])
   f.flush();print(g,w,len(failed),flush=True)
