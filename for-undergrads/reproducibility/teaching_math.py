"""Additional derivation steps, using the notation of the Eric report."""
DERIVATIONS={
'fundamental':[r'g=h-Ts,\qquad \Delta g=\Delta h-T\Delta s\quad(T\ {\rm fixed})',r'x=\frac{N_A}{N_A+N_B},\qquad y=1-x,\qquad N=N_A+N_B'],
'scales':[r'RT=(8.31446261815324\ {\rm J\ mol^{-1}K^{-1}})T',r'r=\frac{RT}{\epsilon},\qquad w=e^{-\epsilon/(RT)}=e^{-1/r}',r'T=100\ {\rm K}:\quad r=1,\quad w=e^{-1}=0.3678794412'],
'logs':[r'\ln(ab)=\ln a+\ln b,\quad \ln(a^n)=n\ln a,\quad \ln(e^a)=a',r'\ln(1)=0,\quad \ln(1/2)=-\ln2=-0.6931471806'],
'counting':[r'W=\frac{N!}{N_A!N_B!},\qquad S_{\rm total}=k_B\ln W,\qquad R=N_{\rm Av}k_B',r'\ln(N!)\simeq N\ln N-N',r'\ln W\simeq-N[x\ln x+y\ln y]=-NL',r's_S=\frac{S_{\rm total}}{N/N_{\rm Av}}=-RL'],
'conditional':[r'C_{A\mid A}+C_{B\mid A}=1,\quad C_{A\mid B}+C_{B\mid B}=1',r'P_{AA}+P_{BA}=x,\quad P_{AB}+P_{BB}=y',r'P_{AA}+P_{AB}=x\quad{\rm (bulk\ neighbor\ balance)}'],
'rquadratic':[r'q^2=w^2(x-q)(y-q)=w^2(xy-q+q^2)',r'(K-1)q^2+q-xy=0,\qquad K=w^{-2}',r'q=\frac{-1+\sqrt{1+4(K-1)xy}}{2(K-1)}=\frac{2xy}{1+D}',r'r\to\infty:\quad w\to1,\quad K\to1,\quad q\to xy'],
'equimolar':[r'x=y=\frac12:\quad q=\frac{w}{2(1+w)},\quad C_{B\mid A}=C_{A\mid B}=\frac{w}{1+w}',r'r=1:\quad q=0.1344707107,\quad C_{B\mid A}=0.2689414214'],
'entropy_identity':[r'\ln P_{ij}=\ln x_j+\ln C_{i\mid j}',r'B=\sum_j x_j\ln x_j\sum_i C_{i\mid j}+\sum_{ij}P_{ij}\ln C_{i\mid j}=L+J',r'I_R=\sum_{ij}P^R_{ij}\ln\frac{P^R_{ij}}{x_ix_j}=B_R-2L',r's_C^R=s_S-RI_R\leq s_S'],
'bondenergy':[r'N_{\rm bonds}=\frac{Nz}{2},\qquad h_{\rm form}=\frac{z\epsilon}{2}(P_{AB}+P_{BA})',r'P^{\rm MF}_{AB}=P^{\rm MF}_{BA}=xy,\qquad h_{\rm MF}=z\epsilon xy'],
'mfwork':[r'x=y=1/2:\quad h_{\rm MF}=\frac{z\epsilon}{4},\quad s_{\rm MF}=R\ln2',r'\frac{g_{\rm MF}}{\epsilon}=\frac{z}{4}-r\ln2',r'T=100\ {\rm K}:\quad F_{\rm MF}=1.5-\ln2=0.8068528194'],
'derivatives':[r'g_x=\lim_{d\to0}\frac{g(x+d)-g(x)}{d},\qquad F_r=\left(\frac{\partial F}{\partial r}\right)_x',r'\frac{d}{dx}(x\ln x)=\ln x+1,\qquad\frac{d}{dx}(y\ln y)=-(\ln y+1)',r'L_x=\ln\frac{x}{y},\qquad L_{xx}=\frac1x+\frac1y=\frac1{xy}'],
'leverderive':[r'\bar x=\lambda a+(1-\lambda)b',r'\lambda=\frac{b-\bar x}{b-a},\qquad1-\lambda=\frac{\bar x-a}{b-a}',r'g_{\rm split}(\bar x)=\lambda g(a)+(1-\lambda)g(b)',r'a=0.1,\quad b=0.9,\quad\bar x=0.3:\quad\lambda=0.75'],
'muderive':[r'G=n g(x),\qquad n=n_A+n_B,\qquad x=n_A/n',r'\left(\frac{\partial x}{\partial n_A}\right)_{n_B}=\frac{1-x}{n},\qquad\left(\frac{\partial x}{\partial n_B}\right)_{n_A}=-\frac{x}{n}',r'\mu_A=\left(\frac{\partial G}{\partial n_A}\right)_{T,p,n_B},\qquad\mu_B=\left(\frac{\partial G}{\partial n_B}\right)_{T,p,n_A}'],
'localtest':[r'\frac{g(x+d)+g(x-d)}{2}=g(x)+\frac12g_{xx}(x)d^2+O(d^4)',r'g_{xx}<0\ \Longrightarrow\ \frac{g(x+d)+g(x-d)}2<g(x)\quad(d\ {\rm small})'],
'mfcritical':[r'F_{xx}(1/2)=-2z+4r,\qquad F_{xx}(1/2)=0\ \Longrightarrow\ r_c=z/2',r'F_{xxx}=r\left(-\frac1{x^2}+\frac1{y^2}\right),\qquad F_{xxxx}=2r\left(\frac1{x^3}+\frac1{y^3}\right)',r'F_{xxxx}(1/2)=32r>0\quad(r>0)',r'r=2,\ z=6:\quad x_{\rm sp}=\frac{1\pm\sqrt{1-4r/(2z)}}2=0.2113248654,\ 0.7886751346'],
'logitderive':[r'\frac{du}{dx}=\frac1x+\frac1{1-x}=\frac1{x(1-x)},\qquad\frac{dx}{du}=x(1-x)',r'x=0.01:\ u=\ln(1/99)=-4.595119850,\qquad x=1/2:\ u=0'],
'scalingderive':[r'g(x,T;\epsilon,z)=\epsilon F\!\left(x,\frac{RT}{\epsilon},z\right)',r'\epsilon\to c\epsilon,\quad T\to cT:\quad r\to r,\quad g\to cg',r'T_c=\frac{\epsilon}{R}r_c,\qquad \frac{T-T_c}{T_c}=\frac{r-r_c}{r_c}'],
'chainrule':[r'\frac{\partial r}{\partial T}=\frac{R}{\epsilon},\qquad g_T=\epsilon F_r\frac{R}{\epsilon}=RF_r',r'F=H+r\mathcal{J},\qquad F_r=H_r+\mathcal{J}+r\mathcal{J}_r',r's=-R\mathcal{J}-RH_r-Rr\mathcal{J}_r'],
'contactchain':[r'F_{\rm R-C}(x,r)=zq(x,r)+rJ(x,q(x,r))',r'F_r=J+\left(z+rJ_q\right)q_r',r'J_q=\ln\frac{q^2}{(x-q)(y-q)}=-2/r',r'F_r=J+(z-2)q_r'],
'qdifferentiate':[r'2\ln q-\ln(x-q)-\ln(y-q)=-2b',r'\left(\frac2q+\frac1{x-q}+\frac1{y-q}\right)q_b=-2',r'\frac{db}{dT}=-\frac bT,\qquad\frac{db}{dr}=-\frac1{r^2}'],
'slopederive':[r'F_x(a,r)=\sigma(r),\qquad F_x(b,r)=\sigma(r)',r'F_{xx}(a,r)a_r+F_{xr}(a,r)=\sigma_r',r'\frac{d}{dr}[F(b,r)-F(a,r)]=F_r(b,r)-F_r(a,r)+\sigma(b_r-a_r)',r'\frac{d}{dr}[\sigma(b-a)]=\sigma_r(b-a)+\sigma(b_r-a_r)'],
'mftailderive':[r'0=F_x=z(1-2x)+r\ln[x/(1-x)]\quad{\rm (symmetric\ outer\ tangent)}',r'x\ll1:\quad1-2x\simeq1,\quad\ln[x/(1-x)]\simeq\ln x',r'r_{\rm bin}\simeq\frac{z}{\ln(1/x)},\qquad x_{\rm bin}\simeq e^{-z/r}'],
'uctailderive':[r'x\ll w:\quad F_{\rm U-C}\simeq x[A(r)+rw\ln x]',r'A(r)=\frac{z(1+w)}2-w(1+r)',r'F_x\simeq A(r)+rw(\ln x+1)=0',r'\ln x\simeq-1-\frac{A(r)}{rw}=\frac1r-\frac{z(1+w)}{2rw}'],
'landau':[r'\delta=x-1/2,\qquad g(x)=g(1/2)+\frac{g_{xx}}2\delta^2+\frac{g_{xxxx}}{24}\delta^4+\cdots',r'g_{xx}=0,\quad g_{xxxx}<0\quad\Longrightarrow\quad{\rm not\ an\ ordinary\ critical\ point}'],
'offcenterderive':[r'v=xy,\quad D=\sqrt{1+4(K-1)v},\quad F_{xx,{\rm R-S}}=-\frac{2zK}{D^3}+\frac rv',r'F_{xxx,{\rm R-S}}=(1-2x)\left[\frac{12zK(K-1)}{D^5}-\frac r{v^2}\right]',r'x\neq1/2:\quad D^2=6(K-1)v\quad\Longrightarrow\quad v_c=\frac1{2(K-1)}'],
'differenceexample':[r'T_{c,{\rm U-S}}-T_{c,{\rm R-S}}=58.4078538823\ {\rm K}',r'T_{c,{\rm U-C}}-T_{c,{\rm R-C}}=0.0585924988\ {\rm K}'],
'fdwhy':[r'f(r+d)=f(r)+d f^{\prime}(r)+\frac{d^2}{2}f^{\prime\prime}(r)+\cdots',r'\frac{f(r+d)-f(r-d)}{2d}=f^{\prime}(r)+O(d^2)',r'\frac{-f(r+2d)+8f(r+d)-8f(r-d)+f(r-2d)}{12d}=f^{\prime}(r)+O(d^4)'],
'jetexample':[r'f(x+d)=a_0+a_1d+a_2d^2+\cdots,\quad a_0=f(x),\quad a_1=f_x(x),\quad a_2=f_{xx}(x)/2',r'(1+2d)(3+4d)=3+10d+8d^2'],
'error':[r'e_{\rm abs}=|v_{\rm computed}-v_{\rm reference}|,\qquad e_{\rm scaled}=\frac{|v_{\rm computed}-v_{\rm reference}|}{\max(1,|v_{\rm reference}|)}']
}
# Use explicit fraction braces so the same TeX works in the offline MathText renderer.
import re
for key,lines in DERIVATIONS.items():
 fixed=[]
 for line in lines:
  line=re.sub(r'\\frac\s+([A-Za-z0-9])',r'\\frac\1',line)
  line=re.sub(r'\\frac([A-Za-z0-9])([A-Za-z0-9])',r'\\frac{\1}{\2}',line)
  line=re.sub(r'\\frac([A-Za-z0-9])\{',r'\\frac{\1}{',line)
  fixed.append(line)
 DERIVATIONS[key]=fixed
def _fraction_braces(text):
 result='';i=0
 while i<len(text):
  if text.startswith('\\frac',i):
   result+='\\frac';i+=5
   for _ in range(2):
    while i<len(text) and text[i].isspace():i+=1
    if text[i]=='{':
     start=i+1;depth=1;i+=1
     while depth:
      depth+=(text[i]=='{')-(text[i]=='}');i+=1
     token=text[start:i-1]
    else:token=text[i];i+=1
    result+='{'+_fraction_braces(token)+'}'
  else:result+=text[i];i+=1
 return result
DERIVATIONS={k:[_fraction_braces(s) for s in v] for k,v in DERIVATIONS.items()}
DERIVATIONS['center_steps']=[
 r'q_x(1/2)=0,\qquad q_{xx}(1/2)=-2w',
 r'J_{R,xx}(1/2)=4w+\left(-\frac{2}{r}\right)(-2w)=4w+\frac{4w}{r}',
 r'Z_A=x+yw,\quad Z_B=y+xw,\quad Q=P^U_{AB}+P^U_{BA}=\frac{wxy(1+w)}{Z_AZ_B}',
 r'M_A=P^U_{AA}+P^U_{AB},\quad J_U=M_A\ln x+(1-M_A)\ln y-x\ln Z_A-y\ln Z_B-\frac{Q}{r}',
 r'Q_{xx}(1/2)=-\frac{32w^2}{(1+w)^3},\quad J_{U,xx}(1/2)=\frac{16w}{(1+w)^2}+\frac{32w^2}{r(1+w)^3}'
]
