import wide as w
import csv
from subprocess import check_output
Q=w.Q
with open('limits.csv','w') as out:
 wr=csv.writer(out);wr.writerow('model width C predictor L R floor lower_L lower_R'.split())
 for g in 'UN':
  for j in [20,50,100]:
   l,u=[w.mean(w.law(g,a)[1]) for a in (-j,j)]
   old=w.mu[g];w.mu[g]=(l+u)/2
   tails=[]
   for a in [-j,j]:
    z=check_output(['./bands'],input=w.prepare(g,a,512,1))
    tails.append([list(map(int,s.split())) for s in z.splitlines()])
   for c in (32,64,128,256,512):
    x=tails[0][c-1][0];y=tails[1][c-1][2]
    wr.writerow([g,j/10,c,float((1/w.mu[g]).mid),100*x/Q,100*y/Q,100*min(x,y)/Q,x,y])
    print(g,j,c,round(100*min(x,y)/Q,5),20*min(x,y)>Q,flush=True)
   w.mu[g]=old
w.mu['U']=sum(w.mean(w.law('U',j)[1]) for j in [-100,100])/2
def tails(a):
 z=check_output(['./bands'],input=w.prepare('U',a,512,1))
 x,u,y,v,s=map(int,z.splitlines()[-1].split())
 return u+Q-s,v+Q-s
nodes=list(range(-100,1,10))+[100]
rows=[tails(j) for j in nodes]
with open('rescue.csv','w') as out:
 wr=csv.writer(out);wr.writerow('left right low high total_pct'.split())
 for a,b,x,y in zip(nodes,nodes[1:],rows,rows[1:]):
  wr.writerow([a/10,b/10,x[0],y[1],100*(x[0]+y[1])/Q])
print(max(100*(x[0]+y[1])/Q for x,y in zip(rows,rows[1:])))
