"""Validate teaching algebra, examples, equation/figure coverage and retained research data."""
from pathlib import Path
import json,sys,hashlib,math
import numpy as np
HERE=Path(__file__).resolve().parent;OUT=HERE.parent;REF=OUT/'reference/eric-report'
sys.path.insert(0,str(REF/'reproducibility'));import engine as e
checks=[]
def check(name,ok,detail=None):
 checks.append(dict(name=name,passed=bool(ok),detail=detail));assert ok,(name,detail)
def near(name,actual,expected,tol=1e-9):check(name,np.max(np.abs(np.asarray(actual)-np.asarray(expected)))<tol,dict(actual=np.asarray(actual).tolist(),expected=np.asarray(expected).tolist(),absolute_tolerance=tol))
near('Ten-site equimolar arrangement count',math.comb(10,5),252)
near('MF worked h at equimolar composition',6*e.EPSILON/4,1247.169392722986)
near('MF worked s at equimolar composition',e.R*np.log(2),5.763146321643979)
near('MF worked g at 100K',6*e.EPSILON/4-100*e.R*np.log(2),670.8547605585881,tol=1e-6)
near('MF worked g at 300K',e.EPSILON*e.F('MF',.5,3),-481.774503770208,tol=1e-9)
near('MF binodal benchmark at x .1',4.8/np.log(9),2.18457414390441,tol=1e-12)
near('MF spinodal benchmark at x .1',12*.1*.9,1.08,tol=1e-12)
near('MF200K spinodal example',(1-np.sqrt(1-4*2/12))/2,.21132486540518713,tol=1e-12)
near('Lever-rule worked example',(.9-.3)/(.9-.1),.75,tol=1e-12)
near('Logit worked example',np.log(.01/.99),-4.59511985013459,tol=1e-12)
w=np.exp(-1);near('Equimolar reciprocal q',w/(2*(1+w)),.13447071068499755,tol=1e-12)
# Check probability-matrix example, center and off-center derivatives at several states.
for x,r in [(.2,1.),(.13,.7),(.37,2.1)]:
 w=np.exp(-1/r);K=np.exp(2/r);v=x*(1-x);D=np.sqrt(1+4*(K-1)*v)
 q=2*v/(1+D);ZA=x+(1-x)*w;ZB=1-x+x*w
 AA=x*x/ZA;AB=(1-x)*x*w/ZB;BA=x*(1-x)*w/ZA;BB=(1-x)**2/ZB
 near(f'U central columns x={x},r={r}',[AA+BA,AB+BB],[x,1-x],tol=1e-12)
 Q=AB+BA;MA=AA+AB
 J=MA*np.log(x)+(1-MA)*np.log(1-x)-x*np.log(ZA)-(1-x)*np.log(ZB)-Q/r
 Jdirect=AA*np.log(AA/x)+BA*np.log(BA/x)+AB*np.log(AB/(1-x))+BB*np.log(BB/(1-x))
 near(f'U collected J identity x={x},r={r}',J,Jdirect,tol=1e-12)
 fx2=-2*6*K/D**3+r/v;fx3=(1-2*x)*(12*6*K*(K-1)/D**5-r/v**2)
 dd=e.derivatives('R-S',x,r,order=3)
 near(f'R-S analytic second and third derivatives x={x},r={r}',[fx2,fx3],[dd[2],dd[3]],tol=2e-10)
for r in [.5,1.,2.]:
 w=np.exp(-1/r)
 R_Jxx=4*w+4*w/r;U_Jxx=16*w/(1+w)**2+32*w*w/(r*(1+w)**3)
 near(f'R centered entropy curvature r={r}',e.derivatives('R-C',.5,r,order=2)[2],-12*w+r*R_Jxx,tol=1e-11)
 near(f'U centered entropy curvature r={r}',e.derivatives('U-C',.5,r,order=2)[2],-16*6*w*w/(1+w)**3+r*U_Jxx,tol=1e-11)
# All mathematical lines from the research report must appear verbatim.
source=json.loads((REF/'report/equation_manifest.json').read_text());manifest=json.loads((OUT/'guide/equation_manifest.json').read_text());actual=[r for r in manifest if r['group'].startswith('E_')]
check('All 69 research mathematical lines retained',len(actual)==len(source)==69)
check('Every research line matches its source',sorted((r['group'][2:],r['latex']) for r in actual)==sorted((r['group'],r['latex']) for r in source))
coverage=json.loads((OUT/'guide/equation_coverage.json').read_text());check('All 30 equation groups explained',coverage['complete'] and len(coverage['research_groups'])==30)
check('All 14 research figures included once',coverage['research_figures']==list(range(1,15)))
check('All 8 teaching schematics included',len(set(coverage['schematics']))==8)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for p in sorted((OUT/'data').glob('*.csv')):check('Research data unchanged: '+p.name,sha(p)==sha(REF/'data'/p.name))
for p in sorted((OUT/'figures').glob('*')):
 if p.is_file():check('Research figure unchanged: '+p.name,sha(p)==sha(REF/'figures'/p.name))
record=dict(status='PASS',checks=checks,passed=len(checks),research_lines=69,research_equation_groups=30,research_figures=14,teaching_schematics=8)
(HERE/'learning_validation.json').write_text(json.dumps(record,indent=2));print(json.dumps({k:v for k,v in record.items() if k!='checks'},indent=2))
