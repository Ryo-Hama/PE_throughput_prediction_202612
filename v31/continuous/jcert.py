from joint import *
import csv
Y=np.load('decision.npz')['Y']
out=csv.writer(open('normal.csv','w',newline=''))
def point(s):
 a,c=table(s)
 h,i=np.nonzero(a)
 j=Y[h,i].astype(np.int64);assert min(j)>=0 and max(j)<len(c)-1
 x=651*128+8*i
 end=(1+(2*x+21*8*j)//152).clip(0,len(c)-1)
 u=1-F(int(a[h,i].astype(object)@(c[end]-c[j]).astype(object)),Q**2)
 print(float(s),float(u),flush=True)
 assert u<F(1,20)
 return u
def run(a,b,l,h):
 c=factor('N',a,b,128);u=max(l,h)*c
 if u<=F(1,20):
  out.writerow([a,b,l,h,c,u]);return u
 m=(a+b)/2;v=point(m)
 return max(run(a,m,l,v),run(m,b,v,h))
print(float(run(F(18),F(22),point(F(18)),point(F(22)))))
