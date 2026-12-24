from certify import *
with open('allcert.csv','w',newline='') as out:
 w=csv.writer(out);w.writerow('model law m k lower_num upper_num denom lower_pct upper_pct decision'.split())
 for model in 'BO':
  t,d=times(model);z=[(x-t[0])//d for x in t];assert all(t[0]+j*d==x for x,j in zip(t,z))
  for g in ['N20','U120']:
   rows=[(int(r['m']),int(r['optimal_k'])) for r in csv.DictReader(open('observations.csv')) if r['model']==model and r['distribution']==g]
   assert len(rows)==7
   cases=[(m,k,l) for m,k in rows for l in range(max(k-1,0),k+1)]
   keep={i for m,k,l in cases for i in (l,m-l)}
   law={i:v for i,v in enumerate(laws(z,band(g),max(keep))) if i in keep}
   for m,k,l in cases:
    a,b=bounds(law[l],law[m-l],m*t[0],d)
    assert 0<=a<=b<=Q*Q and (a*20>Q*Q if l<k else b*20<=Q*Q)
    w.writerow([model,g,m,l,a,b,Q*Q,a*10**11//(Q*Q)/1e9,-(-b*10**11//(Q*Q))/1e9,'fail' if l<k else 'pass'])
    print(model,g,m,l,flush=True)
