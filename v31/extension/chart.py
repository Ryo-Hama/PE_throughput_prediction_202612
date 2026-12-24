import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import csv,numpy as np
mpl.rcParams.update({'font.family':'Liberation Serif','font.size':11,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
fig,aa=plt.subplots(2,3,figsize=(12,6.1),layout='constrained',sharey='row')
rows=list(csv.DictReader(open('WLAN_bounds.csv')))
for ax,(g,w) in zip(aa.flat,[(g,w) for g in 'NU' for w in [2,5,10]]):
 x,l,u=np.array([[int(r[k]) for k in ['connected','minimum_lower','minimum_upper']] for r in rows if r['family']==g and int(r['halfwidth_pct'])==w]).T
 exact=l==u
 c='#004f72' if g=='N' else '#007665'
 ax.plot(x[exact],l[exact],'o-',ms=5,lw=1.5,color=c)
 for t,a,b in zip(x,l,u):
  if a==b:
   if t in [128,384] or a==max(l):ax.annotate(str(a),(t,a),xytext=(0,7),textcoords='offset points',ha='center',color=c)
  else:
   ax.vlines(t,a,b,lw=2,color='#bb4718')
   ax.plot([t,t],[a,b],'_',color='#bb4718',ms=7)
   ax.annotate(f'{a}–{b}',(t,b),xytext=(-9 if t==160 else 6 if t==192 else 0,6),textcoords='offset points',ha='center',fontsize=9,color='#913400')
 ax.set(title=('Gaussian N20' if g=='N' else 'Uniform U120')+f'   ±{w}%',xlim=(0,410),ylim=(-5,140 if g=='N' else 65),xticks=[16,64,128,192,256,384])
 ax.set_axisbelow(True);ax.grid(axis='y',lw=.5,color='#cad8dd')
 if g=='U':ax.set_xlabel('Connected stations')
 if w==2:ax.set_ylabel('Minimum reports')
fig.suptitle('OFDM-based serial service   |   5% error tolerance, 95% reliability',fontsize=15)
fig.supxlabel('Dots are certified minima. Orange bars enclose unresolved minima. Lines join evaluated counts only. Row scales differ.',fontsize=11)
fig.savefig('WLAN_minima.pdf');fig.savefig('preview.png',dpi=68)
