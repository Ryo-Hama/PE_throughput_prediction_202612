from fresh import *
from functools import lru_cache
from fractions import Fraction as F
from decimal import Decimal as D, getcontext,ROUND_FLOOR
from itertools import accumulate
getcontext().prec=48;getcontext().rounding=ROUND_FLOOR
@lru_cache(None)
def load(g,s,w=0):
 if g=='U' and not w:s=min(s,0)
 rows=[]
 for path in Path('records').glob(g+'_*'):
  _,u,n,k,d=path.name.split('_')
  if float(u)!=s or int(d)!=w:continue
  err=27021600 if int(k) in [4,5] else 0
  for i,r in enumerate(path.read_text().splitlines()):
   a,b,c,d=map(int,r.split())
   if i==len(rows):rows.append([0,0,Z,Z])
   v=rows[i];rows[i]=[max(v[0],a-err),max(v[1],b-err),min(v[2],Z-c+err),min(v[3],Z-d+err)]
 assert rows and all(a<=c and b<=d for a,b,c,d in rows),(g,s,w)
 return rows
@lru_cache(None)
def wt(g,s,n):
 q=geo(g,s)[0]
 if q==1:return [0]*n+[Z]
 a=int((Z*q).a);b=int((Z*(1-q)).a)
 assert a<=Z*q and b<=Z*(1-q) and b
 v=D(1);base=D(b)/Z
 for _ in range(n):v*=base
 out=[int(v*Z)]
 for j in range(1,n+1):
  v=v*(n-j+1)*a/j/b;out.append(int(v*Z))
 assert 0<=Z-sum(out)<n*10
 return out
def mix(g,s,n,x,up):
 v=wt(g,s,n);assert len(x)>=n
 z=sum(a*b for a,b in zip(v[1:],x))
 if up:return F(z+Z*(Z-sum(v)),Z*sum(v[1:]))
 return F(z,Z*(Z-v[0]))
def tail(g,a,b,n,l,r):
 q=geo(g,b)[0];u=mu(g,0)
 def mg(s,j,tau):
  p=geo(g,j)[1]
  z=sum(y*t.exp(M(tau)*(s*(x/u-1)-M('.05'))) for y,x in zip(p,X))
  assert z<1
  return (1+q*(z-1))**n
 v=(mg(-1,a,l)+mg(1,b,r))/(1-(1-q)**n)
 assert v<M('.05'),(g,a,b,n,v)
 return F(int((v*Z).b)+1,Z)
def cell(g,a,b,j,k,cap=0):
 z=[min(Z,x[2]+y[3]) for x,y in zip(load(g,a)[:j],load(g,b)[:j])]
 assert len(z)==j,(g,a,b,j,len(z))
 h=list(accumulate(z[::-1],max))[::-1]
 return mix(g,b,k,h+[h[-1]]*max(0,k-j),True)
def witness(g,s,n,c=0):
 z=[a+b for a,b,_,_ in load(g,s)[:c or n]]
 return mix(g,s,n,z+[z[-1]]*max(0,n-len(z)) if c else z,False)
if __name__=='__main__':
 out=csv.writer(open('report.csv','w'));out.writerow('model width cap n lower_pct upper_pct'.split())
 def test(g,w,c,k,l,u):
  print(g,w,c,k,float(l)*100,float(u)*100,l*20>1 and u*20<1,flush=True)
  assert l*20>1 and u*20<1
  out.writerow([g,w,c,k,100*float(l),100*float(u) if k else ''])
 scores=[]
 grid=list(csv.reader(open('design.csv')))[1:]
 for g,w,k,s in [('U',2,245,2),('U',5,263,-5),('U',10,1118,-10),('N',2,407,2),('N',5,2315,-5),('N',10,0,-10)]:
  if k:
   cells=[];prev=-w
   for mod,a,b,j,l,r in grid:
    a,b,j=float(a),float(b),int(j)
    if g!=mod or a< -w or b>w:continue
    assert prev==a;prev=b
    v=tail(g,a,b,max(k,j+1),l,r)
    if j>=k:
     v=max(v,cell(g,a,b,j,k))
     if v*20>=1:print('refine',g,a,b,float(v))
    cells.append((a,b,v))
   assert prev==w
   test(g,w,0,k,witness(g,s,k-1),max(x[2] for x in cells))
  for c in (32,64,128,256,512):
   a,b,*_=load(g,s)[c-1];v=F(a+b,Z)
   if v*20>1:test(g,w,c,0,v,0)
   else:test(g,w,c,k,witness(g,s,k-1,c),max(cell(g,a,b,c,k) for a,b,_ in cells))
  for c in (32,64,128,256,512):
   n=min(load(g,-w,w)[c-1][0],load(g,w,w)[c-1][1])
   scores.append([g,w,c,100*n/Z,20*n>Z])
   print('class',g,w,c,n*100/Z,n*20>Z)
 z=[*range(-10,1),10]
 print('rescue',max((load('U',a,10)[511][2]+load('U',b,10)[511][3])*100/Z for a,b in zip(z,z[1:])))
 for w,k,s,nodes in [(0,235,0,[0,0]),(1,240,1,[-1,-2/3,-1/3,0,1])]:
  tail('U',-w,w,501,'0.40','0.43')
  test('U',w,0,k,witness('U',s,k-1),max(cell('U',a,b,500,k) for a,b in zip(nodes,nodes[1:])))
 z=[-1,-.9,-.8,-.6,-.4,-.2,0,.2,.4,.6,.8,.9,.95,.975,1]
 tail('S',-1,1,411,'.45','.39')
 test('S',1,0,170,witness('S',1,169),max(cell('S',a,b,410,170) for a,b in zip(z,z[1:])))
 assert len(scores)==30 and sum(x[-1] for x in scores)==24
 z=[*range(-10,1),10]
 assert max((load('U',a,10)[511][2]+load('U',b,10)[511][3])*100000 for a,b in zip(z,z[1:]))<1554*Z
 with open('class.csv','w') as f:
  writer=csv.writer(f);writer.writerow(['model','width','cap','lower_pct','excludes']);writer.writerows(scores)
 for i,bracket in enumerate([(6.8640,6.8642),(7.0524,7.0526)]):
  for j,h in enumerate(bracket):
   l,u=mu('N',-h),mu('N',h)
   bias=(u-l)/(u+l) if i else max(1-l/mu('N',0),u/mu('N',0)-1)
   assert (bias>M('.05') if j else bias<M('.05'))
 print('PASS')
