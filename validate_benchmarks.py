#!/usr/bin/env python3
"""Independent mathematical benchmarks; no third-party packages or source model fit."""
import math, json
from pathlib import Path
R=8.31446261815324
Tc=300.0
Omega=2*R*Tc

def close(a,b,atol=1e-11,rtol=1e-10):
    assert abs(a-b)<=atol+rtol*max(abs(a),abs(b)), (a,b)

def q_contact(x,w_over_t):
    K=math.exp(2*w_over_t)
    return 2*x*(1-x)/(1+math.sqrt(1+4*(K-1)*x*(1-x)))

def rb(x):
    return 2*(1-2*x)/math.log((1-x)/x)

def xbin(r):
    # Nontrivial lower branch, excluding the trivial x=1/2 root.
    lo,hi=1e-12,0.499999
    def fun(x): return r*math.log(x/(1-x))+2*(1-2*x)
    assert fun(lo)<0<fun(hi)
    for _ in range(100):
        mid=(lo+hi)/2
        if fun(mid)>0: hi=mid
        else: lo=mid
    return (lo+hi)/2

def greg(x,T):
    return R*T*(x*math.log(x)+(1-x)*math.log1p(-x))+Omega*x*(1-x)

out={'conventions':'Independent TEST models only; see THEORY.md',
     'R_J_mol_K':R,'regular_solution':{'Tc_K':Tc,'Omega_J_mol':Omega}}
qrows=[]
for x,b in [(0.5,0),(0.5,1),(0.1,1),(0.01,2),(1e-6,1)]:
    q=q_contact(x,b)
    close(q*q,math.exp(-2*b)*(x-q)*(1-x-q),atol=1e-18)
    assert 0<q<=min(x,1-x)
    P=[[x-q,q],[q,1-x-q]]
    C=[[P[0][0]/x,P[0][1]/(1-x)], [P[1][0]/x,P[1][1]/(1-x)]]
    close(C[0][0]+C[1][0],1);close(C[0][1]+C[1][1],1)
    close(x*C[0][0]+(1-x)*C[0][1],x)
    close(x*C[1][0],(1-x)*C[0][1])
    close(q,q_contact(1-x,b))
    if b==0: close(q,x*(1-x))
    if x==0.5: close(q,1/(2*(1+math.exp(b))))
    L=x*math.log(x)+(1-x)*math.log1p(-x)
    B=sum(v*math.log(v) for row in P for v in row)
    I=B-2*L
    assert I>=-1e-14
    qrows.append({'x':x,'w_over_t':b,'q':q,'C_A_given_A':C[0][0],
                  'mutual_information':I,'s_cond_over_R':-(B-L)})
out['contact_benchmarks']=qrows
rs=out['regular_solution']
rs['boundary_samples']=[{'x':x,'Tbin_over_Tc':rb(x),'Tspin_over_Tc':4*x*(1-x)} for x in [0.001,0.01,0.1,0.25,0.49]]
x=xbin(0.8)
close(x,0.1447941082560648)
close(rb(x),0.8)
rs['binodal_at_240K']={'x_low':x,'x_high':1-x}
# The symmetric tangent is horizontal and globally supports the test potential.
gco=greg(x,240)
minimum_gap=min(greg(i/10000,240)-gco for i in range(1,10000))
assert minimum_gap>=-1e-8
rs['support_test_min_sampled_gap_J_mol']=minimum_gap
s=R*math.log(2); h=Omega/4; g=greg(.5,300)
close(g,h-300*s)
step=.001
s_fd=-(greg(.5,300+step)-greg(.5,300-step))/(2*step)
close(s_fd,s,atol=1e-7)
rs['equimolar_at_Tc']={'g_J_mol':g,'h_J_mol':h,'s_J_mol_K':s}
# Ideal mixture at x=1/2: q=1/4 and entropy ln(2) per R.
close(q_contact(.5,0),.25)
close(-(2*math.log(.5)*.5), math.log(2))
expected_path=Path(__file__).with_name('benchmarks.json')
if expected_path.exists():
    expected=json.loads(expected_path.read_text())
    def compare(a,b):
        if isinstance(a,dict):
            assert a.keys()==b.keys()
            for k in a: compare(a[k],b[k])
        elif isinstance(a,list):
            assert len(a)==len(b)
            for u,v in zip(a,b): compare(u,v)
        elif isinstance(a,(int,float)): close(a,b,atol=1e-10)
        else: assert a==b
    compare(out,expected)
print(json.dumps(out,indent=2,sort_keys=True))
print('PASS: contact constraints, entropy identities, regular-solution coexistence, tangent support and thermodynamic derivative checks.')
