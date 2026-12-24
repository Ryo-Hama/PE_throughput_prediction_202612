import csv,shutil,pathlib,subprocess,sys
from fractions import Fraction as F
from math import ceil
P=pathlib.Path
subprocess.run([sys.executable,'audit.py'],cwd='U4',check=True)
for f in ['first','second','cross']:shutil.copy('U4/'+f+'.csv','analysis/U4_'+f+'.csv')
A=[]
for key in ['first','second']:
 cells=[list(map(F,row.split())) for row in open('U4/'+key+'.txt')]
 m=max(x[-1] for x in cells)
 A.append([key,len(cells),ceil(m*10**8)/10**6,float(5-100*m)])
assert A[0][2]==4.953936 and A[1][2]==4.954802
assert F(open('U4/old.log').read().split()[0])>F(4956378,10**8)
with open('analysis/U4.csv','w') as f:
 c=csv.writer(f);c.writerow(['Implementation','Cells','Risk upper %','Margin pp (approx)']);c.writerows(A)
for file in ['Full54','WLAN_N10','WLAN_multipoint']:
 p=P('analysis/'+file+'.csv');r=list(csv.reader(p.open()))
 if file=='WLAN_multipoint':r[0][-1]='upper_v31_pct'
 for x in r[1:]:
  if file=='Full54' and x[:3]==['N','10','384']:x[6:]=['4.953936','U4/rule.npz','101']
  elif file=='WLAN_N10' and x[0]=='384':x[-2:]=['4.953936','101']
  elif file=='WLAN_multipoint' and x[0]=='384':x[-1]='4.953936'
 csv.writer(p.open('w')).writerows(r)
