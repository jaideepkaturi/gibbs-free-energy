"""Deterministic local export of binary-mixture scientific assets."""
import csv,json,sys,platform,shutil,warnings
from pathlib import Path
import numpy as np
import scipy
from scipy.optimize import root
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.special import expit,logit
import engine as e
from figure_presentation import decorate
from plot_sampling import curves,equilibrium
from report_definitions import CAPTIONS
warnings.filterwarnings('ignore',category=RuntimeWarning)
HERE=Path(__file__).resolve().parent
OUT=(HERE.parent if HERE.name=='reproducibility' else HERE.parents[2]/'outputs/eric-science-v2');DATA=OUT/'data';FIG=OUT/'figures';REP=OUT/'reproducibility'
for p in (DATA,FIG,REP):p.mkdir(parents=True,exist_ok=True)
COLORS={'MF':'#202d3a','R-S':'#c84c27','R-C':'#007d8a','U-S':'#915cab','U-C':'#507d2a'}
plt.rcParams.update({'font.family':'serif','font.serif':['Times New Roman','STIXGeneral','DejaVu Serif'],'mathtext.fontset':'stix','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','axes.labelsize':9,'legend.fontsize':8,'svg.fonttype':'none','pdf.fonttype':42,'figure.dpi':120,'savefig.dpi':320,'axes.grid':True,'grid.alpha':.18})
manifest=[]
def scalar(v):
 if isinstance(v,(np.integer,np.floating)):return v.item()
 if isinstance(v,np.bool_):return bool(v)
 if isinstance(v,np.ndarray):return v.tolist()
 raise TypeError(type(v))
def jsave(path,obj):path.write_text(json.dumps(obj,indent=2,default=scalar,allow_nan=False))
def csvsave(name,rows):
 if not rows:return
 for row in rows:
  row.pop('definition_status',None);row.setdefault('definition_id','WM-1');row.setdefault('run_id','wm1-z6-eps100R-20261207')
  if name=='critical_and_triple_events.csv':row['mirror_x']=1-row['x'];row['triple_middle_x']=.5 if row['event'].startswith('three') else ''
 with (DATA/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def savefig(name,title,caption,data):
 fig=plt.gcf();fig.suptitle(title,fontsize=13,fontweight='bold');decorate(fig,int(name[:2]));caption=CAPTIONS[int(name[:2])]
 for ext in ('pdf','svg','png'):fig.savefig(FIG/f'{name}.{ext}',bbox_inches='tight')
 manifest.append(dict(id=name,title=title,caption=caption,data=data,files=[f'figures/{name}.{v}' for v in ('pdf','svg','png')]))
 plt.close(fig)

def triplets(model):
 out=[]
 def eq(v):
  x=expit(v[0]);r=np.exp(v[1]);f,fx=e.derivatives(model,x,r,order=1)
  return [fx,f-e.F(model,.5,r)]
 for x0,r0 in ((1e-6,.48),(.001,.48),(.15,1.63),(.02,1.65)):
  s=root(eq,[logit(x0),np.log(r0)],tol=1e-10);x,r=expit(s.x[0]),np.exp(s.x[1])
  if s.success and 1e-10<x<.45 and .15<r<4 and max(abs(np.array(eq(s.x))))<1e-8:
   if not any(abs(r-q['r'])<1e-5 for q in out):
    yy=e.F(model,e.xgrid(n=2801),r);g0=e.F(model,x,r);support=float(np.min(yy-g0))
    if support>-1e-8:out.append(dict(x_a=float(x),x_middle=.5,x_b=float(1-x),r=float(r),T_K=float(100*r),support_min=support))
 return sorted(out,key=lambda q:q['r'])

def main():
 if '--from-csv' not in sys.argv:
  raise SystemExit('Use reproduce.py to recompute adaptive v4 data, or build_assets.py --from-csv to redraw.')
 if '--from-csv' in sys.argv:
  summary=json.loads((REP/'results_summary.json').read_text())
  def readrows(name):
   rows=list(csv.DictReader((DATA/name).open()))
   for row in rows:
    for k,v in row.items():
     if v in ('True','False'):row[k]=(v=='True')
     elif v!='':
      try:row[k]=float(v)
      except ValueError:pass
   return rows
  phase=readrows('binodal.csv');spins=readrows('spinodal.csv');events=readrows('critical_and_triple_events.csv');components=readrows('free_energy_components_and_equilibrium.csv')
  snapshots={}
  for m in e.MODELS:
   for T in sorted(set(c['T_K'] for c in components)):
    cc=[c for c in components if c['model']==m and c['T_K']==T];x=np.array([c['x'] for c in cc])
    arr=lambda key:np.array([c[key] for c in cc])
    t={'F':arr('g_hom_J_mol')/e.EPSILON,'H_form':arr('h_form_J_mol')/e.EPSILON,'S_form':arr('s_form_J_mol_K')/e.R,'H_thermo':arr('h_thermo_J_mol')/e.EPSILON,'S_thermo':arr('s_thermo_J_mol_K')/e.R,'P':tuple(arr('P_'+key) for key in ('AA','AB','BA','BB'))}
    eq={'F':arr('g_eq_J_mol')/e.EPSILON,'H_thermo':arr('h_eq_J_mol')/e.EPSILON,'S_thermo':arr('s_eq_J_mol_K')/e.R,'censored':arr('equilibrium_censored').astype(bool)}
    snapshots[(m,T)]=(t,eq,arr('gap_id'),[])
 else:
  summary={'interpretation_status':'Five scalar potentials defined by WM-1.','version':e.VERSION,'constants':{'R_J_mol_K':e.R,'epsilon_J_mol':e.EPSILON,'epsilon_over_R_K':100,'z':6},'numerics':{'composition_min':1e-10,'composition_max':1-1e-10,'temperature_min_K':15,'temperature_max_K':360,'grid_note':'Union of linear interior and logarithmic tails, mirrored about 0.5. Global hull detection on sampled domain followed by bounded tangent refinement. Censored endpoints retained and flagged. Very narrow gaps smaller than grid spacing can be missed.'},'models':{}}
  events=[]
  for model in e.MODELS:
   center=e.center_thresholds(model);off=e.offcenter_candidates(model);triple=triplets(model)
   ordinary=[]
   for c in center+off:
    xx=e.xgrid(n=2801);f,fx=e.derivatives(model,c['x'],c['r'],order=1);support=float(np.min(e.F(model,xx,c['r'])-(f+fx*(xx-c['x']))))
    c['support_min']=support;c['classification']='ordinary critical candidate with global sampled support' if c['F_xxxx']>0 and support>-1e-7 else 'center local-stability threshold; not ordinary critical'
    if c['F_xxxx']>0 and support>-1e-7:ordinary.append(c)
    events.append(dict(model=model,event=c['classification'],x=c['x'],r=c['r'],T_K=c['T_K'],F_xxxx=c['F_xxxx'],support_min=support))
    if c['x']<.499:
     events.append(dict(model=model,event=c['classification'],x=1-c['x'],r=c['r'],T_K=c['T_K'],F_xxxx=c['F_xxxx'],support_min=support))
   for c in triple:events.append(dict(model=model,event='three equal-depth globally supported phases',x=c['x_a'],r=c['r'],T_K=c['T_K'],F_xxxx='',support_min=c['support_min']))
   summary['models'][model]={'center_thresholds':center,'offcenter_candidates':off,'triple_events':triple,'highest_ordinary_critical_r':max([v['r'] for v in ordinary],default=None)}
   print(model,'events',summary['models'][model],flush=True)
  csvsave('critical_and_triple_events.csv',events)
  special=[]
  for rec in summary['models'].values():
   for c in rec['center_thresholds']+rec['offcenter_candidates']+rec['triple_events']:
    special.extend(c['r']+np.array([-.003,-.001,-.0003,-.0001,.0001,.0003,.001,.003]))
  rr=np.unique(np.r_[np.linspace(.15,3.6,181),np.linspace(1.60,1.65,41),np.linspace(.46,.50,25),special])
  phase=[];spins=[];cache={}
  for model in e.MODELS:
   for r in rr:
    gaps=e.phase_gaps(model,float(r));cache[(model,float(r))]=gaps
    for j,gap in enumerate(gaps):
     a,b=gap['x_a'],gap['x_b'];fa,fb=e.derivatives(model,a,r,variable='r',order=1)[1],e.derivatives(model,b,r,variable='r',order=1)[1];sr=(fb-fa)/(b-a)
     for side,x in (('a',a),('b',b)):
      step=max(1e-5,1e-4*r)
      fxt=(-e.derivatives(model,x,r+2*step,order=1)[1]+8*e.derivatives(model,x,r+step,order=1)[1]-8*e.derivatives(model,x,r-step,order=1)[1]+e.derivatives(model,x,r-2*step,order=1)[1])/(12*step)
      fxx=e.derivatives(model,x,r,order=2)[2];dxdr=(sr-fxt)/fxx
      slope=100/dxdr if abs(dxdr)>1e-13 and not gap['censored'] else np.nan
      phase.append(dict(model=model,model_version=e.VERSION,definition_id='WM-1',definition_status='specified_equations',z=6,epsilon_J_mol=e.EPSILON,r=r,T_K=100*r,gap_id=j+1,side=side,x=x,ln_x_over_one_minus_x=logit(x),x_a=a,x_b=b,censored=bool(gap['censored']),refined=bool(gap['refined']),tangent_residual_Fx=gap['tangent_residual'],support_min_F=gap['support_min'],tangent_slope_F=gap['slope_F'],dx_dr=float(dxdr),dT_dx_K=float(slope),dT_dlogit_K=float(slope*x*(1-x))))
    for j,x in enumerate(e.spinodals(model,float(r))):spins.append(dict(model=model,model_version=e.VERSION,definition_id='WM-1',definition_status='specified_equations',z=6,epsilon_J_mol=e.EPSILON,r=r,T_K=100*r,root_index=j+1,x=x,ln_x_over_one_minus_x=logit(x),F_xx=float(e.derivatives(model,x,r,order=2)[2])))
   print(model,'phase trace done',flush=True)
  csvsave('binodal.csv',phase);csvsave('spinodal.csv',spins)
  # Save a complete model/temperature census including no-gap temperatures.
  census=[dict(model=m,r=float(r),T_K=float(100*r),gap_count=len(cache[(m,float(r))]),censored_gap_count=sum(bool(g['censored']) for g in cache[(m,float(r))]),unrefined_gap_count=sum(not bool(g['refined']) for g in cache[(m,float(r))])) for m in e.MODELS for r in rr]
  csvsave('phase_census.csv',census)
  summary['numerics']['temperature_sample_count']=len(rr);summary['numerics']['censored_gap_count']=sum(c['censored_gap_count'] for c in census)
  summary['numerics']['unrefined_uncensored_endpoint_rows']=sum(not p['censored'] and not p['refined'] for p in phase)
  summary['numerics']['resolved_tangent_max_residual']=max(p['tangent_residual_Fx'] for p in phase if p['refined'] and not p['censored'])
  summary['numerics']['sampled_support_min']=min(p['support_min_F'] for p in phase)
  # Components and lever-rule equilibrium at requested representative temperatures.
  x=e.xgrid(n=1001,tail=260);temps=[20,40,48,100,160,163,170,200,250,330];components=[]
  snapshots={}
  for model in e.MODELS:
   for T in temps:
    r=T/100;t=e.thermo(model,x,r);gaps=e.phase_gaps(model,r);eq,labels=e.convexified(model,x,r,gaps=gaps);snapshots[(model,T)]=(t,eq,labels,gaps)
    aa,ab,ba,bb=t['P']
    for i,xi in enumerate(x):
     gap=gaps[labels[i]-1] if labels[i]>0 else None;lam=(gap['x_b']-xi)/(gap['x_b']-gap['x_a']) if gap else np.nan
     components.append(dict(model=model,model_version=e.VERSION,definition_id='WM-1',definition_status='specified_equations',z=6,epsilon_J_mol=e.EPSILON,T_K=T,r=r,x=xi,ln_x_over_one_minus_x=logit(xi),g_hom_J_mol=e.EPSILON*t['F'][i],h_form_J_mol=e.EPSILON*t['H_form'][i],s_form_J_mol_K=e.R*t['S_form'][i],h_thermo_J_mol=e.EPSILON*t['H_thermo'][i],s_thermo_J_mol_K=e.R*t['S_thermo'][i],g_eq_J_mol=e.EPSILON*eq['F'][i],h_eq_J_mol=e.EPSILON*eq['H_thermo'][i],s_eq_J_mol_K=e.R*eq['S_thermo'][i],gap_id=int(labels[i]),phase_fraction_a=float(lam),equilibrium_censored=bool(gap['censored']) if gap else False,equilibrium_unrefined=not bool(gap['refined']) if gap else False,P_AA=aa[i],P_AB=ab[i],P_BA=ba[i],P_BB=bb[i],bulk_A_neighbor_residual=aa[i]+ab[i]-xi,reciprocity_residual=ab[i]-ba[i]))
  csvsave('free_energy_components_and_equilibrium.csv',components)
  # Scaling table uses model r values: epsilon changes physical T only.
  scaling=[]
  for p in phase:
   if p['censored'] or not p['refined'] or p['side']!='a':continue
   for scale in (.5,1.,2.):scaling.append(dict(model=p['model'],z=6,epsilon_J_mol=e.EPSILON*scale,epsilon_over_R_K=100*scale,r=p['r'],T_K=p['T_K']*scale,x=p['x'],x_partner=p['x_b'],gap_id=p['gap_id']))
  csvsave('epsilon_temperature_scaling.csv',scaling)
 # Figure helpers, scatter avoids incorrectly connecting separate branches/events.
 def boundary(ax,transform=lambda x:x,yt=lambda p:p['T_K'],spin=True):
  from matplotlib.lines import Line2D
  for m in e.MODELS:
   p=[v for v in phase if v['model']==m]
   curves(ax,p,lambda v:transform(v['x']),yt,COLORS[m],m)
   if spin:curves(ax,[v for v in spins if v['model']==m],lambda v:transform(v['x']),yt,COLORS[m],ls=':',lw=.8,alpha=.5)
   for ev in events:
    if ev['model']==m and ev['F_xxxx']!='' and ev['F_xxxx']>0:
     ax.scatter([transform(ev['x'])],[yt(ev)],marker='*',s=32,facecolors='white',edgecolors=COLORS[m],zorder=5)
  hh,ll=ax.get_legend_handles_labels()
  hh.extend([Line2D([],[],color='#444'),Line2D([],[],color='#888',ls=':'),Line2D([],[],marker='*',color='#444',markerfacecolor='white',ls='')]);ll.extend(['Binodal','Spinodal','Ordinary critical'])
  ax.legend(hh,ll,ncols=3);ax.set_ylabel('Temperature T (K)')
 fig,ax=plt.subplots(figsize=(7.4,5));boundary(ax);ax.set_xlabel('A mole fraction x');ax.set_xlim(0,1)
 savefig('03_phase_diagrams_linear','Global coexistence and local stability','Filled points: globally supported coexistence endpoints. Faint crosses: spinodals. Multiple gaps are retained. Censored and unrefined endpoints excluded; absence below the cutoff is not a claim of no coexistence.',['binodal.csv','spinodal.csv','phase_census.csv'])
 fig,ax=plt.subplots(figsize=(8,5));boundary(ax,logit);ax.set_xlabel(r'$u=\ln[x/(1-x)]$ (dimensionless)');ax.set_xlim(-24,24)
 savefig('04_phase_diagrams_logit','Dilute wings on the natural-logit axis','Same data and conventions as Figure 3. The composition domain is 10^-10 to 1−10^-10; all mirror compositions are explicitly exported.',['binodal.csv','spinodal.csv'])
 fig,ax=plt.subplots(figsize=(7.4,5));boundary(ax,yt=lambda p:p['r']);ax.set_xlabel('A mole fraction x');ax.set_ylabel('r = RT/ε (dimensionless)')
 savefig('05_reduced_energy_temperature','Dimensionless temperature comparison','Common energy calibration ε/R=100 K makes T=100r K. Comparing at equal r holds the contact-energy scale fixed.',['binodal.csv','spinodal.csv'])
 fig,ax=plt.subplots(figsize=(7.4,5))
 for m in e.MODELS:
  rc=summary['models'][m]['highest_ordinary_critical_r'];p=[v for v in phase if v['model']==m];curves(ax,p,lambda v:v['x'],lambda v:(v['r']-rc)/rc,COLORS[m],f'{m}: $T_c$={100*rc:.2f} K')
  for ev in events:
   if ev['model']==m and ev['F_xxxx']!='' and ev['F_xxxx']>0:ax.scatter([ev['x']],[0],marker='*',s=32,facecolors='white',edgecolors=COLORS[m],zorder=5)
 ax.set_xlabel('A mole fraction x');ax.set_ylabel(r'$t=(T-T_c)/T_c$ (dimensionless)');ax.legend(fontsize=7)
 savefig('06_each_model_critical_scaling','Comparison relative to each highest ordinary critical temperature','Tc uses the highest globally supported ordinary critical candidate. R-S and U-C have two mirrored off-center critical compositions, and other transitions; scaling does not remove topology differences.',['binodal.csv','critical_and_triple_events.csv'])
 fig,axes=plt.subplots(1,2,figsize=(10,4.5))
 from matplotlib.lines import Line2D
 for scale,style in ((.5,':'),(1.,'-'),(2.,'--')):
  for m in e.MODELS:
   p=[v for v in phase if v['model']==m and v['side']=='a']
   curves(axes[0],p,lambda v:v['T_K']*scale,lambda v:v['x'],COLORS[m],ls=style)
   if scale==1:curves(axes[1],p,lambda v:v['r'],lambda v:v['x'],COLORS[m],m)
   for ev in events:
    if ev['model']==m and ev['F_xxxx']!='' and ev['F_xxxx']>0:
     axes[0].scatter([ev['T_K']*scale],[ev['x']],marker='*',s=24,facecolors='white',edgecolors=COLORS[m],zorder=5)
     if scale==1:axes[1].scatter([ev['r']],[ev['x']],marker='*',s=24,facecolors='white',edgecolors=COLORS[m],zorder=5)
 axes[0].set_xlabel('Temperature T (K)');axes[0].set_ylabel('Left endpoint $a$ (dimensionless)')
 fig.legend(handles=[Line2D([],[],color=COLORS[m],label=m) for m in e.MODELS]+[Line2D([],[],color='#444',ls=style,label=f'energy × {c:g}') for c,style in ((.5,':'),(1.,'-'),(2.,'--'))]+[Line2D([],[],marker='*',color='#444',markerfacecolor='white',ls='',label='Ordinary critical')],fontsize=7,ncols=5,loc='upper center',bbox_to_anchor=(.5,.91))
 axes[1].set_xlabel(r'$r=RT/\epsilon$ (dimensionless)');axes[1].set_ylabel('Left endpoint $a$ (dimensionless)')
 savefig('07_epsilon_temperature_scaling','Changing the energy scale multiplies physical temperature','ε/R=50,100,200 K; all dimensionless parameters fixed. Marker sets show exact temperature-axis scaling. Right panel is their common dimensionless curve; this property follows from F(x,r) and is conditional on the chosen model form.',['epsilon_temperature_scaling.csv'])
 fig,axes=plt.subplots(2,3,figsize=(11,7))
 for ax,T in zip(axes.flat,[40,100,160,200,250,330]):
  for m in e.MODELS:
   t,eq,labels,gaps=snapshots[(m,T)];ax.plot(x,e.EPSILON*t['F'],color=COLORS[m],lw=1,label=m);equilibrium(ax,x,eq,'F',e.EPSILON,COLORS[m])
  ax.set_title(f'T = {T} K');ax.set_xlabel('x');ax.set_ylabel(r'$g$ (J mol$^{-1}$)')
 axes[0,0].legend(ncols=2)
 savefig('02_free_energy_and_convex_envelopes','Homogeneous free energy and equilibrium convex envelopes','Solid: homogeneous g. Dashed: sampled globally convexified equilibrium g. Low-temperature censored gaps use the truncated numerical domain and are flagged in CSV. All functions share zero pure-component reference.',['free_energy_components_and_equilibrium.csv'])
 fig,axes=plt.subplots(2,3,figsize=(11,6.8))
 for row,T in enumerate((100,250)):
  for m in e.MODELS:
   t,eq,_,_=snapshots[(m,T)]
   for col,(key,unit) in enumerate((('F',r'$g$ (J mol$^{-1}$)'),('H_thermo',r'$h$ (J mol$^{-1}$)'),('S_thermo',r'$s$ (J mol$^{-1}$ K$^{-1}$)'))):
    scale=e.R if col==2 else e.EPSILON;axes[row,col].plot(x,scale*t[key],color=COLORS[m],label=m);equilibrium(axes[row,col],x,eq,key,scale,COLORS[m]);axes[row,col].set_title(f'T = {T} K');axes[row,col].set_ylabel(unit);axes[row,col].set_xlabel('x')
 axes[0,0].legend(ncols=2)
 savefig('08_thermodynamic_components','Thermodynamic components and lever-rule phase averages','h=g−Tg_T and s=−g_T include total contact response. Solid: homogeneous; dashed: lever-rule equilibrium on each gap. These quantities obey g=h−Ts by construction and may differ from the formula components.',['free_energy_components_and_equilibrium.csv'])
 fig,axes=plt.subplots(2,3,figsize=(11,6.8))
 for col,T in enumerate((40,100,250)):
  for m in e.MODELS:
   t,_,_,_=snapshots[(m,T)];axes[0,col].plot(x,e.EPSILON*(t['H_thermo']-t['H_form']),c=COLORS[m],label=m);axes[1,col].plot(x,e.R*(t['S_thermo']-t['S_form']),c=COLORS[m])
  axes[0,col].set_title(f'T={T} K');axes[0,col].set_ylabel(r'$h-h_{\rm form}$ (J mol$^{-1}$)');axes[1,col].set_ylabel(r'$s-s_{\rm form}$ (J mol$^{-1}$ K$^{-1}$)');axes[1,col].set_xlabel('x')
 axes[0,0].legend(ncols=2)
 savefig('09_formula_thermodynamic_consistency','Contact components and thermodynamic derivatives','Nonzero discrepancies quantify failure of cancellation between temperature-dependent contact energy and combinatorial entropy. MF cancels exactly; these discrepancies are consequences of the specified free energies, not numerical error.',['free_energy_components_and_equilibrium.csv'])
 fig,axes=plt.subplots(2,2,figsize=(9,7))
 for T,ls in ((40,'-'),(100,'--'),(250,':')):
  for m in ('R-C','U-C'):
   t,_,_,_=snapshots[(m,T)];aa,ab,ba,bb=t['P'];label=f'{m}, {T} K';axes[0,0].plot(x,ab,c=COLORS[m],ls=ls,label=label);axes[0,1].plot(x,ab-ba,c=COLORS[m],ls=ls);axes[1,0].plot(x,aa+ab-x,c=COLORS[m],ls=ls);axes[1,1].plot(logit(x[x<=.5]),(ab/x)[x<=.5],c=COLORS[m],ls=ls)
 axes[0,0].set_ylabel(r'$P_{AB}$ (dimensionless)');axes[0,1].set_ylabel(r'$P_{AB}-P_{BA}$ (dimensionless)');axes[1,0].set_ylabel(r'$\sum_j P_{Aj}-x$ (dimensionless)');axes[1,1].set_ylabel(r'$P_{AB}/x$ (dimensionless)');axes[1,1].set_xlabel(r'$u=\ln[x/(1-x)]$, $x\leq 0.5$');axes[0,0].legend(fontsize=7.5,ncols=2)
 for a in (axes[0,0],axes[0,1],axes[1,0]):a.set_xlabel('x')
 savefig('01_contact_balance_and_dilute_limits','Contact balance and dilute conditional behavior','R closure satisfies reciprocity and both marginals. U normalization fixes center fractions but generally violates neighbor balance and reciprocity. P_AB/x is a diagnostic ratio; for R only it equals C_B|A because reciprocity holds.',['free_energy_components_and_equilibrium.csv'])
 fig,axes=plt.subplots(1,2,figsize=(10,4.5))
 for m in e.MODELS:
  p=[v for v in phase if v['model']==m and v['refined'] and not v['censored'] and v['refined'] and v['x']<.5 and np.isfinite(v['dT_dx_K'])]
  curves(axes[0],p,lambda v:v['x'],lambda v:v['dT_dx_K'],COLORS[m],m);curves(axes[1],p,lambda v:v['ln_x_over_one_minus_x'],lambda v:v['dT_dlogit_K'],COLORS[m],m)
 axes[0].set_yscale('symlog',linthresh=100);axes[0].set_xlabel('x, coexistence endpoint x<0.5');axes[0].set_ylabel(r'$dT/dx$ (K)');axes[1].set_xlabel(r'$u=\ln[x/(1-x)]$ (dimensionless)');axes[1].set_ylabel(r'$dT/du$ (K)');axes[1].set_ylim(-150,150);axes[0].legend()
 savefig('10_binodal_slopes','Coexistence slopes across composition regimes','Slopes come from differentiating both common-tangent equations: s_r=ΔF_r/Δx, dx/dr=(s_r−F_xr)/F_xx. Values at exact critical/triple events are excluded; each smooth branch is treated separately. Right view is limited to ±150 K for readable central structure; full data are in CSV.',['binodal.csv'])
 fig,axes=plt.subplots(1,2,figsize=(10,4.5))
 for m in e.MODELS:
  p=[v for v in phase if v['model']==m and not v['censored'] and v['refined'] and v['x']<.02];curves(axes[0],p,lambda v:v['x'],lambda v:v['T_K'],COLORS[m],m);curves(axes[1],p,lambda v:1/np.log(1/v['x']),lambda v:v['r'],COLORS[m],m)
 axes[0].set_xscale('log');axes[0].set_xlabel('Dilute composition x');axes[0].set_ylabel('T (K)');axes[0].legend();u=np.linspace(0,.26,100);axes[1].plot(u,6*u,c='black',lw=1,ls='--',label='MF asymptote r≈6/ln(1/x)');axes[1].set_xlabel(r'$1/\ln(1/x)$ (dimensionless)');axes[1].set_ylabel(r'$r=RT/\epsilon$ (dimensionless)');axes[1].legend(fontsize=6)
 savefig('11_dilute_wings_and_asymptote','Dilute coexistence wings and the mean-field logarithmic limit','Only resolved endpoints x<0.02. Dashed MF asymptote follows the stated regular-solution model. No shared low-temperature asymptote is imposed on the other four free energies. Domain-censored intervals are documented in phase_census.csv.',['binodal.csv','phase_census.csv'])
 fig,axes=plt.subplots(1,2,figsize=(10,4.5))
 for m in ('R-S','U-S','U-C'):
  p=[v for v in phase if v['model']==m];curves(axes[0],p,lambda v:v['x'],lambda v:v['T_K'],COLORS[m],m);curves(axes[1],p,lambda v:v['x'],lambda v:v['T_K'],COLORS[m],m)
 axes[0].set_ylim(12,75);axes[1].set_ylim(155,225)
 for ax in axes:ax.set_xlabel('x');ax.set_ylabel('T (K)');ax.legend()
 for ev in events:
  if ev['model'] in ('R-S','U-S','U-C'):
   kind='triple' if ev['event'].startswith('three') else ('critical' if ev['F_xxxx']!='' and ev['F_xxxx']>0 else 'threshold')
   positions=[ev['x'],.5,1-ev['x']] if kind=='triple' else [ev['x']]
   for ax in axes:ax.scatter(positions,[ev['T_K']]*len(positions),s=45,marker={'triple':'^','critical':'*','threshold':'D'}[kind],facecolors='white',edgecolors=COLORS[ev['model']],zorder=4)
 from matplotlib.lines import Line2D
 for ax in axes:
  hh,ll=ax.get_legend_handles_labels()
  for mk,label in [('*','Ordinary critical'),('D','Local center threshold'),('^','Three-phase composition')]:
   hh.append(Line2D([],[],marker=mk,color='#444',markerfacecolor='white',ls='',markersize=6));ll.append(label)
  ax.legend(hh,ll,fontsize=7,ncols=2)
 savefig('12_reentrance_and_offcenter_criticality','Reentrant gaps and off-center criticality','Stars denote ordinary critical candidates; diamonds mark local center thresholds or three-phase events from the event CSV. Center curvature zeros with negative fourth derivative are not reported as ordinary critical temperatures.',['binodal.csv','critical_and_triple_events.csv'])
 fig,axes=plt.subplots(2,2,figsize=(10,7))
 for ax,(ma,mb) in zip(axes.flat,(('R-S','R-C'),('U-S','U-C'),('R-S','U-S'),('R-C','U-C'))):
  for m in (ma,mb):
   p=[v for v in phase if v['model']==m];curves(ax,p,lambda v:v['x'],lambda v:v['T_K'],COLORS[m],m)
  ax.set_title(f'{ma} compared with {mb}');ax.set_xlabel('x');ax.set_ylabel('T (K)');ax.legend()
 savefig('13_pairwise_model_comparisons','Pairwise comparisons isolate the entropy and contact-renormalization effects','R-S versus R-C and U-S versus U-C vary the entropy expression at fixed contact closure. R versus U comparisons hold the entropy label fixed. These controls apply only to the explicit equations in this package.',['binodal.csv'])
 # Diagnostics for publication reporting.
 mismatch={}
 for m in e.MODELS:
  t=e.thermo(m,x,1.);mismatch[m]={'at_T100K_max_abs_h_thermo_minus_form_J_mol':float(max(abs(e.EPSILON*(t['H_thermo']-t['H_form'])))),'at_T100K_max_abs_s_thermo_minus_form_J_mol_K':float(max(abs(e.R*(t['S_thermo']-t['S_form'])))),'at_T100K_max_abs_reciprocity':float(max(abs(t['P'][1]-t['P'][2])))}
 summary['consistency']=mismatch;summary['figures']=len(manifest)
 jsave(REP/'results_summary.json',summary);jsave(FIG/'manifest.json',sorted(manifest,key=lambda f:f['id']))
 jsave(REP/'environment.json',{'python':sys.version,'platform':platform.platform(),'numpy':np.__version__,'scipy':scipy.__version__,'matplotlib':matplotlib.__version__,'execution':'python3 reproduce.py [--from-csv]','reportlab':__import__('reportlab').Version,'Pillow':__import__('PIL').__version__,'equation_set':'WM-1','external_research_used':False})
 for name in ('engine.py','build_assets.py'):
  
  if (Path(__file__).parent/name).resolve()!=(REP/name).resolve():shutil.copy2(Path(__file__).parent/name,REP/name)
 print('DONE',len(phase),'binodal rows',len(spins),'spinodal rows',len(components),'component rows',len(manifest),'figures',flush=True)
if __name__=='__main__':main()
