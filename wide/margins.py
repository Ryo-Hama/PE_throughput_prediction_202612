from wide import *
def stats(g,j):
 l=mean(law(g,-j)[1]);u=mean(law(g,j)[1])
 return max(1-l/mu[g],u/mu[g]-1),(u-l)/(u+l)
for g in 'NU':
 for w in [20,50,100]:print(g,w,[float(x.mid) for x in stats(g,w)])
for k in [0,1]:
 l=0;r=100000
 while r-l>1:
  m=(l+r)//2
  if stats('N',m/1024)[k]<I.mpf(1)/20:l=m
  else:r=m
 assert stats('N',l/1024)[k]<I.mpf(1)/20<stats('N',r/1024)[k]
 print(k,l/10240,r/10240)
