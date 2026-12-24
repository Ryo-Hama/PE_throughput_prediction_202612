from fractions import Fraction as F
from math import isqrt
import csv
Q=2**61
out=csv.writer(open('Pinsker.csv','w',newline=''))
out.writerow('m k KL_budget_upper T_only_risk_upper_pct Pinsker_penalty_pct ceiling_of_Pinsker_lower_pct KL_adjusted_lower_pct'.split())
for m,t in [(160,39),(192,39),(256,38),(384,35)]:
 lines=open(str(m)+'.log').read().splitlines()
 _,k,x,p,l,_=lines[-1].split()
 assert int(x)+int(lines[0].split()[1])<=Q
 C=F(p)*F(t,100)
 up=1-F(int(lines[0].split()[1]),Q)
 penalty_lo=F(isqrt(int(C*10**36/2)),10**18)
 assert (up-penalty_lo)<F(1,20)
 def ceil(x):return -(-x*10**8//1)/10**6
 out.writerow([m,k,str(C),ceil(up),ceil(penalty_lo+F(1,10**18)),ceil(up-penalty_lo),float(F(l)*10**8//1)/1e6])
