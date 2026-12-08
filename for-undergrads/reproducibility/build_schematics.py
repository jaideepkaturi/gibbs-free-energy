"""Teaching diagrams: illustrative sketches and explicitly identified MF calculations."""
from pathlib import Path
import numpy as np,json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Rectangle,FancyArrowPatch
from scipy.optimize import brentq
HERE=Path(__file__).resolve().parent;OUT=HERE.parent/'schematics';OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'serif','font.serif':['Times New Roman','STIXGeneral','DejaVu Serif'],'mathtext.fontset':'stix','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'svg.fonttype':'path'})
A='#246a91';B='#cf7333';INK='#222222';manifest=[]
def save(id,title,caption):
 fig=plt.gcf();fig.suptitle(title,fontsize=15);fig.tight_layout(rect=(0,0,1,.94))
 for ext in ['pdf','svg','png']:fig.savefig(OUT/f'{id}.{ext}',dpi=220,bbox_inches='tight')
 plt.close(fig);manifest.append(dict(id=id,title=title,caption=caption))
def bead(ax,x,y,a,r=.14):ax.add_patch(Circle((x,y),r,fc=A if a else B,ec='white',lw=1,zorder=5))
# 1. Counting composition: the drawings count sites, not physical molecule sizes.
fig,axs=plt.subplots(1,2,figsize=(9,3.7))
for j,ax in enumerate(axs):
 ax.set_aspect('equal');ax.axis('off');ax.set_xlim(-.5,4.5);ax.set_ylim(-.5,3.7)
 for k in range(20):
  a=(k%2==0) if j==0 else (k%5<2)
  if j==0:a=k%5<2
  bead(ax,k%5,k//5,a,.28)
 ax.text(2,-.4,'8 A + 12 B: x = 0.4',ha='center',zorder=12)
 ax.text(2,3.55,'A possible mixed arrangement' if j==0 else 'Same composition; arranged in bands',ha='center',zorder=12)
# Change left arrangement deterministically while retaining exactly 8 A.
for patch in axs[0].patches:patch.remove()
for k in range(20):bead(axs[0],k%5,k//5,k in [0,3,6,8,11,14,17,19],.28)
save('S01_composition','Composition counts particles; arrangement counts possibilities','Both sketches contain exactly 8 blue A sites and 12 orange B sites. Each has x = 8/20 = 0.4. Changing the arrangement changes contacts without changing the bulk composition. These are illustrative site drawings, not simulated configurations.')
# 2. Counting bonds and orientations.
fig,axs=plt.subplots(1,2,figsize=(9,3.8))
for ax in axs:ax.axis('off');ax.set_aspect('equal');ax.set_xlim(-1.2,2.6);ax.set_ylim(-1.2,1.4)
for theta in np.arange(4)*np.pi/2:
 xx,yy=np.cos(theta)*.8,np.sin(theta)*.8;axs[0].plot([0,xx],[0,yy],color='#999',zorder=1);bead(axs[0],xx,yy,theta<2,.2)
bead(axs[0],0,0,True,.25)
axs[0].annotate('Central A site',xy=(0,0),xytext=(1.25,.9),arrowprops=dict(arrowstyle='->'),zorder=12)
axs[0].text(0,-1.1,'Four neighbors drawn for clarity; report uses z = 6',ha='center',fontsize=9)
bead(axs[1],0,0,True,.26);bead(axs[1],1.3,0,False,.26)
axs[1].annotate('',xy=(1.05,.15),xytext=(.25,.15),arrowprops=dict(arrowstyle='->',color=A),zorder=12)
axs[1].annotate('',xy=(.25,-.15),xytext=(1.05,-.15),arrowprops=dict(arrowstyle='->',color=B),zorder=12)
axs[1].text(.65,.65,'One physical bond, two ways to orient it',ha='center',fontsize=10)
axs[1].text(.65,-.8,r'$N z$ directed contacts $\rightarrow N z/2$ bonds',ha='center')
save('S02_bond_counting','Why contact energy contains z/2','Counting z neighbors from each of N sites gives Nz directed contact observations. Every undirected physical bond is encountered twice, so there are Nz/2 bonds. The local cartoon uses four drawn neighbors only for visibility; it does not change the calculation parameter z = 6.')
# 3. Probability map with numeric R and U at x .2 and r1.
x=.2;y=1-x;w=np.exp(-1);q=2*x*y/(1+np.sqrt(1+4*(np.exp(2)-1)*x*y))
R=np.array([[x-q,q],[q,y-q]]);U=np.array([[x*x/(x+y*w),y*x*w/(y+x*w)],[x*y*w/(x+y*w),y*y/(y+x*w)]])
fig,axs=plt.subplots(1,2,figsize=(9,4.1))
for ax,P,label in zip(axs,[R,U],['Reciprocal R','Independently normalized U']):
 ax.axis('off');ax.set_xlim(-.8,3.5);ax.set_ylim(-1.2,2.7)
 for i in range(2):
  for j in range(2):
   ax.add_patch(Rectangle((j,1-i),1,1,facecolor='#edf3f5',edgecolor='white',lw=2,zorder=1));ax.text(j+.5,1.5-i,f'{P[i,j]:.5f}',ha='center',va='center',zorder=12)
 ax.text(1,2.4,label,ha='center',weight='bold');ax.text(1,2.12,'central species:    A                 B',ha='center',fontsize=10)
 ax.text(-.15,1.5,'A',ha='right');ax.text(-.15,.5,'B',ha='right');ax.text(-.55,1,'neighbor',rotation=90,va='center')
 ax.text(2.1,1.5,f'row sum = {P[0].sum():.5f}',va='center',fontsize=9);ax.text(2.1,.5,f'row sum = {P[1].sum():.5f}',va='center',fontsize=9)
 ax.text(.5,-.25,f'{P[:,0].sum():.2f}',ha='center');ax.text(1.5,-.25,f'{P[:,1].sum():.2f}',ha='center');ax.text(1,-.68,'column sums = central fractions',ha='center',fontsize=9)
save('S03_probability_matrix','Read the contact matrix by columns and rows','Numeric contact probabilities at x = 0.2 and r = 1. Columns are central A/B and rows are neighboring A/B, exactly as in the report. Both matrices have column sums (0.2, 0.8). Only R also has the required row sums (0.2, 0.8) and equal off-diagonal entries.')
# 4. Entropy shapes and microstate counting.
xx=np.linspace(.0001,.9999,700);S=-xx*np.log(xx)-(1-xx)*np.log(1-xx)
fig,axs=plt.subplots(1,2,figsize=(9,3.8));axs[0].plot(xx,S,color=A);axs[0].set(xlabel='A fraction x',ylabel=r'$s_S/R$',title='Ideal-site mixing entropy');axs[0].scatter([.5],[np.log(2)],color=B);axs[0].annotate(r'$\ln 2$',xy=(.5,np.log(2)),xytext=(.67,.56),arrowprops=dict(arrowstyle='->'),zorder=12)
from math import comb
ks=np.arange(11);axs[1].bar(ks,[comb(10,int(k)) for k in ks],color=A);axs[1].set(xlabel='Number of A sites among 10',ylabel='Number of arrangements',title=r'$W=10!/[N_A!(10-N_A)!]$')
save('S04_entropy_counting','Why mixing entropy is largest near equal composition','The left curve is the macroscopic ideal-site formula. The right panel counts exactly how many arrangements ten distinguishable sites have at each composition. It peaks at five A and five B. The finite-site count illustrates the origin of the entropy curve; Stirling’s approximation gives the molar expression in the large-system limit.')
# 5. Actual mean-field convex envelope and lever rule.
r=2.;z=6;fn=lambda t:z*t*(1-t)+r*(t*np.log(t)+(1-t)*np.log(1-t));a=brentq(lambda t:z*(1-2*t)+r*np.log(t/(1-t)),1e-8,.49);b=1-a;f0=fn(a)
fig,ax=plt.subplots(figsize=(8,4.5));ax.plot(xx,fn(xx),color=A,label='Homogeneous F');ax.plot([a,b],[f0,f0],color=B,lw=2,label='Two-phase line')
xb=.35;ax.scatter([a,b],[f0,f0],color=B,zorder=10);ax.plot([xb,xb],[f0,fn(xb)],'k:',lw=1);ax.scatter([xb],[fn(xb)],color=A,zorder=10)
ax.annotate('One homogeneous mixture',xy=(xb,fn(xb)),xytext=(.05,.22),arrowprops=dict(arrowstyle='->'),zorder=12)
ax.annotate('Lower free energy after splitting',xy=(xb,f0),xytext=(.44,-.36),arrowprops=dict(arrowstyle='->'),zorder=12)
ax.set(xlabel='Overall A fraction',ylabel=r'$F=g/\epsilon$',ylim=(-.45,.3));ax.legend(loc='upper right',fontsize=9)
save('S05_common_tangent','A straight line describes a physical two-phase mixture','An actual mean-field calculation at r = 2, z = 6. The coexisting compositions are a ≈ 0.070720 and b ≈ 0.929280. Between them, splitting into these endpoint compositions has lower free energy than the homogeneous curve. The overall fraction changes the amounts of the two phases, rather than their endpoint compositions.')
# 6. Curvature and spinodal stability, actual MF200K.
fig,axs=plt.subplots(1,2,figsize=(9,3.8));curv=-12+2/(xx*(1-xx));sp=(1-np.sqrt(1-4*2/12))/2
axs[0].plot(xx,fn(xx),color=A);axs[0].axvspan(sp,1-sp,color='#f7d9c4',alpha=.6);axs[0].set(xlabel='x',ylabel='F',title='Homogeneous curve, r = 2')
axs[1].plot(xx,curv,color=A);axs[1].axhline(0,color='black',lw=.7);axs[1].axvspan(sp,1-sp,color='#f7d9c4',alpha=.6);axs[1].set(xlabel='x',ylabel=r'$F_{xx}$',ylim=(-8,20),title='Negative curvature amplifies small fluctuations')
for ax in axs:ax.set_xlim(0,1)
save('S06_curvature','Local stability asks about nearby compositions','Actual MF curves at r = 2, z = 6. The shaded interval has F_xx < 0, between the spinodal roots x = 0.211325 and 0.788675. This is narrower than the full coexistence interval. Outside the spinodal, local convexity alone does not guarantee global equilibrium.')
# 7. Slope and contact chain rule.
fig,ax=plt.subplots(figsize=(9,3.2));ax.axis('off');ax.set_xlim(0,10);ax.set_ylim(0,3)
for x0,text in [(0.3,'Increase T'),(3.4,'Contacts change\nq(T), C(T)'),(7,'Re-evaluate g\nincluding contacts')]:
 ax.add_patch(Rectangle((x0,.9),2.5,1.2,fc='#edf3f5',ec='#44616b',zorder=2));ax.text(x0+1.25,1.5,text,ha='center',va='center',zorder=12)
for a0,b0 in [(2.8,3.4),(5.9,7)]:ax.annotate('',xy=(b0,1.5),xytext=(a0,1.5),arrowprops=dict(arrowstyle='->'),zorder=12)
ax.text(5,.25,'The derivative follows the full path: explicit T effect + contact response',ha='center',fontsize=12,zorder=12)
save('S07_total_derivative','A temperature derivative must follow the model','A dependency diagram, not a new physical model. Temperature changes both the explicit entropy multiplier and the local contacts. The derivative of g with respect to T includes both effects; freezing contacts computes a different derivative.')
# 8. logit coordinate and scaling.
fig,axs=plt.subplots(1,2,figsize=(9,3.8));points=np.array([1e-5,.01,.1,.5,.9,.99,1-1e-5]);uu=np.log(points/(1-points))
axs[0].scatter(points,np.zeros(len(points)),color=A);axs[0].set(xlabel='Linear composition x',yticks=[],ylim=(-1,1),title='Dilute points crowd near endpoints')
axs[1].scatter(uu,np.zeros(len(points)),color=A);axs[1].set(xlabel=r'Natural logit $u=\ln[x/(1-x)]$',yticks=[],ylim=(-1,1),title='Same points, expanded dilute tails')
for ax,vals in zip(axs,[points,uu]):
 for k in [0,3,6]:ax.annotate(f'x = {points[k]:g}',xy=(vals[k],0),xytext=(vals[k],.43 if k!=3 else -.45),ha=('left' if k==0 else 'right' if k==6 else 'center'),fontsize=9,arrowprops=dict(arrowstyle='-'),zorder=12)
save('S08_logit','Changing coordinates does not change the mixture','The same seven compositions are shown on linear and natural-logit axes. Equal logit steps correspond to equal ratios of x/(1 − x). Exchanging A and B changes u to −u, so equimolar composition is at u = 0.')
(OUT/'manifest.json').write_text(json.dumps(manifest,indent=2));print('Saved eight teaching schematics in PDF, SVG and PNG.')
