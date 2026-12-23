from grid import *
@lru_cache(None)
def weights(g,j,n):
 q=law(g,j)[0];a=int((q*Q).a);c=int(((1-q)*Q).a)
 assert a<=q*Q and c<=(1-q)*Q
 w=list(map(int,check_output(['./weights'],input=f'{n} {a} {c}'.encode()).split()))
 assert len(w)==n+1 and sum(w)<=Q
 return w
def bound(g,j,n,h,upper):
 w=weights(g,j,n);z=sum(a*b for a,b in zip(w[1:],h));assert len(h)>=n
 return F(z+Q*(Q-sum(w)),Q*sum(w[1:])) if upper else F(z,Q*(Q-w[0]))
def run():
 with open('cells.csv','w') as f,open('summary.csv','w') as o:
  wr=csv.writer(f);wr.writerow('model left_pct right_pct J tiltL tiltR n upper exact'.split())
  t=csv.writer(o);t.writerow('model width qmin qmax biasLeft biasRight Chernoff lowerN upperN witnessPct witnessRisk upperRisk exactWitness'.split())
  for g in 'UN':
   ps=grid[g];cells=[]
   for a,b in zip(ps,ps[1:]):
    tail,rates=base(g,a,b);J=tail-1
    h=series(g,a,b,J);n=guess(g,b,h)
    while n<=J and bound(g,b,n,h,True)*20>1:n+=1
    assert n<=J
    v=bound(g,b,n,h,True)
    wr.writerow([g,a/10,b/10,J,*[r[0] for r in rates],n,float(v),str(v)])
    cells.append((a,b,n,h))
   for d in [20,50,100]:
    ql,p=law(g,-d);qr,r=law(g,d)
    l=mean(p)/mu[g]-1;u=mean(r)/mu[g]-1
    pre=[g,d/10,mid(qr),mid(ql),mid(l),mid(u)]
    if base(g,-d,d) is None:
     assert -l>I.mpf(1)/20 or u>I.mpf(1)/20
     t.writerow(pre+['','inf','inf','','','','']);continue
    assert l>-I.mpf(1)/20 and u<I.mpf(1)/20
    sel=[c for c in cells if c[0]>=-d and c[1]<=d]
    assert sel[0][0]==-d and sel[-1][1]==d
    n=max(c[2] for c in sel)
    risk=max(bound(g,b,n,h,True) for a,b,k,h in sel if n<=len(h))
    assert risk*20<=1
    witnesses=[]
    for j in [-d,d]:
     h=[l+r for l,_,r,_ in get(g,j)]
     m=guess(g,j,h)-1
     v=bound(g,j,m,h,False)
     assert v*20>1
     witnesses.append((m,j,v))
    m,j,v=max(witnesses)
    assert n>=m+1
    t.writerow(pre+[base(g,-d,d)[0],m+1,n,j/10,float(v),float(risk),str(v)])
    print(g,d,m+1,n,j,float(v),float(risk),flush=True)
if __name__=='__main__':run()
