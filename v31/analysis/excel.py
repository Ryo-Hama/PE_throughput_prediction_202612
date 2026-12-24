import xlsxwriter as xl,json,csv,math
w=xl.Workbook('../WLAN_figures_v31.xlsx')
def style(**kw):return w.add_format(dict(font_name='Times New Roman',font_size=11,**kw))
navy=style(bold=True,bg_color='#15334E',font_color='white',valign='vcenter')
teal=style(bg_color='#DBEFEE',font_color='#004752',bold=True)
fmt=[style(bg_color=i,num_format='General') for i in ['#F0F6FA','#FFFFFF']]
def read(n):
 def conv(x):
  if x=='':return None
  if x.isdigit() and len(x)>15:return x
  try:return float(x)
  except:return x
 return [[conv(x) for x in r] for r in csv.reader(open(n+'.csv'))]
def sheet(n,title):
 global sh
 sh=w.add_worksheet(n);sh.hide_gridlines(2);sh.freeze_panes(3,1);sh.set_column(0,14,16);sh.set_row(0,25);sh.merge_range(0,0,0,8,title,navy);sh.set_zoom(85);sh.set_landscape();sh.fit_to_pages(1,0)
def data(row,c,h,rows):
 sh.write_row(row,c,h,teal)
 for i,r in enumerate(rows):sh.write_row(row+i+1,c,r,fmt[i%2])
 return (row+1,c,row+len(rows))
def chart(at,title,x,y,series,log=False,bar=False):
 ch=w.add_chart({'type':'column'} if bar else {'type':'scatter','subtype':'straight'})
 font={'name':'Times New Roman','size':11}
 for i,(name,b,u,v,mode) in enumerate(series):
  a,c,e=b
  def col(t):return [sh.name,a,c+t,e,c+t]
  color=['#005980','#AD430C','#116e52','#AD430C','#657786'][i%5]
  if name=='Normal':color='#445566'
  if name=='5%':color='#748A94'
  d={'name':name,'categories':col(u),'values':col(v)}
  if bar:d['fill']={'color':color}
  else:
   d['line']={'none':True} if mode=='dots' else {'color':color,'width':1.65,'dash_type':'dash' if mode=='dash' else 'solid'}
   d['marker']={'type':'circle','size':5,'fill':{'color':color},'border':{'none':True}} if mode in ['dots','both'] else {'type':'none'}
  ch.add_series(d)
 for method,label in [(ch.set_x_axis,x),(ch.set_y_axis,y)]:
  opts=dict(name=label,name_font=font,num_font=font)
  if label==x and log:opts['log_base']=10
  method(opts)
 ch.set_title({'name':title,'name_font':dict(font,size=13)});ch.set_legend({'position':'bottom','font':font});ch.set_size({'width':530,'height':301});sh.insert_chart(at,ch)
g=['N20','U120']
sheet('Fig1','1   /   From station locations to rates     •     OFDM-based service model     |     Coordinates in metres, rates in Mbit/s')
j=json.load(open('bands.json'))
b=data(2,0,['Inner','Outer','PHY','OFDM','N20 %','U120 %','N20 n','U120 n'],j['table'])
v=data(13,0,['Radius','PHY','OFDM'],j['steps'])
cir=data(32,0,['x coverage','y coverage'],[[60*math.cos(i*math.pi/90),60*math.sin(i*math.pi/90)] for i in range(181)])
for i,name in enumerate(g):
 q=data(32,3+i*7,[name+' x','y','d','Band','PHY','OFDM'],j['coords'][i])
 chart(['I3','N3'][i],name,'x (m)','y (m)',[(name,q,0,1,'dots'),('Coverage',cir,0,1,'line')])
chart('I18','Rate steps','Distance (m)','Mbit/s',[('PHY',v,0,1,'dash'),('OFDM payload',v,0,2,'line')])
chart('N18','Connected law','Upper distance (m)','Probability (%)',[(a,b,1,4+i,'') for i,a in enumerate(g)],bar=True)
m=read('metrics')[1:];o=read('observations')[1:];p=read('partial')[1:];d=read('dcf')[1:]
sheet('Fig2','2   /   Reporting budget     •     OFDM-based service model     |     Continuous approximation and certified integer minima')
for i,name in enumerate(g):
 data(2,i*4,[name+' m','Normal k','Normal %'],[[r[1],r[9],100*r[9]/r[1]] for r in m if r[0]==name])
 data(2,8+4*i,[name+' m','Optimal k','Optimal %'],[[r[2],r[3],100*r[3]/r[2]] for r in o if r[:2]==['O',name]])
for i,y in enumerate(['Reports','Fraction (%)']):
 chart(['I13','I30'][i],y,'Connected stations',y,[(a+' normal',(3,h*4,258),0,1+i,'line') for h,a in enumerate(g)]+[(a+' certified',(3,8+h*4,9),0,1+i,'dots') for h,a in enumerate(g)])
sheet('Fig3','3   /   Failure probability (%)     •     OFDM-based service model     |     128 connected stations')
pp=[]
for i,a in enumerate(g):
 pp.append(data(2,i*6,[a+' k','Optimal','Mean fill','Normal','Target'],[[r[2],*r[3:6],5] for r in p if r[:2]==['O',a]]))
chart('M3','(a) Both spatial laws','Reports','Risk (%)',[(a,pp[i],0,1,'line') for i,a in enumerate(g)]+[('5%',pp[0],0,4,'dash')])
chart('M20','(b) N20 near the 5% limit','Reports','Risk (%)',[(a,(52,0,56),0,i+1,'both' if i<3 else 'dash') for i,a in enumerate(['Optimal','Mean fill','Normal','5%'])])
sheet('Fig4','4    /    Minimum reports over a continuous scale range   •   OFDM-based service model')
for i,a in enumerate(g):
 rows=[x for x in read('Full54')[1:] if x[0]==a[0]]
 assert all(x[3]==x[4] for x in rows)
 b=data(2,5*i,[a+' m','±2%','±5%','±10%'],[[rows[l][2]]+[rows[l+9*h][3] for h in range(3)] for l in range(9)])
 chart(['A14','F14'][i],a,'Connected stations','Minimum reports',[(w,b,0,h+1,'both') for h,w in enumerate(['±2%','±5%','±10%'])])
sheet('Fig5','5    /    N20 ±10%   •   Blank upper bound = unresolved   •   Pinsker ceiling is for the lower expression only')
b=data(2,0,['m','Lower','Upper','Eventual'],[[x[0],x[1],x[2],147] for x in read('WLAN_N10')[4:]])
chart('A11','Budget bounds','Connected stations','Reports',[('Lower',b,0,1,'both'),('Upper',(3,0,6),0,2,'both'),('Eventual',b,0,3,'dash')])
b=data(2,5,['m','Pinsker ceiling','Multipoint II','Target'],[[x[0],x[5],x[6],5] for x in read('Pinsker')[1:]])
chart('F11','Exclusion at k* − 1','Connected stations','Exclusion test (%)',[(w,b,0,h+1,'both' if h<2 else 'dash') for h,w in enumerate(['Pinsker ceiling','Multipoint II','Target'])])
sheet('Fig6','6   /   Certified counts at 128 stations    |    Sample minus minimum = reports saved    •    Nominal = known scale')
h,*rows=read('value')
data(2,0,h,rows)
for i,a in enumerate(h):sh.set_column(i,i,max(15,len(a)+3))
for i,r in enumerate(rows,4):
 for c,expr in enumerate([f'E{i}-C{i}',f'C{i}-C{4 if i<8 else 8}',f'D{i}-C{i}'],5):sh.write_formula(i-1,c,'='+expr,fmt[i%2],r[c])
for i,a in enumerate(g):
 b=(3+4*i,0,6+4*i)
 chart(['A14','E14'][i],a,'Scale half-width (%)','Reports',[(name,b,1,j+2,'both') for j,name in enumerate(['Minimum','Midpoint','Sample'])])
sheet('Fig7','7   /   Failure probability (%)     •     OFDM-based service model and DCF')
for i,a in enumerate(g):
 b=data(2,5*i,[a+' k','OFDM mean fill','Budget'],[[r[2],r[4],5] for r in p if r[:2]==['O',a]])
 c=data(2,5*i+3,['k','DCF'],[[r[1],r[4]] for r in d if r[0]==a])
 chart(['L3','L20'][i],a,'Reports','Risk (%)',[('DCF counts',c,0,1,'both'),('OFDM mean fill',b,0,1,'dash'),('5%',b,0,2,'dash')])
def tab(n,h,rr):
 with open(n+'.csv','w') as file:csv.writer(file).writerows([h]+rr)
z=read('Full54')[1:]
tab('fullgrid',['Connected m','N20 ±2%','N20 ±5%','N20 ±10%','U120 ±2%','U120 ±5%','U120 ±10%'],[[z[i][2]]+[z[i+9*l][3] for l in range(6)] for i in range(9)])
tab('comparison',['m','Minimum','Pinsker ceiling %','Lower I %','Lower II %','Upper %'],[[u[0],v[6],u[5],v[2],v[3],v[7]] for u,v in zip(read('Pinsker')[1:],read('WLAN_multipoint')[1:])])
tab('known',['Connected m','N20 sample','N20 optimum','U120 sample','U120 optimum'],[[m]+[v for a in g for v in [min(r[2] for r in read('samplecert')[1:] if r[:2]==[a,m] and r[7]<=5),next(r[3] for r in o if r[:3]==['O',a,m])]] for m in [64,128,192]])
tab('survey',['Law','Half-width %','Mid','Sample','Minimum','Lower (k-1) %','Upper (k) %'],[[u[0],u[1],u[3],u[4],u[2],v[6],v[7]] for u,v in zip([r for r in read('value')[1:] if r[1]],read('minimax')[1:])])
tab('priors',['m','Scale 1','Scale 2','Scale 3','Scale 4','Weight 1','Weight 2','Weight 3','Weight 4','t','beta'],[[160,18,19.65,22,None,.286,.249,.465,None,.39,.23],[192,18,19.55,22,None,.275,.263,.462,None,.39,.23],[256,18,19.5,22,None,.267,.275,.458,None,.38,.22],[384,18,18.92,20.5,22,.168,.300,.065,.467,.35,.20]])
for n,f in [("U4","U4"),("U4_sigma","U4_first"),("U4_t","U4_second"),("U4_points","U4_cross"),("References","References"),("Full54",'Full54'),('WideN20','WLAN_N10'),('Multipoint','WLAN_multipoint'),('Pinsker','Pinsker'),('Minimax128','minimax'),('MinimaxCheck','independent'),('Fixed108','certified'),('FixedCheck','check108'),('Table1','timing'),('Table2','observations'),('Table3','certificate'),('Table4','fullgrid'),('Table5','comparison'),('Table6','known'),('Table7','survey'),('Table8','dcf'),('Table9','priors'),('AllBounds','allcert'),('SecondScan','reverse'),('Reversal','proof'),('Scale','scale'),('Metrics','metrics'),('Partial','partial'),('SampleCert','samplecert'),('Budgets','budgets'),('Grid128','grid128'),('Mismatch','mismatch')]:
 h,*rows=read(f)
 names={'B':'2016 baseline service model','O':'OFDM-based service model','O_Mbps':'OFDM (Mbit/s)','B_Mbps':'2016 baseline (Mbit/s)'}
 h=[names.get(x,x) for x in h]
 rows=[[names.get(x,x) for x in row] for row in rows]
 sheet(n,{'Minimax128':'128 stations   |    First implementation    •    width in %, exact bounds as fractions, pct columns in %','MinimaxCheck':'128 stations   |    Second implementation    •    lower at k−1, upper at k, width and risks in %','FixedCheck':'Second implementation    |    fill = midpoint    •    width, upper and lower_excluded in %','Fixed108':'First implementation    |    width and bounds in %    •    N = N20, U = U120','Budgets':'Grid search candidates only    |    See Fixed108 for interval guarantees','Grid128':'21-point diagnostic    |    See Minimax128 and Fixed108 for interval guarantees'}.get(n,n+'   /   '+f+'.csv     |     pct = percent, pp = percentage points. Large integers stored as text.'))
 data(2,0,h,rows);sh.autofilter(2,0,2+len(rows),len(h)-1)
 for i,a in enumerate(h):sh.set_column(i,i,max(30 if a.lower()=='model' else 17,len(a)+4,43 if any(isinstance(r[i],str) and len(r[i])>15 for r in rows) else 0))
w.get_worksheet_by_name("References").set_column("C:C",110)
w.get_worksheet_by_name("References").set_column("D:D",78)
w.get_worksheet_by_name("References").set_column("E:E",45)
w.close()
