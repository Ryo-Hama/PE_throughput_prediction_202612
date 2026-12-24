from first import joint,Y,Q,np,F
import csv
old=np.load('r384_109.npz')['Y']
out=csv.writer(open('cross.csv','w'));out.writerow(['sigma_m','old_lower_pct','old_upper_pct','new_lower_pct','new_upper_pct'])
for s in [18,18.5,18.92,19,19.5,20,20.5,21,21.5,22]:
 a,b=joint(s,384,109);h,i=np.nonzero(a);risk=[s]
 mass=F(int(a.sum())*int(b[-1]),Q**2)
 for t in [old,Y]:
  j=t[h,i].astype(np.int64);u=(1+(2*(651*384+8*i)+168*j)//152).clip(0,len(b)-1)
  success=F(int(a[h,i].astype(object)@(b[u]-b[j]).astype(object)),Q**2)
  risk.extend([int((mass-success)*10**10)/10**8,100-int(success*10**10)/10**8])
 out.writerow(risk)
