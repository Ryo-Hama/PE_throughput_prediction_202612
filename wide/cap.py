from verify import *
with open('cap.csv','w') as out:
 w=csv.writer(out);w.writerow('model width C shift lower_pct upper_pct persistent_upper_pct exact_lower exact_upper'.split())
 for g in 'UN':
  for d,j,k in [(20,20,245),(50,-50,263),(100,-100,1118)] if g=='U' else [(20,20,407),(50,-50,2315),(100,-100,0)]:
   if not get(g,j):
    dp((g,j,512,0));get.cache_clear()
   ps=[z for z in grid[g] if abs(z)<=d]
   for c in [32,64,128,256,512]:
    l,u,r,v=get(g,j)[c-1];lo=F(l+r,Q);hi=F(u+v,Q)
    t=''
    if lo<=F(1,20):
     for a in ps:
      if len(get(g,a))<c:dp((g,a,512,0));get.cache_clear()
     def calc(a,b):
      h=series(g,a,b,c)
      return bound(g,b,k,h+[h[-1]]*max(0,k-c),True)
     t=100*float(max(calc(a,b) for a,b in zip(ps,ps[1:])))
    w.writerow([g,d/10,c,j/10,float(lo)*100,float(hi)*100,t,str(lo),str(hi)])
    print(g,d,c,float(lo),float(hi),t,flush=True)
h=[l+r for l,_,r,_ in get('U',-50)[:256]]
assert bound('U',-50,262,h+[h[-1]]*6,False)>F(50258,10**6)
