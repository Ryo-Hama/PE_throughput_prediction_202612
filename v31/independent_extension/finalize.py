from validate import *
import re
rows=[]
for m,k in [(160,82),(192,88),(256,98),(384,109),(512,119),(768,125),(1024,130),(1536,None)]:
 if m<512:
  s=open('kl'+str(m)).read();assert list(map(int,s.split()[:2]))==[m,k-1]
  x,y=s.split(' pct')[0].split()[-2:];lower=F(x)/Q-F(y);l=k
 else:
  l,lower=max((int(b)+1,F(r)/Q) for a,b,L,i,g,t,r,_ in map(str.split,open('biglog')) if int(a)==m and int(r)*20>Q)
 assert lower>F(1,20)
 if k:
  a=F(18);mx=0;n=0
  for line in open(f'new{m}_{k}'):
   i,j,x,y,h=map(F,line.split());assert i==a<j
   if m<=512:r=factor('N',i,j,m)
   else:r=1/(1-F(m,8)*((j/i)**2-1)**2)
   assert h==max(x,y)*r and 0<h<=F(1,20)
   mx=max(mx,h);n+=1;a=j
  assert a==22 and l<=k
 rows.append([m,l,k or '',l-1,(lower*10**8//1)/10**6,-(-mx*10**8//1)/10**6 if k else '',n if k else ''])
 print(rows[-1])
o=csv.writer(open('WLAN_N10.csv','w',newline=''));o.writerow('connected lower_k upper_k excluded_k lower_risk_pct upper_risk_pct cells'.split());o.writerows(rows)
