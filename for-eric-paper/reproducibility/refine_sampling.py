"""Regenerate report data with position-accurate tangents and adaptive sampling."""
from pathlib import Path
import csv,json,math,time
import numpy as np
from scipy.special import logit
import engine as e
HERE=Path(__file__).resolve().parent;OUT=HERE.parent;DATA=OUT/'data'
summary=json.loads((HERE/'results_summary.json').read_text())
def read(name):return list(csv.DictReader((DATA/name).open()))
def save(name,rows):
 if not rows:return
 keys=list(dict.fromkeys(k for row in rows for k in row))
 with (DATA/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)
def dump(name,obj):(HERE/name).write_text(json.dumps(obj,indent=2,default=lambda v:float(v) if isinstance(v,np.generic) else v))
legacy=read('binodal.csv');legacy_census=read('phase_census.csv')
# Saved independently of the rewritten production data, for exact restart/review.
legacy_path=HERE/'legacy_v3_binodal.json'
if legacy_path.exists():legacy=json.loads(legacy_path.read_text())
else:dump(legacy_path.name,legacy)
base_file=HERE/'sampling_base_temperatures.json'
base_r=json.loads(base_file.read_text()) if base_file.exists() else sorted(set(float(p['r']) for p in legacy_census))
if not base_file.exists():dump(base_file.name,base_r)
phase=[];spins=[];census=[];interval_audit=[];legacy_changes=[];all_cache={}
X_TOL=.008;U_TOL=.18;MID_X_TOL=1e-4;MID_U_TOL=.005
for model in e.MODELS:
 start=time.time();cache={};info=summary['models'][model];rc=info['highest_ordinary_critical_r']
 cuts=sorted(set([v['r'] for v in info['center_thresholds']+info['offcenter_candidates']+info['triple_events']]))
 def region(r):return int(np.searchsorted(cuts,r))
 def calc(r):
  r=float(r)
  if r not in cache:
   cache[r]={'gaps':e.phase_gaps(model,r),'spins':e.spinodals(model,r)}
  return cache[r]
 def signature(q):return tuple((g['censored'],g['refined']) for g in q['gaps'])
 def endpoints(q):return np.array([v for g in q['gaps'] if g['refined'] and not g['censored'] for v in (g['x_a'],g['x_b'])])
 # Bracket every event on both sides; actual critical/triple events have a separate table.
 anchors=base_r+[float(v+d) for v in cuts for d in np.r_[-np.geomspace(1e-7,.02,35),np.geomspace(1e-7,.02,35)] if .15<v+d<3.6]
 anchors=sorted(set(round(v,14) for v in anchors if all(abs(v-c)>1e-10 for c in cuts)))
 for r in anchors:calc(r)
 pending=[(lo,hi) for lo,hi in zip(anchors[:-1],anchors[1:])]
 for iteration in range(16):
  next_pending=[]
  for lo,hi in pending:
   if region(lo)!=region(hi) or hi-lo<2e-8:continue
   left,right=cache[lo],cache[hi]
   split=False
   if signature(left)!=signature(right) or len(left['spins'])!=len(right['spins']):
    split=hi-lo>2e-6
   else:
    a,b=endpoints(left),endpoints(right);sa,sb=np.array(left['spins']),np.array(right['spins'])
    if len(a)==0 and len(sa)==0:continue
    motion=max(np.max(abs(b-a)) if len(a) else 0,np.max(abs(sb-sa)) if len(sa) else 0)
    u_motion=np.max(abs(logit(b)-logit(a))) if len(a) else 0
    split=motion>X_TOL or u_motion>U_TOL
    if not split:
     mid=(lo+hi)/2;q=calc(mid)
     if signature(q)!=signature(left) or len(q['spins'])!=len(sa):split=hi-lo>2e-6
     else:
      c=endpoints(q);sc=np.array(q['spins'])
      err=max(np.max(abs(c-(a+b)/2)) if len(c) else 0,np.max(abs(sc-(sa+sb)/2)) if len(sc) else 0)
      uerr=np.max(abs(logit(c)-(logit(a)+logit(b))/2)) if len(c) else 0
      split=err>MID_X_TOL or uerr>MID_U_TOL
   if split:
    mid=(lo+hi)/2;calc(mid);next_pending.extend([(lo,mid),(mid,hi)])
  print(model,'adaptive round',iteration+1,'evaluated',len(cache),'pending',len(next_pending),flush=True)
  pending=next_pending
  if not pending:break
 # A final audit uses the stored midpoint values for intervals whose midpoint was sampled.
 grid=sorted(cache)
 for k,r in enumerate(grid):
  q=cache[r];gaps=q['gaps'];region_id=region(r)
  census.append(dict(model=model,r=r,T_K=100*r,gap_count=len(gaps),censored_gap_count=sum(g['censored'] for g in gaps),unrefined_gap_count=sum(not g['refined'] for g in gaps),definition_id='WM-1',run_id='wm1-resolution-v4'))
  for j,g in enumerate(gaps):
   a,b=g['x_a'],g['x_b'];sr=(e.derivatives(model,b,r,variable='r',order=1)[1]-e.derivatives(model,a,r,variable='r',order=1)[1])/(b-a)
   for side,x in [('a',a),('b',b)]:
    fxr=float(np.imag(e.derivatives(model,x,r+1e-25j,order=1)[1])/1e-25)
    fxx=float(e.derivatives(model,x,r,order=2)[2]);dxdr=float((sr-fxr)/fxx) if fxx!=0 else np.nan
    accepted=g['refined'] and not g['censored'];slope=100/dxdr if accepted and abs(dxdr)>1e-13 else np.nan
    phase.append(dict(model=model,model_version='WM-1',z=6,epsilon_J_mol=e.EPSILON,r=r,T_K=100*r,gap_id=j+1,side=side,x=x,ln_x_over_one_minus_x=float(logit(x)),x_a=a,x_b=b,censored=g['censored'],refined=g['refined'],tangent_residual_Fx=g['tangent_residual'],support_min_F=g['support_min'],tangent_slope_F=g['slope_F'],dx_dr=dxdr if accepted else np.nan,dT_dx_K=slope,dT_dlogit_K=slope*x*(1-x),definition_id='WM-1',run_id='wm1-resolution-v4',branch_segment=f'{model}:region{region_id}:gaps{len(gaps)}:gap{j+1}:{side}',endpoint_error_estimate=g['endpoint_error_estimate'],endpoint_correction=g['endpoint_correction'],precision_digits=g['precision_digits'],hull_refinement_passes=g['hull_refinement_passes'],x_a_decimal=g['x_a_decimal'],x_b_decimal=g['x_b_decimal'],solver_note=g['solver_note']))
  for j,x in enumerate(q['spins']):spins.append(dict(model=model,model_version='WM-1',z=6,epsilon_J_mol=e.EPSILON,r=r,T_K=100*r,root_index=j+1,x=x,ln_x_over_one_minus_x=float(logit(x)),F_xx=float(e.derivatives(model,x,r,order=2)[2]),definition_id='WM-1',run_id='wm1-resolution-v4',branch_segment=f'{model}:region{region_id}:roots{len(q["spins"])}:root{j+1}'))
 for lo,hi in zip(grid[:-1],grid[1:]):
  l,h=cache[lo],cache[hi];a,b=endpoints(l),endpoints(h)
  same=region(lo)==region(hi) and signature(l)==signature(h) and len(a)==len(b)
  interval_audit.append(dict(model=model,r_left=lo,r_right=hi,delta_T_K=100*(hi-lo),same_topology_and_status=same,max_endpoint_step=float(max(abs(b-a))) if same and len(a) else np.nan,max_logit_step=float(max(abs(logit(b)-logit(a)))) if same and len(a) else np.nan,status='resolved branch' if same else 'event or cutoff/status boundary'))
 for row in legacy:
  if row['model']!=model:continue
  rr=float(row['r']);q=calc(rr);x=float(row['x']);side=row['side'];candidates=[g for g in q['gaps'] if g['refined'] and not g['censored']]
  if candidates:
   g=min(candidates,key=lambda g:abs(g['x_'+side]-x));new=g['x_'+side]
   legacy_changes.append(dict(model=model,T_K=float(row['T_K']),side=side,old_x=x,new_x=new,absolute_change=abs(new-x),old_refined=row['refined'],old_censored=row['censored'],new_refined=True))
 all_cache[model]=cache
 save('binodal.csv',phase);save('spinodal.csv',spins);save('phase_census.csv',census);save('sampling_resolution_audit.csv',interval_audit);save('v3_endpoint_comparison.csv',legacy_changes)
 dump('sampling_progress.json',dict(completed_model=model,phase_rows=len(phase),spinodal_rows=len(spins),elapsed_model_seconds=time.time()-start,status='phase scan checkpoint'))
 print(model,'saved',len(cache),'temperatures; seconds',time.time()-start,flush=True)
# Scaling is exact, with branch labels propagated to every energy scale.
scaling=[]
for p in phase:
 if not p['refined'] or p['censored'] or p['side']!='a':continue
 for c in (.5,1.,2.):scaling.append(dict(model=p['model'],z=6,epsilon_J_mol=e.EPSILON*c,epsilon_over_R_K=100*c,r=p['r'],T_K=p['T_K']*c,x=p['x'],x_partner=p['x_b'],gap_id=p['gap_id'],branch_segment=p['branch_segment'],definition_id='WM-1',run_id='wm1-resolution-v4'))
save('epsilon_temperature_scaling.csv',scaling)
# Every component plot shares an enriched grid containing exact coexistence endpoints.
temps=[20,40,48,100,160,163,170,200,250,330];snapshot_gaps={};knots=[]
for m in e.MODELS:
 for T in temps:
  g=e.phase_gaps(m,T/100);snapshot_gaps[(m,T)]=g
  knots.extend(v for gap in g for v in (gap['x_a'],gap['x_b']))
x=np.unique(np.r_[e.xgrid(n=1401,tail=360),knots])
component_audit=[]
def observed(m,T,xx):
 t=e.thermo(m,xx,T/100);eq,labels=e.convexified(m,xx,T/100,gaps=snapshot_gaps[(m,T)])
 aa,ab,ba,bb=t['P']
 values=[t[k] for k in ('F','H_thermo','S_thermo','H_form','S_form')]+[eq[k] for k in ('F','H_thermo','S_thermo')]+[aa,ab,ba,bb,ab-ba,aa+ab-xx]
 return np.array(values),t,eq,labels
for iteration in range(6):
 mid=(x[:-1]+x[1:])/2;bad=np.zeros(len(mid),bool);worst=0
 for m in e.MODELS:
  for T in temps:
   vals,_,_,_=observed(m,T,x);vm,_,_,_=observed(m,T,mid)
   err=np.max(abs(vm-(vals[:,:-1]+vals[:,1:])/2)/np.maximum(1,abs(vm)),axis=0)
   bad|=err>2e-5;worst=max(worst,float(max(err)))
 print('component grid',len(x),'round',iteration+1,'max scaled midpoint error',worst,'add',int(sum(bad)),flush=True)
 if not np.any(bad):break
 x=np.unique(np.r_[x,mid[bad]])
components=[]
for model in e.MODELS:
 for T in temps:
  vals,t,eq,labels=observed(model,T,x);mid=(x[:-1]+x[1:])/2;vm,*_=observed(model,T,mid)
  error=float(np.max(abs(vm-(vals[:,:-1]+vals[:,1:])/2)/np.maximum(1,abs(vm))))
  component_audit.append(dict(model=model,T_K=T,composition_nodes=len(x),max_scaled_midpoint_error=error,tolerance=2e-5,passed=error<=2e-5))
  gaps=snapshot_gaps[(model,T)];aa,ab,ba,bb=t['P']
  for i,xi in enumerate(x):
   gap=gaps[labels[i]-1] if labels[i]>0 else None;lam=(gap['x_b']-xi)/(gap['x_b']-gap['x_a']) if gap else np.nan
   eqbad=gap and not gap['censored'] and not gap['refined']
   components.append(dict(model=model,model_version='WM-1',definition_id='WM-1',z=6,epsilon_J_mol=e.EPSILON,T_K=T,r=T/100,x=xi,ln_x_over_one_minus_x=float(logit(xi)),g_hom_J_mol=e.EPSILON*t['F'][i],h_form_J_mol=e.EPSILON*t['H_form'][i],s_form_J_mol_K=e.R*t['S_form'][i],h_thermo_J_mol=e.EPSILON*t['H_thermo'][i],s_thermo_J_mol_K=e.R*t['S_thermo'][i],g_eq_J_mol=np.nan if eqbad else e.EPSILON*eq['F'][i],h_eq_J_mol=np.nan if eqbad else e.EPSILON*eq['H_thermo'][i],s_eq_J_mol_K=np.nan if eqbad else e.R*eq['S_thermo'][i],gap_id=int(labels[i]),phase_fraction_a=float(lam),equilibrium_censored=bool(gap['censored']) if gap else False,equilibrium_unrefined=not bool(gap['refined']) if gap else False,P_AA=aa[i],P_AB=ab[i],P_BA=ba[i],P_BB=bb[i],bulk_A_neighbor_residual=aa[i]+ab[i]-xi,reciprocity_residual=ab[i]-ba[i],run_id='wm1-resolution-v4'))
save('free_energy_components_and_equilibrium.csv',components);save('component_sampling_audit.csv',component_audit)
summary['numerics'].update(dict(temperature_sample_count_by_model={m:sum(c['model']==m for c in census) for m in e.MODELS},temperature_sample_count=len(census),composition_snapshot_nodes=len(x),censored_gap_count=sum(c['censored_gap_count'] for c in census),unrefined_uncensored_endpoint_rows=sum(not p['censored'] and not p['refined'] for p in phase),resolved_tangent_max_residual=max(p['tangent_residual_Fx'] for p in phase if p['refined'] and not p['censored']),sampled_support_min=min(p['support_min_F'] for p in phase),solver='50-digit position-converged tangents; independent 75-digit residual/curvature check',sampling='event-separated adaptive temperature refinement; midpoint checks for phase and component curves'))
dump('results_summary.json',summary);dump('sampling_progress.json',dict(status='data generation complete',phase_rows=len(phase),spinodal_rows=len(spins),component_rows=len(components)))
print('DATA COMPLETE',len(phase),len(spins),len(components),flush=True)
