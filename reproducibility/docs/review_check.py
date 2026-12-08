import math
N=4
class J:
 def __init__(self,v):self.c=([v]+[0.]*N) if isinstance(v,(float,int)) else v
 def __add__(a,b):
  b=b if isinstance(b,J) else J(b);return J([u+v for u,v in zip(a.c,b.c)])
 __radd__=__add__
 def __neg__(a):return J([-v for v in a.c])
 def __sub__(a,b):return a+-asj(b)
 def __rsub__(a,b):return asj(b)+-a
 def __mul__(a,b):
  b=asj(b);return J([sum(a.c[j]*b.c[i-j] for j in range(i+1)) for i in range(N+1)])
 __rmul__=__mul__
 def inv(a):
  c=[1/a.c[0]]
  for n in range(1,N+1):c.append(-sum(a.c[k]*c[n-k] for k in range(1,n+1))/a.c[0])
  return J(c)
 def __truediv__(a,b):return a*asj(b).inv()
 def __rtruediv__(a,b):return asj(b)*a.inv()
 def log(a):
  d=(a-a.c[0])/a.c[0];p=J(1);res=J(math.log(a.c[0]))
  for k in range(1,N+1):p=p*d;res=res+p*((-1)**(k+1)/k)
  return res
 def derivative(a,n):return a.c[n]*math.factorial(n)
def asj(v):return v if isinstance(v,J) else J(v)
def model(x,r,z=6,corrected=True):
 x=J([x,1,0,0,0]);y=1-x;w=math.exp(-1/r);da=x+y*w;db=y+x*w;ca=y*w/da;cb=x*w/db;h=(x*ca+y*cb)/2
 def negent(c):return c*c.log()+(1-c)*(1-c).log()
 S=x*negent(ca)+y*negent(cb) if corrected else x*x.log()+y*y.log()
 return z*h+r*S

def newton(x,r,c=True):
 for _ in range(30):
  j=model(x,r,corrected=c);f=j.derivative(2);g=j.derivative(3);g4=j.derivative(4);h=1e-5
  jt=model(x,r+h,corrected=c);jb=model(x,r-h,corrected=c)
  ft=(jt.derivative(2)-jb.derivative(2))/(2*h);gt=(jt.derivative(3)-jb.derivative(3))/(2*h)
  det=g*gt-ft*g4
  dx=(-f*gt+ft*g)/det;dr=(-g*g+g4*f)/det
  x+=dx;r+=dr
  if abs(dx)+abs(dr)<1e-13:break
 return x,r,model(x,r,corrected=c).c
if __name__=='__main__':
 print('UC critical',newton(.156,2))
 for r in [.5357187167428932,1.2277069621305676]:print('UC central',r,model(.5,r).derivative(2),model(.5,r).derivative(4))
 print('US main',model(.5,2.221509354607142,corrected=False).derivative(4))

def point(U,r,corrected):
 x=math.exp(U)/(1+math.exp(U));y=1-x;w=math.exp(-1/r);da=x+y*w;db=y+x*w;v=x*y;Q=w+(1-w)**2*v
 H=w*(1+w)*v/(2*Q);Hp=(1-2*x)*w*w*(1+w)/(2*Q*Q)
 L=x*math.log(x)+y*math.log(y);Lp=U
 if corrected:
  sa=x/da*(math.log(x)-math.log(da))+y*w/da*(math.log(y)-1/r-math.log(da))
  sb=x*w/db*(math.log(x)-1/r-math.log(db))+y/db*(math.log(y)-math.log(db))
  L=x*sa+y*sb
  Lp=sa-sb-x*(-U-1/r)*w/(da*da)+y*(U-1/r)*w/(db*db)
 return x,6*H+r*L,6*Hp+r*Lp

def bis(f,a,b):
 fa=f(a)
 for _ in range(70):
  c=(a+b)/2;fc=f(c)
  if fa*fc>0:a=c;fa=fc
  else:b=c
 return (a+b)/2

def minima(r,c):
 us=[-100+i*100/1000 for i in range(1000)];rs=[]
 for a,b in zip(us[:-1],us[1:]):
  if point(a,r,c)[2]*point(b,r,c)[2]<0:
   U=bis(lambda U:point(U,r,c)[2],a,b);rs.append((U,*point(U,r,c)[:2]))
 return rs
if __name__=='__main__':
 for c,lo,hi in [(False,.4,.5),(True,1.6,1.8)]:
  def equal(r):return minima(r,c)[0][2]-point(0,r,c)[1]
  r=bis(equal,lo,hi);print('U triple',c,r,minima(r,c),'center',point(0,r,c)[1])
 for c in [False,True]:
  for x,r in [(.2,2.),(.45,1.3)]:
   U=math.log(x/(1-x));a=point(U,r,c);b=model(x,r,corrected=c);print('check',c,x,r,a[1]-b.c[0],a[2]-b.derivative(1))
