"""Resolution regression checks, independent WM-1 scalar arithmetic, and audit export."""
from pathlib import Path
import csv,json,collections
import numpy as np
import mpmath as mp
from scipy.special import logit,expit
import engine as e
from precision import potential,check_pair
H=Path(__file__).resolve().parent;D=H.parent/'data'
def read(name):return list(csv.DictReader((D/(name+'.csv')).open()))
phase=read('binodal');spins=read('spinodal');audit=read('sampling_resolution_audit');components=read('component_sampling_audit')
accepted=[p for p in phase if p['refined']=='True' and p['censored']=='False'];checks=[];details=[]
def check(name,error,tolerance,count):
 checks.append(dict(name=name,max_error=float(error),tolerance=tolerance,count=count,passed=bool(error<=tolerance)))
check('uncensored unrefined endpoint rows',sum(p['refined']=='False' and p['censored']=='False' for p in phase),0,len(phase))
check('accepted 75-digit endpoint error estimates',max(float(p['endpoint_error_estimate']) for p in accepted),1e-18,len(accepted))
check('accepted global support deficit',max(0,-min(float(p['support_min_F']) for p in accepted)),1e-11,len(accepted))
check('adjacent endpoint movement',np.nanmax([float(p['max_endpoint_step']) for p in audit]),.008,len(audit))
check('adjacent logit movement',np.nanmax([float(p['max_logit_step']) for p in audit]),.18,len(audit))
check('component midpoint interpolation scaled error',max(float(p['max_scaled_midpoint_error']) for p in components),2e-5,len(components))
# Independent analytic MF equations, evaluated in arbitrary precision at serialized endpoints.
with mp.workdps(60):
 errors=[]
 for p in accepted:
  if p['model']!='MF' or p['side']!='a':continue
  x=mp.mpf(p['x']);r=mp.mpf(p['r']);fx=6*(1-2*x)+r*mp.log(x/(1-x));fxx=-12+r/(x*(1-x))
  errors.append(float(abs(fx/fxx)))
 check('MF analytic binodal endpoint error estimate',max(errors),2e-13,len(errors))
 errors=[]
 for p in spins:
  if p['model']!='MF':continue
  r=mp.mpf(p['r']);x=mp.mpf(p['x']);a=(1-mp.sqrt(1-r/3))/2
  errors.append(float(min(abs(x-a),abs(x-(1-a)))))
 check('MF analytic spinodal endpoint error',max(errors),2e-11,len(errors))
summary=json.loads((H/'results_summary.json').read_text());cases=[]
for m,info in summary['models'].items():
 rc=info['highest_ordinary_critical_r'];cases.extend((m,rc-d) for d in (1e-4,1e-6,1e-7))
 for event in info['triple_events']:
  cases.extend((m,event['r']+d) for d in (-1e-6,1e-6))
cases.extend([('U-C',.68),('U-C',1.65122124627078)])
errors=[];count_error=0;slope_errors=[]
for m,r in cases:
 normal=e.phase_gaps(m,r);dense=e.phase_gaps(m,r,grid=e.xgrid(n=2801,tail=720))
 count_error+=abs(len(normal)-len(dense))
 for j,(a,b) in enumerate(zip(normal,dense)):
  good=a['refined'] and b['refined'] and not a['censored'] and not b['censored']
  err=max(abs(a['x_a']-b['x_a']),abs(a['x_b']-b['x_b'])) if good else 0
  errors.append(err)
  details.append(dict(check='grid doubling',model=m,r=r,T_K=100*r,gap=j+1,error=err,accepted_pair=good,normal_gap_count=len(normal),dense_gap_count=len(dense)))
  if not good:continue
  with mp.workdps(60):
   aa=mp.mpf(a['x_a_decimal']);bb=mp.mpf(a['x_b_decimal']);rr=mp.mpf(str(r))
   # Rebuild scalar potential for each derivative perturbation: no Jet arithmetic.
   f=lambda x,t:potential(m,t)(x)
   sr=(mp.diff(lambda t:f(bb,t),rr)-mp.diff(lambda t:f(aa,t),rr))/(bb-aa)
   for x in (aa,bb):
    exact=(sr-mp.diff(lambda t:mp.diff(lambda q:f(q,t),x),rr))/mp.diff(lambda q:f(q,rr),x,2)
    af,bf=float(aa),float(bb);xx=float(x)
    srj=(e.derivatives(m,bf,r,variable='r',order=1)[1]-e.derivatives(m,af,r,variable='r',order=1)[1])/(bf-af)
    fxr=np.imag(e.derivatives(m,xx,r+1e-25j,order=1)[1])/1e-25
    val=(srj-fxr)/e.derivatives(m,xx,r,order=2)[2]
    er=float(abs(mp.mpf(float(val))-exact)/max(1,abs(exact)));slope_errors.append(er)
    details.append(dict(check='independent 60-digit slope',model=m,r=r,T_K=100*r,x=xx,value=float(val),reference=float(exact),error=er))
 print('checked',m,r,flush=True)
check('event-neighborhood doubled-grid gap count',count_error,0,len(cases))
check('event-neighborhood doubled-grid endpoint movement',max(errors),1e-9,len(errors))
check('independent near-event slope scaled error',max(slope_errors),2e-6,len(slope_errors))
# Figure 1 uses logit midpoints and P_AB/x; check this transformed view explicitly.
rows=read('free_energy_components_and_equilibrium');xx=np.array(sorted(set(float(v['x']) for v in rows if float(v['x'])<=.5)));uu=logit(xx);xm=expit((uu[:-1]+uu[1:])/2);errors=[]
for m in ('R-C','U-C'):
 for T in (40,100,250):
  y=e.thermo(m,xx,T/100)['P'][1]/xx;ym=e.thermo(m,xm,T/100)['P'][1]/xm
  errors.append(float(max(abs(ym-(y[:-1]+y[1:])/2))))
check('Figure 1 logit ratio midpoint absolute error',max(errors),2e-4,len(errors))
# Independent midpoint probes across each saved branch, including its last interval.
groups=collections.defaultdict(list)
for p in accepted:groups[p['branch_segment']].append(p)
mid_errors=[];logit_errors=[];slope_interp=[]
for branch,rr in groups.items():
 rr.sort(key=lambda p:float(p['r']))
 inds=sorted(set(list(range(0,len(rr)-1,max(1,len(rr)//15)))+[len(rr)-2]))
 for i in inds:
  if i<0:continue
  l,h=rr[i:i+2];r=(float(l['r'])+float(h['r']))/2;m=l['model'];gaps=e.phase_gaps(m,r);j=int(l['gap_id'])-1
  if j>=len(gaps) or not gaps[j]['refined'] or gaps[j]['censored']:continue
  g=gaps[j];x=g['x_'+l['side']];a,b=g['x_a'],g['x_b']
  mid_errors.append(abs(x-(float(l['x'])+float(h['x']))/2));logit_errors.append(abs(logit(x)-(float(l['ln_x_over_one_minus_x'])+float(h['ln_x_over_one_minus_x']))/2))
  sr=(e.derivatives(m,b,r,variable='r',order=1)[1]-e.derivatives(m,a,r,variable='r',order=1)[1])/(b-a)
  dx=(sr-np.imag(e.derivatives(m,x,r+1e-25j,order=1)[1])/1e-25)/e.derivatives(m,x,r,order=2)[2]
  slope=100*x*(1-x)/dx;estimate=(float(l['dT_dlogit_K'])+float(h['dT_dlogit_K']))/2
  err=abs(slope-estimate)/max(1,abs(slope));slope_interp.append(err)
check('selected branch midpoint composition interpolation error',max(mid_errors),1e-4,len(mid_errors))
check('selected branch midpoint logit interpolation error',max(logit_errors),.005,len(logit_errors))
check('selected branch midpoint slope interpolation scaled error',max(slope_interp),.01,len(slope_interp))
result=dict(status='PASS' if all(v['passed'] for v in checks) else 'FAIL',checks=checks,scope='Finite sampled domain and selected independent midpoint/grid-doubling probes; not a proof of all possible gaps or singular limits.',cases=len(cases))
(H/'sampling_validation.json').write_text(json.dumps(result,indent=2))
keys=list(dict.fromkeys(k for d in details for k in d))
with (D/'sampling_validation.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(details)
print(json.dumps(result,indent=2));assert result['status']=='PASS'
