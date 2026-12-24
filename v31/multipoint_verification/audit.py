from fractions import Fraction as F
from pathlib import Path
import csv,math
rows=list(csv.DictReader(open('previous.csv')))
with open('WLAN_multipoint.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow('m excluded_k old_lower_pct new_lower_pct penalty_pp pinsker_bound_pp feasible_k old_upper_pct'.split())
 for m,t in [(160,39),(192,39),(256,38),(384,35)]:
  row=next(x for x in rows if x['connected']==str(m))
  M,k,x,p,l,_=Path(str(m)+'.log').read_text().splitlines()[-1].split()
  assert M==str(m) and k==row['excluded_k'] and int(k)+1==int(row['upper_k'])
  assert F(int(x),2**61)-F(p)==F(l)>F(1,20)
  assert F(row['upper_risk_pct'])<5
  w.writerow([m,k,row['lower_risk_pct'],f'{(F(l)*10**8//1)/1e6:.6f}',f'{float(F(p)*100):.8f}',f'{100*math.sqrt(float(F(p)*t/200)):.6f}',int(k)+1,row['upper_risk_pct']])
