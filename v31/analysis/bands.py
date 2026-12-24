import matplotlib as mpl;mpl.use('Agg');mpl.rcParams['font.family']='Liberation Serif'
import numpy as np,json,matplotlib.pyplot as plt
from matplotlib.patches import Circle,Rectangle
from matplotlib.lines import Line2D
plt.rcParams.update({'font.size':9,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
d=np.array([0,5,7,9,20,25,40,50,60])
R=np.array([54,48,36,24,18,12,9,6])
B=16000/np.array([651,691,803,1043,1283,1755,2251,3195])
rng=np.random.default_rng(20261223)
f,axs=plt.subplots(2,2,figsize=(7.25,6.3),gridspec_kw={'height_ratios':[1.25,1]})
f.subplots_adjust(left=.09,right=.985,top=.94,bottom=.085,wspace=.28,hspace=.55)
colors=['#006f70','#ac4622']
coords=[];probs=[];counts=[]
for i,(a,xy,G) in enumerate(zip(axs[0],[rng.normal(0,20,(100,2)),rng.uniform(-60,60,(100,2))],[1-np.exp(-d*d/800),np.pi*d*d/14400])):
 dist=np.linalg.norm(xy,axis=1);ok=dist<=60;idx=np.searchsorted(d[1:],dist)
 assert abs(xy).max()<70
 p=np.diff(G)/G[-1];probs.append(p)
 counts.append(np.bincount(idx,minlength=9))
 coords.append([[x,y,t,int(k+1) if k<8 else 'out',int(R[k]) if k<8 else None,float(B[k]) if k<8 else None] for (x,y),t,k in zip(xy,dist,idx)])
 print(ok.sum(),G[-1],p,1/sum(p/B),counts[-1])
 a.set_aspect('equal');a.set(xlim=(-70,70),ylim=(-70,70),xticks=[-60,-30,0,30,60],yticks=[-60,-30,0,30,60],ylabel='y (m)')
 a.set_xlabel('x (m)',labelpad=0)
 if i:a.add_patch(Rectangle((-60,-60),120,120,facecolor='#f5f4f2',edgecolor='#536371',lw=.9))
 for r in d[:0:-1]:
  a.add_patch(Circle((0,0),r,facecolor='#fae5ae' if r==40 else 'white',edgecolor='#697d8b' if r==60 else '#9cabb4',lw=1 if r==60 else .55))
 a.scatter(*xy[ok].T,s=11,c=colors[i],edgecolors='white',lw=.35,zorder=4)
 a.scatter(*xy[~ok].T,s=19,c='#4b5361',marker='x',lw=1.1,zorder=4)
 a.scatter(0,0,s=42,c='#141a28',marker='*',edgecolors='white',lw=.4,zorder=6)
 a.set_title(['(a)  Gaussian (N20)','(b)  Uniform square (U120)'][i],fontsize=10,weight='bold',pad=8)
 a.text(.97,.96,'M = '+str(ok.sum()),transform=a.transAxes,ha='right',va='top',fontsize=8,bbox=dict(facecolor='white',alpha=.95,edgecolor='none',pad=1))
f.legend(handles=[Line2D([],[],marker=m,color=c,lw=0,ms=z,label=l) for m,c,z,l in [('*','#141a28',9,'AP'),('o',colors[0],6,'N20'),('o',colors[1],6,'U120'),('x','#4b5361',6,'Outside coverage'),('s','#f3d085',9,'25–40 m band')]],ncol=5,loc='center',bbox_to_anchor=(.52,.47),frameon=False,handletextpad=.3,columnspacing=1.35)
a,b=axs[1]
a.axvspan(25,40,color='#fae5ae');a.axvspan(60,70,color='#e9edf0');a.text(65,29,'Outside',rotation=90,ha='center',va='center',fontsize=8)
for y,c,l,t in [(R,'#3e557a','PHY','--'),(B,'#212730','OFDM payload','-')]:
 a.stairs(y,d,baseline=None,color=c,lw=1.45,ls=t,label=l);a.scatter(d[1:],y,s=8,color=c,zorder=4)
a.set(xlim=(0,70),ylim=(0,60),xlabel='Distance to AP (m)',ylabel='Rate (Mbit/s)',xticks=[0,10,20,30,40,50,60])
a.legend(frameon=False,fontsize=8,loc='upper right',bbox_to_anchor=(.89,1))
x=np.arange(8)
b.axvspan(4.51,5.49,color='#fae5ae')
for i,p in enumerate(probs):b.bar(x+(i-.5)*.4,100*p,.39,color=colors[i],hatch='///' if i else None,edgecolor='white',lw=.3,label=['N20','U120'][i])
b.set(xticks=x,xticklabels=d[1:],xlabel='Upper distance of band (m)',ylabel='Conditional probability (%)',ylim=(0,38))
b.legend(loc='upper left',frameon=False,fontsize=8)
for ax,l in [(a,'(c)  Rate assigned by distance'),(b,'(d)  Rate mix given connection')]:
 ax.set_title(l,fontsize=10,weight='bold',pad=8);ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True)
f.savefig('Bands.pdf');f.savefig('Bands.png',dpi=130)
json.dump(dict(coords=coords,table=np.column_stack([d[:-1],d[1:],R,B,100*probs[0],100*probs[1],counts[0][:8],counts[1][:8]]).tolist(),steps=np.column_stack([np.repeat(d,2)[1:-1],np.repeat(R,2),np.repeat(B,2)]).tolist()),open('bands.json','w'))
