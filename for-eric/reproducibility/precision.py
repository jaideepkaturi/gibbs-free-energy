"""High-precision evaluation of the unchanged WM-1 potentials.

Independent scalar implementation, differentiated by mpmath rather than Jet.
Newton acceptance requires an endpoint correction, not just a flat residual.
"""
import mpmath as mp

def potential(model, r, z=6):
    r=mp.mpf(str(r)); z=mp.mpf(str(z)); w=mp.exp(-1/r); K=mp.exp(2/r)-1
    def f(x):
        y=1-x; L=x*mp.log(x)+y*mp.log(y)
        if model=='MF':return z*x*y+r*L
        if model.startswith('R'):
            d=1+mp.sqrt(1+4*K*x*y);q=2*x*y/d
            aa=2*x*x*(1+2*K*y/d)/d;bb=2*y*y*(1+2*K*x/d)/d
            p=(aa,q,q,bb);H=z*q
        else:
            da=x+y*w;db=y+x*w
            p=(x*x/da,x*y*w/db,x*y*w/da,y*y/db);H=z*(p[1]+p[2])/2
        J=L if model.endswith('S') else sum(t*mp.log(t/c) for t,c in zip(p,(x,y,x,y)))
        return H+r*J
    return f

def polish(model,r,a,b,z=6,dps=50):
    """Polish a distinct tangent pair, rejecting equal-phase and unstable roots."""
    with mp.workdps(dps):
        f=potential(model,r,z);a=mp.mpf(str(a));b=mp.mpf(str(b))
        seed_a,seed_b=a,b; width=b-a
        alo=max(mp.mpf('1e-50'),a-width/4);ahi=a+width/4
        blo=b-width/4;bhi=min(1-mp.mpf('1e-50'),b+width/4)
        symmetric=abs(a+b-1)<mp.mpf('1e-8')
        if symmetric:b=1-a
        correction=mp.inf
        for iteration in range(45):
            fa,fb=f(a),f(b);da=mp.diff(f,a);db=mp.diff(f,b)
            ca,cb=mp.diff(f,a,2),mp.diff(f,b,2)
            slope=(fb-fa)/(b-a);ra=da-slope;rb=db-slope
            if symmetric:
                if ca==0:raise ValueError('zero endpoint curvature')
                step_a=-da/ca;step_b=-step_a
            else:
                J=mp.matrix([[ca+ra/(b-a),-rb/(b-a)],[ra/(b-a),cb-rb/(b-a)]])
                step_a,step_b=mp.lu_solve(J,mp.matrix([-ra,-rb]))
            correction=max(abs(step_a),abs(step_b))
            relative=max(abs(step_a)/min(a,1-a),abs(step_b)/min(b,1-b))
            if correction<mp.mpf('1e-24') and relative<mp.mpf('1e-20'):
                if ca<=0 or cb<=0:raise ValueError('unstable endpoint')
                return dict(a=float(a),b=float(b),residual=float(max(abs(ra),abs(rb))),
                            correction=float(correction),relative_correction=float(relative),
                            iterations=iteration+1,dps=dps,
                            a_decimal=mp.nstr(a,40),b_decimal=mp.nstr(b,40))
            factor=mp.mpf(1)
            for _ in range(80):
                aa=a+factor*step_a;bb=b+factor*step_b
                if alo<aa<ahi and blo<bb<bhi and aa<bb:
                    new_s=(f(bb)-f(aa))/(bb-aa)
                    new_res=max(abs(mp.diff(f,aa)-new_s),abs(mp.diff(f,bb)-new_s))
                    if new_res<=max(abs(ra),abs(rb))*mp.mpf('1.01') or new_res<mp.mpf('1e-35'):break
                factor/=2
            else:raise ValueError('Newton step failed to decrease residual')
            a,b=aa,bb
        raise ValueError('endpoint correction did not converge')

def check_pair(model,r,a_text,b_text,z=6,dps=75):
    """Independent higher-precision residual and curvature-scaled error estimate."""
    with mp.workdps(dps):
        f=potential(model,r,z);a=mp.mpf(str(a_text));b=mp.mpf(str(b_text))
        slope=(f(b)-f(a))/(b-a)
        residual=[mp.diff(f,t)-slope for t in (a,b)]
        curvature=[mp.diff(f,t,2) for t in (a,b)]
        return dict(residual=float(max(abs(v) for v in residual)),
                    estimated_x_error=float(max(abs(v/c) for v,c in zip(residual,curvature))),
                    min_curvature=float(min(curvature)))
