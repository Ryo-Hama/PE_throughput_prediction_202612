import csv
out=[]
for line in open('grid.log'):
 a=line.replace('[',' ').replace(']',' ').split()
 if a[0] in ['O','B']:m,g=a[:2];continue
 assert len(a)==7
 out.append([m,g]+a)
assert len(out)==28
with open('observations.csv','w',newline='') as f:
 w=csv.writer(f)
 w.writerow('model distribution m optimal_k normal_k optimal_risk_pct conditional_above_budget_pct risk_q05_pct risk_q95_pct'.split())
 w.writerows(out)
