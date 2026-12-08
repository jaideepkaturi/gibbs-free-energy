"""Explicit provisional Gibbs mixing functions, version 1.0.

Working interpretations authorized by Jaideep on 2026-12-07; not confirmed
definitions of Eric's terminology. No external research input. x is A mole
fraction; r=RT/epsilon; epsilon is molar unlike-contact energy; z=6 default.
F=g/epsilon. All T derivatives include the contact closure response.
"""
import numpy as np
from scipy.optimize import least_squares, brentq, root
from scipy.special import expit, logit
R = 8.31446261815324
EPSILON = 100*R
MODELS = ('MF','R-S','R-C','U-S','U-C')
VERSION = 'provisional-v1.0'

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

def phase_gaps(model,r,z=6,grid=None,refine=True):
    """Global sampled convex hull followed by bounded common-tangent solves.

    Endpoint contacts with numerical domain boundaries are explicitly censored.
    The sampled support residual is a necessary numerical check, not a proof.
    """
    x=xgrid() if grid is None else grid;y=F(model,x,r,z);ix=hull_indices(x,y);out=[]
    for i,j in zip(ix[:-1],ix[1:]):
        if j-i<3 or x[j]-x[i]<1e-6:continue
        a,b=float(x[i]),float(x[j]);censored=i==0 or j==len(x)-1
        def residual(v):
            aa,bb=expit(v);fa,da=derivatives(model,aa,r,z,order=1);fb,db=derivatives(model,bb,r,z,order=1);s=(fb-fa)/(bb-aa)
            return np.array([da-s,db-s],float)
        converged=False
        if refine and not censored:
            # Bind each endpoint near its own hull seed to avoid the a=b root.
            width=b-a;lo=np.array([max(x[0],a-width*.15),max(a+width*.3,b-width*.15)])
            hi=np.array([min(a+width*.15,b-width*.3),min(x[-1],b+width*.15)])
            try:
                sol=least_squares(residual,logit([a,b]),bounds=(logit(lo),logit(hi)),xtol=2e-13,ftol=2e-13,gtol=2e-13,max_nfev=120)
                a,b=map(float,expit(sol.x));converged=bool(sol.success and max(abs(residual(sol.x)))<2e-7)
            except (ValueError,FloatingPointError):pass
        fa,fb=F(model,a,r,z),F(model,b,r,z);s=float((fb-fa)/(b-a));gap=y-(fa+s*(x-a));res=float(np.max(np.abs(residual(logit([a,b])))))
        out.append(dict(x_a=a,x_b=b,slope_F=s,tangent_residual=res,support_min=float(np.min(gap)),censored=censored,refined=converged))
    return out

def spinodals(model,r,z=6,grid=None):
    x=xgrid(n=601,tail=220) if grid is None else grid;y=derivatives(model,x,r,z,order=2)[2];out=[]
    for i in np.where(y[:-1]*y[1:]<0)[0]:
        out.append(float(brentq(lambda v:float(derivatives(model,v,r,z,order=2)[2]),x[i],x[i+1],xtol=1e-14)))
    return out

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
