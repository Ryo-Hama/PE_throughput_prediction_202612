import xlsxwriter as x,csv
from fractions import Fraction as F
w=x.Workbook('WLAN_continuous.xlsx')
header=w.add_format(dict(bg_color='#143B55',font_color='white',bold=True,valign='vcenter'))
bar=w.add_format(dict(bg_color='#DDF1EF',font_color='#005050',bold=True))
num=w.add_format(dict(num_format='0.00000000'))
def sheet(name,title,h,rows):
 s=w.add_worksheet(name);s.hide_gridlines(2);s.freeze_panes(3,2);s.merge_range(0,0,0,max(len(h)-1,6),title,header);s.set_row(0,25);s.write_row(2,0,h,bar);s.set_column(0,len(h),17)
 for i,v in enumerate(h):s.set_column(i,i,max(15,len(v)*2+3))
 for i,row in enumerate(rows,3):
  for j,v in enumerate(row):
   s.write(i,j,v,num if isinstance(v,float) else None)
 s.autofilter(2,0,len(rows)+2,len(h)-1);s.set_zoom(85)
 return s
def read(n):return list(csv.DictReader(open(n+'.csv')))
d={(r['law'],int(r['width']),int(r['m']),r['rule']):int(r['k']) for r in read('certified')}
def name(g):return 'N20' if g=='N' else 'U120'
v=[]
for r in read('minimax'):
 g=r['law'];b=int(r['width']);k=int(r['k'])
 v.append([name(g),b,d[g,b,128,'midpoint'],d[g,b,128,'sample'],k,float(r['lower_pct']),float(r['upper_pct']),int(r['cells'])])
s=sheet('最小観測台数','接続128台  |  相対誤差5%以内・平均信頼性95%以上  |  確率は百分率',['分布','半幅 (%)','中点補完','標本調和平均','最適 k','k−1 下界 (%)','k 上界 (%)','最適上界セル数'],v)
for i in range(2):
 c=w.add_chart({'type':'column'})
 for j,color in zip([2,3,4],['#4887AC','#D78D4C','#007266']):
  c.add_series({'name':[s.name,2,j],'categories':[s.name,3+3*i,1,5+3*i,1],'values':[s.name,3+3*i,j,5+3*i,j],'fill':{'color':color}})
 c.set_title({'name':['N20','U120'][i]});c.set_x_axis({'name':'相対半幅 (%)'});c.set_y_axis({'name':'必要観測台数','max':100});c.set_legend({'position':'bottom'});s.insert_chart(['A12','E12'][i],c)
for g in ['N','U']:
 a=sheet(name(g),'固定予測規則の最小台数  |  各尺度区間全体で保証',['接続台数']+[r+str(b)+'%' for r in ['中点','標本'] for b in [2,5,10]],[[m]+[d[g,b,m,r] for r in ['midpoint','sample'] for b in [2,5,10]] for m in sorted(set(k[2] for k in d))])
 ch=w.add_chart({'type':'scatter','subtype':'straight_with_markers'})
 for j in range(1,7):ch.add_series({'name':[a.name,2,j],'categories':[a.name,3,0,11,0],'values':[a.name,3,j,11,j]})
 ch.set_x_axis({'name':'接続台数'});ch.set_y_axis({'name':'必要観測台数'});ch.set_size({'width':700,'height':350});a.insert_chart('A15',ch)
sheet('108条件','合格上界と除外した台数の下界  |  空欄は検査対象なし',['分布','半幅 (%)','接続','方式','最小 k','合格上界 (%)','最小反例下界 (%)','セル数'],[[name(g),int(b),int(m),r,int(k),float(h),float(l) if l else None,int(n)] for g,b,m,r,k,h,l,n in map(dict.values,read('certified'))])
for f,t in [('minimax','最適判定'),('cells','区間'),('exclude','除外証拠')]:
 rows=read(f);h=list(rows[0]);sheet(t,'分数は文字列  |  N = N20, U = U120  |  pct は百分率、他の確率は0～1',h,[[int(a) if k in ['width','k','m','cells'] else float(a) if k.endswith('pct') else a for k,a in r.items()] for r in rows])
w.close()
