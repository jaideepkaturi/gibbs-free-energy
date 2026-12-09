"""Five binary-mixture potentials, equation set WM-1. See report for units and definitions."""
import numpy as np
from scipy.optimize import least_squares, brentq, root
from scipy.special import expit, logit
R = 8.31446261815324
EPSILON = 100*R
MODELS = ('MF','R-S','R-C','U-S','U-C')
VERSION = 'WM-1'

class Jet:
    """Truncated Taylor coefficients; order 4, algebraic forward differentiation."""
    def __init__(self, v, variable=False, n=4):
        self.c=[np.asarray(v)] + [np.zeros_like(np.asarray(v),dtype=float) for _ in range(n)]
        if variable: self.c[1]=np.ones_like(np.asarray(v),dtype=float)
    @classmethod
    def coeff(cls,c):
        o=cls(c[0],n=len(c)-1);o.c=c;return o
    def promote(self,b): return b if isinstance(b,Jet) else Jet(b,n=len(self.c)-1)
    def __add__(self,b):
        b=self.promote(b);return Jet.coeff([a+d for a,d in zip(self.c,b.c)])
    __radd__=__add__
    def __neg__(self):return Jet.coeff([-a for a in self.c])
    def __sub__(self,b):return self+-self.promote(b)
    def __rsub__(self,b):return self.promote(b)+-self
    def __mul__(self,b):
        b=self.promote(b);return Jet.coeff([sum(self.c[k]*b.c[n-k] for k in range(n+1)) for n in range(len(self.c))])
    __rmul__=__mul__
    def __truediv__(self,b):
        b=self.promote(b);c=[self.c[0]/b.c[0]]
        for n in range(1,len(self.c)): c.append((self.c[n]-sum(b.c[k]*c[n-k] for k in range(1,n+1)))/b.c[0])
        return Jet.coeff(c)
    def __rtruediv__(self,b):return self.promote(b)/self
    def exp(self):
        c=[np.exp(self.c[0])]
        for n in range(1,len(self.c)):c.append(sum(k*self.c[k]*c[n-k] for k in range(1,n+1))/n)
        return Jet.coeff(c)
    def log(self):
        # y'=a'/a; n*y_n is coefficient n-1 of a'/a.
        n=len(self.c)-1;d=Jet.coeff([(k+1)*self.c[k+1] for k in range(n)]+[np.zeros_like(self.c[0])]) / self
        return Jet.coeff([np.log(self.c[0])]+[d.c[k-1]/k for k in range(1,n+1)])
    def sqrt(self):return (self.log()*.5).exp()

def _log(a):return a.log() if isinstance(a,Jet) else np.log(a)
def _exp(a):return a.exp() if isinstance(a,Jet) else np.exp(a)
def _sqrt(a):return a.sqrt() if isinstance(a,Jet) else np.sqrt(a)

def components(model,x,r,z=6):
    """Returns F,H_form/eps,S_form/R and four P entries AA,AB,BA,BB."""
    L=x*_log(x)+(1-x)*_log(1-x)
    if model=='MF':
        q=x*(1-x);p=(x*x,q,q,(1-x)*(1-x));h=z*q;s=-L
    elif model.startswith('R'):
        K=_exp(2/r)-1
        d=1+_sqrt(1+4*K*x*(1-x));q=2*x*(1-x)/d
        # Algebraically x-q and 1-x-q, without subtractive dilute cancellation.
        aa=2*x*x*(1+2*K*(1-x)/d)/d
        bb=2*(1-x)*(1-x)*(1+2*K*x/d)/d
        p=(aa,q,q,bb);h=z*q
        s=-L if model.endswith('S') else -(p[0]*_log(p[0]/x)+q*_log(q/(1-x))+q*_log(q/x)+p[3]*_log(p[3]/(1-x)))
    elif model.startswith('U'):
        w=_exp(-1/r);da=x+(1-x)*w;db=x*w+1-x
        p=(x*x/da,x*(1-x)*w/db,x*(1-x)*w/da,(1-x)*(1-x)/db)
        h=z/2*(p[1]+p[2])
        s=-L if model.endswith('S') else -(p[0]*_log(p[0]/x)+p[1]*_log(p[1]/(1-x))+p[2]*_log(p[2]/x)+p[3]*_log(p[3]/(1-x)))
    else:raise ValueError(model)
    return h-r*s,h,s,p

def F(model,x,r,z=6):return components(model,x,r,z)[0]
def derivatives(model,x,r,z=6,variable='x',order=4):
    xx=Jet(x,variable=='x',order);rr=Jet(r,variable=='r',order)
    c=components(model,xx,rr,z)[0].c
    fac=(1,1,2,6,24)
    return [v*fac[k] for k,v in enumerate(c)]
def thermo(model,x,r,z=6):
    f,h,s,p=components(model,x,r,z)
    fr=derivatives(model,x,r,z,'r',1)[1]
    st=-fr;ht=f+r*st
    return dict(F=f,H_form=h,S_form=s,H_thermo=ht,S_thermo=st,P=p)

def xgrid(n=1401,tail=360,xmin=1e-10):
    left=np.unique(np.r_[np.geomspace(xmin,.02,tail),np.linspace(.02,.5,n//2+1)])
    return np.r_[left,1-left[-2::-1]]

def hull_indices(x,y):
    stack=[]
    for k in range(len(x)):
        while len(stack)>1:
            a,b=stack[-2:]
            if (y[b]-y[a])*(x[k]-x[b]) >= (y[k]-y[b])*(x[b]-x[a]):stack.pop()
            else:break
        stack.append(k)
    return np.array(stack,dtype=int)

def resolution_grid(model,r,z=6,grid=None):
    """Refine the hull/root search around known ordinary critical compositions."""
    from pathlib import Path
    import json
    from functools import lru_cache
    x=xgrid() if grid is None else np.asarray(grid)
    if z!=6:return x
    path=Path(__file__).with_name('results_summary.json')
    if not path.exists():return x
    if not hasattr(resolution_grid,'events'):
        resolution_grid.events=json.loads(path.read_text())['models']
    info=resolution_grid.events[model];rc=info['highest_ordinary_critical_r']
    if not (0<rc-r<.03):return x
    centers=[.5] if not info['offcenter_candidates'] else [v for c in info['offcenter_candidates'] for v in (c['x'],1-c['x']) if abs(c['r']-rc)<1e-6]
    additions=[]
    for xc in centers:
        offsets=np.r_[0,np.geomspace(1e-5,.08,80),np.linspace(0,.08,161)]
        additions.extend(xc+offsets);additions.extend(xc-offsets)
    a=np.asarray(additions);a=a[(a>=x[0])&(a<=x[-1])]
    xx=np.unique(np.r_[x,a,1-a]);return xx[np.r_[True,np.diff(logit(xx))>1e-9]]

def _phase_gaps_once(model,r,z=6,grid=None,refine=True):
    """Global hull seeds plus 50-digit, position-converged common tangents.

    Refined means distinct locally stable endpoints, converged Newton position
    corrections, and a supporting line on an augmented stationary-point grid.
    Censored/rejected intervals remain explicit diagnostic records.
    """
    from precision import polish,check_pair
    x=resolution_grid(model,r,z,grid);y=F(model,x,r,z);ix=hull_indices(x,y);out=[];curvature=derivatives(model,x,r,z,order=2)[2]
    for i,j in zip(ix[:-1],ix[1:]):
        if j-i<3 or x[j]-x[i]<1e-7:continue
        if not np.any(curvature[i:j+1]<-1e-12):continue
        a,b=float(x[i]),float(x[j]);censored=i==0 or j==len(x)-1
        converged=False;info={};error='';support_points=x
        if refine and not censored:
            try:
                info=polish(model,r,a,b,z);a,b=info['a'],info['b']
                independent=check_pair(model,r,info['a_decimal'],info['b_decimal'],z)
                converged=independent['estimated_x_error']<1e-18 and independent['min_curvature']>0
            except (ValueError,ZeroDivisionError,OverflowError) as ex:error=str(ex)
        fa,fb=F(model,a,r,z),F(model,b,r,z);s=float((fb-fa)/(b-a))
        # Refine stationary points of F minus the trial line, in addition to the hull grid.
        if converged:
            vals=derivatives(model,x,r,z,order=1)[1]-s
            stationary=[]
            for k in np.where(vals[:-1]*vals[1:]<0)[0]:
                try:stationary.append(brentq(lambda v:float(derivatives(model,v,r,z,order=1)[1]-s),x[k],x[k+1],xtol=5e-15))
                except ValueError:pass
            support_points=np.r_[x,stationary,a,b]
        support=float(np.min(F(model,support_points,r,z)-(fa+s*(support_points-a))))
        converged=converged and support>=-1e-11
        res=info.get('residual',float(max(abs(derivatives(model,a,r,z,order=1)[1]-s),abs(derivatives(model,b,r,z,order=1)[1]-s))))
        out.append(dict(x_a=a,x_b=b,slope_F=s,tangent_residual=res,support_min=support,censored=censored,refined=bool(converged),
                        endpoint_error_estimate=independent['estimated_x_error'] if info else float('nan'),
                        endpoint_correction=info.get('correction',float('nan')),precision_digits=info.get('dps',0),
                        x_a_decimal=info.get('a_decimal',str(a)),x_b_decimal=info.get('b_decimal',str(b)),solver_note=error))
    return out

def phase_gaps(model,r,z=6,grid=None,refine=True):
    # A sampled hull can choose the wrong topology just beside a triple event.
    # Reinsert polished contact points and rebuild it until globally supported.
    search=resolution_grid(model,r,z,grid)
    result=[]
    for pass_number in range(4):
        result=_phase_gaps_once(model,r,z,search,refine)
        for g in result:g['hull_refinement_passes']=pass_number
        bad=any(not g['refined'] and not g['censored'] for g in result)
        overlap=any(a['x_b']>b['x_a']+1e-12 for a,b in zip(result[:-1],result[1:]))
        if not refine or not (bad or overlap):break
        knots=[v for g in result for v in (g['x_a'],g['x_b'])]
        if not knots:break
        search=np.unique(np.r_[search,knots,1-np.asarray(knots)])
    return result

def spinodals(model,r,z=6,grid=None):
    # Solve on the left half in logit coordinates, then enforce exact symmetry.
    x=resolution_grid(model,r,z,xgrid(n=1201,tail=440) if grid is None else grid)
    x=x[x<=.5];y=derivatives(model,x,r,z,order=2)[2];out=[]
    for i in np.where(y[:-1]*y[1:]<0)[0]:
        u=brentq(lambda v:float(derivatives(model,expit(v),r,z,order=2)[2]),logit(x[i]),logit(x[i+1]),xtol=2e-13)
        xx=float(expit(u));out.extend([xx,1-xx])
    if abs(float(y[-1]))<1e-12:out.append(.5)
    return sorted(set(out))

def center_thresholds(model,z=6):
    rr=np.geomspace(.12,8,400);v=np.array([derivatives(model,.5,r,z,order=2)[2] for r in rr]);out=[]
    for i in np.where(v[:-1]*v[1:]<0)[0]:
        r=brentq(lambda t:derivatives(model,.5,t,z,order=2)[2],rr[i],rr[i+1],xtol=1e-13)
        out.append(dict(x=.5,r=float(r),T_K=float(100*r),F_xxxx=float(derivatives(model,.5,r,z)[4])))
    return out

def offcenter_candidates(model,z=6):
    out=[]
    def eq(v):
        x,r=expit(v[0]),np.exp(v[1]);d=derivatives(model,x,r,z)
        return [d[2],d[3]*x*(1-x)]
    for xs in (.002,.01,.03,.07,.15,.28,.4):
        for rs in (.25,.5,.8,1.,1.3,1.7,2.2,3.):
            sol=root(eq,[logit(xs),np.log(rs)],tol=1e-10)
            x,r=expit(sol.x[0]),np.exp(sol.x[1])
            if sol.success and .00000001<x<.499 and .12<r<8 and max(abs(np.array(eq(sol.x))))<1e-7:
                if not any(abs(x-c['x'])<1e-6 and abs(r-c['r'])<1e-6 for c in out):
                    f4=float(derivatives(model,x,r,z)[4]);out.append(dict(x=float(x),r=float(r),T_K=float(100*r),F_xxxx=f4))
    return sorted(out,key=lambda a:a['r'])

def convexified(model,x,r,z=6,gaps=None):
    t=thermo(model,x,r,z);out={k:np.asarray(t[k]).copy() for k in ('F','H_thermo','S_thermo')};phase=np.zeros_like(np.asarray(x),int)
    gaps=phase_gaps(model,r,z) if gaps is None else gaps
    for k,gap in enumerate(gaps,1):
        a,b=gap['x_a'],gap['x_b'];inside=(x>=a)&(x<=b);w=(b-x[inside])/(b-a);ta=thermo(model,a,r,z);tb=thermo(model,b,r,z)
        for key in out:out[key][inside]=w*ta[key]+(1-w)*tb[key]
        phase[inside]=k
    return out,phase
