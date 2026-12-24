from core import *
import csv,glob
from collections import defaultdict
def read(f):return list(csv.reader(open(f)))
low={};high={}
for f in glob.glob('lower*'):
 for line in open(f):
  g,w,m,k,L,i,step,chunk,A,x,v=line.split()
  w,m,k,x=map(int,[w,m,k,x]);key=(g,w,m)
  assert ends(g,w)[0]<=F(A)<=ends(g,w)[1] and int(i)<=int(L)
  if 20*x>Q and (k+1,F(x,Q))>low.get(key,(-1,0)):
   low[key]=(k+1,F(x,Q),line.strip())
midcells=defaultdict(list)
for g,w,m,rule,k,*v in read('cells.csv')[1:]:
 if rule=='midpoint':midcells[g,int(w),int(m),int(k)].append(v)
def check(g,w,m,k,tag,rows):
 a,b=ends(g,w)
 if g=='U':b=F(120)
 mx=F(0)
 for row in rows:
  l,r,x,y,*rest=map(F,row)
  assert a==l<r and min(x,y)>=0
  val=max(x,y)*factor(g,l,r,m)
  assert val==rest[-1]<=F(1,20)
  mx=max(mx,val);a=r
 assert a==b
 key=g,w,m
 if (k,mx)<high.get(key,(999,1)):high[key]=k,mx,tag,len(rows)
for g,w,m,k,*args in map(str.split,open('upper')):
 w,m,k=map(int,[w,m,k])
 if args[0]=='mid':check(g,w,m,k,'mid',midcells[g,w,m,k])
 else:check(g,w,m,k,'affine',read(f'{g}{w}_{m}.csv'))
for f in glob.glob('extra*'):
 for g,w,m,k,x in map(str.split,open(f)):
  w,m,k=map(int,[w,m,k])
  name={'extraU':f'u{m}','extraPair':f'pair{m}','extra':f'win{g}{w}_{m}_{k}'}[f]
  check(g,w,m,k,name,read(name+'.csv'))
assert len(high)==48
for g,w,m,k,x,y,*_ in read('minimax.csv')[1:]:
 w,m,k=map(int,[w,m,k]);key=g,w,m
 low[key]=k,F(x),'v28'
 high[key]=k,F(y),'v28',''
assert len(high)==54
out=csv.writer(open('WLAN_bounds.csv','w',newline=''))
out.writerow('family halfwidth_pct connected minimum_lower minimum_upper risk_lower_at_lower_minus_one_pct risk_upper_at_upper_pct rule cells'.split())
f=open('witness','w')
for key in sorted(high):
 k,u,tag,n=high[key];l,z,info=low.get(key,(0,None,''))
 assert l<=k and (k==0 or z>F(1,20)) and u<=F(1,20)
 if info and info!='v28':print(info,file=f)
 out.writerow([*key,l,k,'' if not z else (z*10**8//1)/10**6,(-(-u*10**8//1))/10**6,tag,n])
print('exact',sum(low.get(a,[0])[0]==high[a][0] for a in high))
