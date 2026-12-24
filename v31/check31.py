"""Check stored decisions in the revision 31 bundle. Run from v31/."""
from fractions import Fraction as F
import csv
from pathlib import Path
assert __debug__
def read(name):
    with open(name+'.csv') as f:
        return list(csv.reader(f))[1:]
def idx(name):
    return {tuple(r[:3]):r for r in read(name)}
a=idx('analysis/Full54')
b=idx('extension/WLAN_bounds')
c=idx('independent_extension/WLAN_recheck')
ref={r[0]:r for r in read('independent_extension/WLAN_N10')}
assert len(a)==54 and a.keys()==b.keys() and len(c)==48
for key,r in a.items():
    g,w,m=key
    assert r[3]==r[4] and (r[3]=='0' or F(r[5])>5) and F(r[6])<=5
    if m!='128':
        assert b[key][3:5]==c[key][3:5]
    if g=='N' and w=='10' and int(m)>=160:
        assert r[3:5]==ref[m][1:3]
    else:
        assert r[3:5]==b[key][3:5]
assert sum(r[3]=='0' for r in a.values())==7
for row in read('continuous/minimax'):
    assert row[3]==a[tuple(row[:3])][3] and F(row[4])>F(1,20)>=F(row[5])
for row in read('multipoint_verification/WLAN_multipoint'):
    r=a['N','10',row[0]]
    assert F(row[3])>5 and row[6]==r[3]
    assert int(row[1])+1==int(row[6])
assert F(a['N','10','384'][6])==F(4953936,10**6)
assert Path('U4/r384_109.npz').read_bytes()==Path('independent_extension/r384_109.npz').read_bytes()
print('PASS: 54 fixed budgets, 47 exclusions, 4 multipoint decisions and revised upper bound.')
