"""Supplementary independent checks for E27–E28 branch derivatives; WM-1."""
from pathlib import Path
import csv,json
import numpy as np
import engine as e
here=Path(__file__).resolve().parent
out=here.parent if here.name=='reproducibility' else here.parents[2]/'outputs/eric-research-v1'
rows=[]
for model,r in [('MF',1.),('MF',2.5),('R-S',.4),('R-S',1.63),('R-C',1.),('R-C',1.8),('U-S',.4),('U-S',2.1),('U-C',1.7),('U-C',1.95)]:
 gaps=e.phase_gaps(model,r)
 delta=1e-5*r
 plus=e.phase_gaps(model,r+delta);minus=e.phase_gaps(model,r-delta)
 assert len(gaps)==len(plus)==len(minus)
 for j,g in enumerate(gaps):
  assert g['refined'] and not g['censored']
  a,b=g['x_a'],g['x_b']
  sr=(e.derivatives(model,b,r,variable='r',order=1)[1]-e.derivatives(model,a,r,variable='r',order=1)[1])/(b-a)
  for side in ('a','b'):
   x=g['x_'+side];h=max(1e-5,1e-4*r)
   def fd(step):
    fx=lambda t:e.derivatives(model,x,t,order=1)[1]
    return (-fx(r+2*step)+8*fx(r+step)-8*fx(r-step)+fx(r-2*step))/(12*step)
   fxr=fd(h);exact=np.imag(e.derivatives(model,x,r+1e-25j,order=1)[1])/1e-25
   dxdr=(sr-fxr)/e.derivatives(model,x,r,order=2)[2]
   endpoint_fd=(plus[j]['x_'+side]-minus[j]['x_'+side])/(2*delta)
   rows.append(dict(definition_id='WM-1',model=model,r=r,T_K=100*r,gap_id=j+1,side=side,x=x,F_xr=fxr,F_xr_complex_step=exact,F_xr_half_step=fd(h/2),dx_dr=dxdr,dx_dr_endpoint_difference=endpoint_fd,scaled_F_xr_error=abs(fxr-exact)/max(1,abs(exact)),scaled_step_change=abs(fxr-fd(h/2))/max(1,abs(exact)),scaled_endpoint_derivative_error=abs(dxdr-endpoint_fd)/max(1,abs(dxdr)),delta_r=delta))
checks=[]
for key,tol in [('scaled_F_xr_error',1e-8),('scaled_step_change',1e-8),('scaled_endpoint_derivative_error',2e-5)]:
 error=max(float(v[key]) for v in rows)
 checks.append(dict(name=key,max_error=error,tolerance=tol,passed=error<=tol))
result=dict(status='PASS' if all(c['passed'] for c in checks) else 'FAIL',endpoint_count=len(rows),checks=checks,scope='Selected smooth branches only; no certification at exact critical/triple events or unresolved tails.')
(out/'reproducibility/slope_validation.json').write_text(json.dumps(result,indent=2))
with (out/'data/slope_validation.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(json.dumps(result,indent=2))
assert result['status']=='PASS'
