"""Independent analytic/numerical checks; run beside engine.py.

These checks validate the chosen functions and solver, not the physical truth
of the provisional interpretations. No external research input is used.
"""
import json,sys,math
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
import engine as e

checks=[]
def check(name,error,tol,detail=''):
 checks.append(dict(name=name,max_absolute_error=float(error),tolerance=float(tol),passed=bool(error<=tol),detail=detail))
def main():
 # Independently known algebraic functions test the automatic differentiator.
 j=e.Jet(.37,True);v=(j.log()+j.exp()+1/j).c
 exact=[np.log(.37)+np.exp(.37)+1/.37,1/.37+np.exp(.37)-1/.37**2,-1/.37**2+np.exp(.37)+2/.37**3,2/.37**3+np.exp(.37)-6/.37**4,-6/.37**4+np.exp(.37)+24/.37**5]
 check('Taylor algebra log/exp/inverse through fourth derivative',max(abs(v[k]*math.factorial(k)-exact[k]) for k in range(5)),1e-10)
 errors=[];higher=[]
 for m in e.MODELS:
  for x in (.0001,.01,.1,.37,.5,.83):
   for r in (.4,1.,1.63,2.5):
    dx=e.derivatives(m,x,r);dr=e.derivatives(m,x,r,variable='r',order=1)
    for expected,actual in ((np.imag(e.F(m,x+1e-25j,r))/1e-25,dx[1]),(np.imag(e.F(m,x,r+1e-25j))/1e-25,dr[1])):errors.append(abs(expected-actual)/max(1,abs(expected)))
    if x>=.01:
     h=1e-5;d3=(e.derivatives(m,x+h,r,order=2)[2]-e.derivatives(m,x-h,r,order=2)[2])/(2*h)
     higher.append(abs(d3-dx[3])/max(1,abs(dx[3])))
 check('First x and r derivatives versus independent complex step',max(errors),2e-12,'120 model/parameter combinations; relative error scaled by max(1,abs(reference)).')
 check('Third x derivative versus centered difference of analytic second derivative',max(higher),1e-4,'Finite-difference error dominates at x=0.01.')
 x=np.r_[np.geomspace(1e-10,.02,100),np.linspace(.02,.98,300),1-np.geomspace(1e-10,.02,100)]
 normalization=[];balance=[];reciprocity=[];odds=[];identity=[];sym=[]
 for m in e.MODELS:
  for r in (.2,.4,1.,2.,4.):
   t=e.thermo(m,x,r);aa,ab,ba,bb=t['P'];normalization.extend(abs(aa+ab+ba+bb-1));identity.extend(abs(t['F']-(t['H_thermo']-r*t['S_thermo'])));sym.extend(abs(e.F(m,x,r)-e.F(m,1-x,r)))
   if m.startswith('R'):
    balance.extend(abs(aa+ab-x));balance.extend(abs(aa+ba-x));reciprocity.extend(abs(ab-ba));odds.extend(abs(ab*ba/(aa*bb)/np.exp(-2/r)-1))
 check('Contact normalization',max(normalization),5e-15)
 check('Renormalized contact bulk marginals',max(balance),5e-15)
 check('Renormalized contact reciprocity',max(reciprocity),1e-15)
 check('Renormalized contact odds identity',max(odds),5e-14)
 check('Thermodynamic identity F=H_thermo−r*S_thermo',max(identity),3e-15)
 check('Composition symmetry',max(sym),1e-13)
 rbin=6*(1-2*.1)/np.log((1-.1)/.1)
 check('MF binodal at x=0.1: r=4.8/ln9',abs(e.derivatives('MF',.1,rbin,order=1)[1]),1e-13)
 check('MF spinodal at x=0.1: r=12*x*(1-x)=1.08',abs(e.derivatives('MF',.1,1.08,order=2)[2]),1e-13)
 tc=e.center_thresholds('MF')[0]['r'];check('MF critical r=3',abs(tc-3),1e-12)
 t=e.thermo('MF',.5,3.)
 check('MF critical free energy benchmark J/mol',abs(e.EPSILON*t['F']-(-481.7745037701385)),2e-9)
 check('MF critical enthalpy benchmark J/mol',abs(e.EPSILON*t['H_thermo']-1247.169392722986),2e-9)
 check('MF critical entropy benchmark J/mol/K',abs(e.R*t['S_thermo']-e.R*np.log(2)),2e-13)
 c=e.center_thresholds('R-C')[0];check('R-C center critical r=z/2−1=2',abs(c['r']-2),1e-12)
 rc=brentq(lambda r:r*(1-np.exp(-2/r))-6/(3*np.sqrt(3)),1.6,1.7);K=np.exp(2/rc);v=1/(2*(K-1));xc=(1-np.sqrt(1-4*v))/2
 dd=e.derivatives('R-S',xc,rc)
 check('R-S independently derived off-center critical Fxx/Fxxx',max(abs(dd[2]),abs(dd[3])),1e-10)
 # Solver convergence for dilute, multi-gap, ordinary, and near critical regimes.
 refinement=[];tangent=[];support=[];samples=[]
 for m,r in [('MF',1.),('MF',2.99),('R-S',.4),('R-S',1.63),('R-S',1.637),('R-C',1.),('R-C',1.99),('U-S',.4),('U-S',2.20),('U-C',1.7),('U-C',2.0)]:
  a=e.phase_gaps(m,r,grid=e.xgrid(n=1401,tail=360));b=e.phase_gaps(m,r,grid=e.xgrid(n=2801,tail=720))
  check(f'{m}, r={r:g}: hull gap-count refinement',abs(len(a)-len(b)),0)
  if len(a)==len(b):
   for p,q in zip(a,b):
    refinement.extend([abs(p['x_a']-q['x_a']),abs(p['x_b']-q['x_b'])]);tangent.append(q['tangent_residual']);support.append(min(0,q['support_min']))
  samples.append(dict(model=m,r=r,coarse_gaps=a,fine_gaps=b))
 check('Tangent endpoint stability under 2x grid refinement',max(refinement),3e-7)
 check('Resolved tangent residuals in refinement cases',max(tangent),2e-7)
 check('Global sampled supporting-tangent violation',max(abs(np.array(support))),1e-9)
 counts={'R-S':[(.4,2),(.5,1),(1.63,2),(1.64,0)],'U-S':[(.4,2),(.5,1),(2.23,0)],'U-C':[(1.6,1),(1.7,2),(2.01,0)]}
 for m,cases in counts.items():
  for r,k in cases:check(f'{m}, r={r:g}: expected multi-gap topology',abs(len(e.phase_gaps(m,r))-k),0)
 # Check dilute asymptotic convergence of MF, excluding endpoints not resolved.
 xx=np.array([1e-3,1e-6,1e-10]);exact=6*(1-2*xx)/np.log((1-xx)/xx);approx=6/np.log(1/xx);relative=abs(exact/approx-1)
 check('MF dilute asymptote at x=1e-10',relative[-1],1e-8)
 report={'status':'PASS' if all(c['passed'] for c in checks) else 'FAIL','checks':checks,'refinement_cases':samples,'mf_dilute_asymptote':{'x':xx.tolist(),'relative_errors':relative.tolist()},'rs_analytic_offcenter_critical':{'r':rc,'x':xc,'F_xxxx':float(dd[4])},'limitations':['Checks establish mathematical/numerical consistency of explicitly provisional functions, not confirmation of physical model definitions.','Global support is checked on a finite mirrored grid; tails below x=1e-10 and gaps narrower than the detection grid remain unresolved.','No claim of third-law behavior or physical low-temperature validity is made.']}
 target=Path(__file__).resolve().parent
 if target.name=='src':target=target.parents[2]/'outputs/eric-research-v1/reproducibility'
 def default(v):
  if isinstance(v,np.generic):return v.item()
  raise TypeError(type(v))
 (target/'validation.json').write_text(json.dumps(report,indent=2,default=default))
 lines=[f"{report['status']}: {sum(c['passed'] for c in checks)}/{len(checks)} checks passed."]
 lines.extend(f"{'PASS' if c['passed'] else 'FAIL'} | {c['name']} | error {c['max_absolute_error']:.8g} | tolerance {c['tolerance']:.8g}" for c in checks)
 (target/'validation.txt').write_text('\n'.join(lines)+'\n')
 print('\n'.join(lines))
 if report['status']!='PASS':sys.exit(1)
if __name__=='__main__':main()
