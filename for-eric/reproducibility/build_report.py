"""Build the science-facing PDF and standalone HTML with embedded vector mathematics."""
from pathlib import Path
from io import BytesIO
import json,base64,html,re
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
import matplotlib
matplotlib.use('Agg')
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
from svglib.svglib import svg2rlg
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,CondPageBreak,KeepTogether,Image,Table,TableStyle
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from PIL import Image as PILImage
from report_definitions import EQUATION_NOTES, CAPTIONS, SYMBOL_ROWS, MODEL_ROWS
HERE=Path(__file__).resolve().parent;OUT=HERE.parent;REPORT=OUT/'report';EQ=REPORT/'equations';EQ.mkdir(exist_ok=True)
summary=json.loads((HERE/'results_summary.json').read_text());figs=json.loads((OUT/'figures/manifest.json').read_text())
maths={
'notation':[r'x_A=x,\quad x_B=y=1-x,\qquad P_{ij}=x_j C_{i\mid j}',r'r=\frac{RT}{\epsilon},\quad b=\frac{1}{r},\quad w=e^{-1/r},\quad F=\frac{g}{\epsilon}',r'L=x\ln x+y\ln y,\quad B=\sum_{ij}P_{ij}\ln P_{ij},\quad J=\sum_{ij}P_{ij}\ln C_{i\mid j}=B-L'],
'parameters':[r'z=6,\quad \frac{\epsilon}{R}=100\ {\rm K},\quad \epsilon=831.446261815324\ {\rm J\ mol^{-1}}',r'\Omega=z\epsilon,\qquad T_{c,{\rm MF}}=\frac{z\epsilon}{2R}=300\ {\rm K}'],
'constraints':[r'\sum_i C_{i\mid j}=1,\qquad \sum_j x_j C_{i\mid j}=x_i,\qquad P_{ij}=P_{ji}'],
'rcontacts':[r'P_{AA}=x-q,\quad P_{AB}=P_{BA}=q,\quad P_{BB}=y-q',r'\frac{q^2}{(x-q)(y-q)}=e^{-2/r},\qquad 0\leq q\leq\min(x,y)',r'K=e^{2/r},\quad D=\sqrt{1+4(K-1)xy},\qquad q=\frac{2xy}{1+D}'],
'ucontacts':[r'C^U_{A\mid A}=\frac{x}{x+yw},\qquad C^U_{B\mid A}=\frac{yw}{x+yw}',r'C^U_{A\mid B}=\frac{xw}{y+xw},\qquad C^U_{B\mid B}=\frac{y}{y+xw},\qquad P^U_{ij}=x_j C^U_{i\mid j}'],
'entropy':[r'h_{\rm form}=\frac{z\epsilon}{2}(P_{AB}+P_{BA}),\qquad g=h_{\rm form}-Ts_{\rm form}',r's_S=-RL,\qquad s_C=-RJ'],
'potentials':[r'F_{\rm MF}=zxy+rL',r'F_{\rm R-S}=zq+rL,\qquad F_{\rm R-C}=zq+rJ_R',r'F_{\rm U-S}=\frac{z}{2}(P^U_{AB}+P^U_{BA})+rL',r'F_{\rm U-C}=\frac{z}{2}(P^U_{AB}+P^U_{BA})+rJ_U'],
'components':[r's=-\left(\frac{\partial g}{\partial T}\right)_{x,\epsilon,z}=-RF_r',r'h=g+Ts=\epsilon(F-rF_r),\qquad g=h-Ts'],
'mismatch':[r'F=H+r\mathcal{J},\quad H=\frac{h_{\rm form}}{\epsilon},\quad s_{\rm form}=-R\mathcal{J}',r'\frac{s-s_{\rm form}}{R}=-H_r-r\mathcal{J}_r,\qquad h-h_{\rm form}=T(s-s_{\rm form})'],
'stationarity':[r'\left(\frac{\partial F_{\rm R-C}}{\partial q}\right)_{x,r}=z+r\ln\frac{q^2}{(x-q)(y-q)}=z-2',r'\left(\frac{\partial F_{\rm R-S}}{\partial q}\right)_{x,r}=z'],
'equilibrium':[r'g_x(a)=g_x(b)=\frac{g(b)-g(a)}{b-a}',r'g(x)\geq g(a)+g_x(a)(x-a),\qquad 0\leq x\leq1'],
'chemical':[r'\mu_A=g+(1-x)g_x,\qquad\mu_B=g-xg_x'],
'critical':[r'g_{xx}=0\quad {\rm (spinodal)}',r'g_{xx}=g_{xxx}=0,\quad g_{xxxx}>0\quad {\rm (ordinary\ critical)}'],
'lever':[r'\lambda=\frac{b-\bar{x}}{b-a},\qquad A_{\rm eq}(\bar{x})=\lambda A(a)+(1-\lambda)A(b)',r'A\in\{g,h,s\}'],
'slopes':[r'\sigma=\frac{F(b,r)-F(a,r)}{b-a},\qquad\sigma_r=\frac{F_r(b,r)-F_r(a,r)}{b-a}',r'\frac{da}{dr}=\frac{\sigma_r-F_{xr}(a,r)}{F_{xx}(a,r)},\qquad\frac{db}{dr}=\frac{\sigma_r-F_{xr}(b,r)}{F_{xx}(b,r)}',r'\frac{dT}{dx}=\frac{\epsilon/R}{dx/dr},\qquad u=\ln\frac{x}{1-x},\qquad\frac{dT}{du}=x(1-x)\frac{dT}{dx}'],
'scaling':[r'T=\frac{\epsilon}{R}r,\qquad T(c\epsilon)=cT(\epsilon),\qquad t=\frac{T-T_c}{T_c}'],
'mf':[r'F_{x,{\rm MF}}=z(1-2x)+r\ln\frac{x}{1-x},\qquad F_{xx,{\rm MF}}=-2z+\frac{r}{xy}',r'r_{c,{\rm MF}}=\frac{z}{2},\qquad r_{{\rm sp},{\rm MF}}=2zxy',r'r_{{\rm bin},{\rm MF}}=\frac{z(1-2x)}{\ln[(1-x)/x]}\quad (0<x<1/2)'],
'centercurvature':[r'F_{xx,{\rm R-S}}(1/2)=4r-2zw',r'F_{xx,{\rm R-C}}(1/2)=w(4r+4-2z),\qquad r_{c,{\rm R-C}}=z/2-1\quad(z>2)',r'F_{xx,{\rm U-S}}(1/2)=4r-\frac{16zw^2}{(1+w)^3}',r'F_{xx,{\rm U-C}}(1/2)=\frac{16w[r(1+w)-(z-2)w]}{(1+w)^3}'],
'offcenter':[r'r_c(1-e^{-2/r_c})=\frac{z}{3\sqrt{3}},\qquad v_c=\frac{1}{2(e^{2/r_c}-1)}',r'x_c=\frac{1\pm\sqrt{1-4v_c}}{2},\qquad v_c<1/4\quad ({\rm R-S})'],
'tails':[r'r_{{\rm bin},{\rm MF}}\sim\frac{z}{\ln(1/x)}\quad (x\to0)',r'F_{\rm U-C}\sim x\left[\frac{z(1+w)}{2}-w(1+r)+rw\ln x\right]\quad(x\ll w)',r'\ln x_{{\rm bin},{\rm U-C}}\sim\frac{1}{r}-\frac{z(1+w)}{2rw}'],
'complex_step':[r'F_{xr}(x,r)\simeq\frac{\operatorname{Im}F_x(x,r+i\delta)}{\delta},\qquad\delta=10^{-25}'],
'resolution':[r'x_m=\frac{x_i+x_{i+1}}{2},\quad E_A=\frac{|A(x_m)-[A(x_i)+A(x_{i+1})]/2|}{\max(1,|A(x_m)|)}',r'\max E_A\leq2\times10^{-5}'],
'fd':[r'F_{xr}\simeq\frac{-F_x(r+2d)+8F_x(r+d)-8F_x(r-d)+F_x(r-2d)}{12d}',r'd=\max(10^{-5},10^{-4}r)'],
'contact_derivatives':[r'\frac{\partial q}{\partial b}=-\frac{2}{2/q+1/(x-q)+1/(y-q)}',r'u_A=C^U_{B\mid A},\quad u_B=C^U_{A\mid B},\qquad\frac{\partial u_j}{\partial b}=-u_j(1-u_j)'],
'widget_thermo':[r's=s_{\rm form}+\frac{b}{T}\frac{\partial h_{\rm form}}{\partial b}-b\frac{\partial s_{\rm form}}{\partial b}',r'h=h_{\rm form}+b\frac{\partial h_{\rm form}}{\partial b}-Tb\frac{\partial s_{\rm form}}{\partial b}',r'\frac{\partial s_C}{\partial b}=-R\sum_{ij}\frac{\partial P_{ij}}{\partial b}\ln C_{i\mid j}'],
'grid_curvature':[r'g_{xx,i}\simeq\frac{2}{x_{i+1}-x_{i-1}}\left[\frac{g_{i+1}-g_i}{x_{i+1}-x_i}-\frac{g_i-g_{i-1}}{x_i-x_{i-1}}\right]'],
'stable':[r'q=\frac{2wxy}{w+\sqrt{w^2+4(1-w^2)xy}}',r'd_0=1+D,\quad P_{AA}=\frac{2x^2}{d_0}\left(1+\frac{2(K-1)y}{d_0}\right)',r'P_{BB}=\frac{2y^2}{d_0}\left(1+\frac{2(K-1)x}{d_0}\right)'],
'ad':[r'a_n=\frac{f^{(n)}}{n!},\qquad (ab)_n=\sum_{k=0}^n a_kb_{n-k}',r'c=a/b:\quad c_0=a_0/b_0,\quad c_n=\frac{a_n-\sum_{k=1}^n b_kc_{n-k}}{b_0}',r'c=e^a:\quad c_0=e^{a_0},\quad c_n=\frac{1}{n}\sum_{k=1}^n ka_kc_{n-k}',r'c=\ln a:\quad c_0=\ln a_0,\quad c^{\prime}=a^{\prime}/a,\qquad\sqrt{a}=e^{(\ln a)/2}'],
'benchmarks':[r'x=0.1:\quad r_{{\rm bin},{\rm MF}}=\frac{4.8}{\ln9}=2.18457414390441,\quad r_{{\rm sp},{\rm MF}}=1.08',r'x=0.5,\ T=300\ {\rm K}:\quad g=-481.774503770208\ {\rm J\ mol^{-1}}',r'h=1247.169392722986\ {\rm J\ mol^{-1}},\quad s=5.763146321643979\ {\rm J\ mol^{-1}\ K^{-1}}']}

matplotlib.rcParams.update({'mathtext.fontset':'stix','font.family':'serif','font.serif':['Times New Roman','STIXGeneral','DejaVu Serif']})
maths['logit']=[r'u=\ln\frac{x}{1-x},\qquad x=\frac{1}{1+e^{-u}},\qquad x\leftrightarrow1-x\ \Longleftrightarrow\ u\leftrightarrow-u']
maths['critical_scale']=[r't=\frac{T-T_c}{T_c}=\frac{r-r_c}{r_c}']
maths['pairwise']=[r'F_{\rm R-C}-F_{\rm R-S}=r(J_R-L),\qquad F_{\rm U-C}-F_{\rm U-S}=r(J_U-L)',r'F_{\rm R-S}-F_{\rm U-S}=zq-\frac{z}{2}(P^U_{AB}+P^U_{BA})',r'F_{\rm R-C}-F_{\rm U-C}=F_{\rm R-S}-F_{\rm U-S}+r(J_R-J_U)']
# Render the shared equations in black, using Times-compatible STIX mathematics.
svgs={};manifest=[]
for group,lines in maths.items():
 svgs[group]=[]
 for i,latex in enumerate(lines):
  buf=BytesIO();math_to_image('$'+latex+'$',buf,prop=FontProperties(size=12),format='svg',color='#111111',dpi=220)
  raw=buf.getvalue().decode();raw=raw[raw.index('<svg'):];raw=re.sub(r'<!--.*?-->','',raw,flags=re.S)
  raw=re.sub(r'<g id="patch_1">.*?</g>','',raw,flags=re.S);raw=re.sub(r'<metadata>.*?</metadata>','',raw,flags=re.S)
  for ident in set(re.findall(r'id="([^"]+)"',raw)):
   unique=group+'_'+str(i)+'_'+ident
   raw=raw.replace('id="'+ident+'"','id="'+unique+'"').replace('href="#'+ident+'"','href="#'+unique+'"').replace('url(#'+ident+')','url(#'+unique+')')
  name=f'{group}_{i+1:02}.svg';(EQ/name).write_text(raw);svgs[group].append(raw)
  manifest.append(dict(group=group,file='equations/'+name,latex=latex))
(REPORT/'equation_manifest.json').write_text(json.dumps(manifest,indent=2))
(REPORT/'equations.tex').write_text('\\documentclass{article}\n\\usepackage{amsmath,amssymb}\n\\begin{document}\n'+'\n'.join('\\section*{'+k.replace('_',' ')+'}\n'+'\n'.join('\\['+v+'\\]' for v in lines) for k,lines in maths.items())+'\n\\end{document}\n')
fontdir=Path('/System/Library/Fonts/Supplemental')
fontfiles={'PaperRoman':'Times New Roman.ttf','PaperBold':'Times New Roman Bold.ttf','PaperItalic':'Times New Roman Italic.ttf','PaperBoldItalic':'Times New Roman Bold Italic.ttf'}
if all((fontdir/f).exists() for f in fontfiles.values()):
 for name,f in fontfiles.items():pdfmetrics.registerFont(TTFont(name,str(fontdir/f)))
 pdfmetrics.registerFontFamily('PaperRoman',normal='PaperRoman',bold='PaperBold',italic='PaperItalic',boldItalic='PaperBoldItalic')
 roman,bold,italic='PaperRoman','PaperBold','PaperItalic'
else:roman,bold,italic='Times-Roman','Times-Bold','Times-Italic'
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyS',fontName=roman,fontSize=11,leading=14.1,spaceAfter=7,alignment=TA_JUSTIFY,textColor=colors.black))
styles.add(ParagraphStyle(name='TitleS',fontName=bold,fontSize=19,leading=22,spaceAfter=10,alignment=TA_CENTER))
styles.add(ParagraphStyle(name='AuthorS',fontName=roman,fontSize=11,leading=14,spaceAfter=6,alignment=TA_CENTER))
styles.add(ParagraphStyle(name='H2S',fontName=bold,fontSize=13,leading=16,spaceBefore=9,spaceAfter=9,keepWithNext=True))
styles.add(ParagraphStyle(name='SmallS',fontName=roman,fontSize=9.2,leading=11.4,spaceAfter=5))
styles.add(ParagraphStyle(name='CaptionS',fontName=roman,fontSize=9.4,leading=11.8,spaceAfter=10,alignment=TA_JUSTIFY))
styles.add(ParagraphStyle(name='AbstractS',fontName=roman,fontSize=10.4,leading=13,spaceAfter=9,alignment=TA_JUSTIFY))
for name in ['BodyS','SmallS','CaptionS','AbstractS']:styles[name].allowWidows=0
story=[];ht=[];eqn=0;used=[];events=[];figure_sequence=[]
SUPERSCRIPTS=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺','0123456789-+')
def esc(text):
 files={}
 def protect(m):
  key='FILETOKEN'+str(len(files))+'END';files[key]=m.group();return key
 text=re.sub(r'\b[\w./-]+\.(?:csv|json|html|py|md|pdf)\b',protect,text)
 text=re.sub(r'[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+',lambda m:'<sup>'+m.group().translate(SUPERSCRIPTS)+'</sup>',html.escape(text))
 text=re.sub(r'\bC_([A-Za-z])\|([A-Za-z])',lambda m:'<i>C</i><sub>'+m[1]+'|'+m[2]+'</sub>',text)
 text=re.sub(r'\b([A-Za-zμσεΩλ]+)_([A-Za-z0-9]+)\b',lambda m:'<i>'+m[1]+'</i><sub>'+m[2]+'</sub>',text)
 for key,value in files.items():text=text.replace(key,html.escape(value))
 return text

def p(text,small=False):
 story.append(Paragraph(esc(text),styles['SmallS' if small else 'BodyS']));ht.append('<p'+(' class="small"' if small else '')+'>'+esc(text)+'</p>');events.append(('p',text))
def h(text):
 story.append(Paragraph(esc(text),styles['H2S']));ht.append('<h2>'+esc(text)+'</h2>');events.append(('h',text))
def page():story.append(CondPageBreak(170))
def eq(group):
 global eqn
 assert group not in used,group
 eqn+=1;used.append(group);items=[]
 for j,raw in enumerate(svgs[group]):
  drawing=svg2rlg(BytesIO(raw.encode()));factor=min(1,466/drawing.width)
  drawing.scale(factor,factor);drawing.width*=factor;drawing.height*=factor
  items.append([drawing,Paragraph('('+str(eqn)+')' if j==0 else '',styles['SmallS'])])
 t=Table(items,colWidths=[474,30],hAlign='CENTER');t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('ALIGN',(0,0),(0,-1),'CENTER'),('ALIGN',(1,0),(1,-1),'RIGHT'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),3.5),('BOTTOMPADDING',(0,0),(-1,-1),3.5)]))
 story.extend([t,Spacer(1,7)])
 ht.append('<div class="mathblock" id="eq-'+str(eqn)+'"><span class="eqno">('+str(eqn)+')</span>'+''.join('<div class="mathline" role="img" aria-label="'+html.escape(l)+'">'+s+'</div>' for l,s in zip(maths[group],svgs[group]))+'</div>');events.append(('eq',group))
 p(EQUATION_NOTES[group],small=True)
 story[-3:]=[KeepTogether(story[-3:])]
def table(headers,rows,widths=None):
 data=[[Paragraph(('<b>'+esc(str(v))+'</b>') if i==0 else esc(str(v)),styles['SmallS']) for v in r] for i,r in enumerate([headers]+rows)]
 t=Table(data,colWidths=widths or [504/len(headers)]*len(headers),repeatRows=1,hAlign='CENTER')
 t.setStyle(TableStyle([('LINEABOVE',(0,0),(-1,0),.7,colors.black),('LINEBELOW',(0,0),(-1,0),.5,colors.black),('LINEBELOW',(0,-1),(-1,-1),.7,colors.black),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
 story.extend([t,Spacer(1,10)] if len(rows)>8 else [KeepTogether([t,Spacer(1,10)])]);ht.append('<table><thead><tr>'+''.join('<th>'+esc(str(v))+'</th>' for v in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+esc(str(v))+'</td>' for v in r)+'</tr>' for r in rows)+'</tbody></table>');events.append(('table',(headers,rows)))
def figure(n,caption,max_height=380):
 caption=CAPTIONS[n]
 f=figs[n-1];assert int(f['id'][:2])==n
 path=OUT/'figures'/f"{f['id']}.png";w0,h0=PILImage.open(path).size;scale=min(496/w0,max_height/h0)
 im=Image(str(path),width=w0*scale,height=h0*scale)
 caption_text='Figure '+str(n)+'. '+caption
 cap=Paragraph('<b>Figure '+str(n)+'.</b> '+esc(caption),styles['CaptionS'])
 story.append(KeepTogether([Spacer(1,5),im,Spacer(1,7),cap]))
 ht.append('<figure id="fig-'+str(n)+'"><img alt="'+esc(f['title'])+'" src="data:image/png;base64,'+base64.b64encode(path.read_bytes()).decode()+'"><figcaption><b>Figure '+str(n)+'.</b> '+esc(caption)+'</figcaption></figure>')
 figure_sequence.append(dict(number=n,file=f['id'],caption=caption));events.append(('figure',(f,caption)))
def footer(c,d):
 c.saveState();c.setFont(roman,9);c.setFillColor(colors.black);c.drawCentredString(306,29,str(d.page));c.restoreState()

title='Contact statistics, entropy and phase equilibria in symmetric binary mixtures'
story.append(Paragraph(title,styles['TitleS']));ht.append('<h1>'+title+'</h1>')
author='Jaideep Katuri';date='8 December 2026'
story.append(Paragraph(author,styles['AuthorS']));story.append(Paragraph(date,styles['AuthorS']));story.append(Spacer(1,8));ht.append('<p class="author">'+author+'<br>'+date+'</p>')
abstract=('Five symmetric binary-mixture free energies are compared by varying the local-contact rule and entropy expression at fixed interaction energy. Reciprocal contacts and independently normalized local fractions are combined with either ideal single-site or conditional-neighbor entropy, alongside a mean-field reference. Global convexification gives coexistence boundaries, while free-energy derivatives determine spinodals and critical points. Contact renormalization changes the upper critical temperature from 222.151 to 163.743 K for the single-site models and produces off-center criticality. The conditional-entropy models instead have nearly equal upper critical temperatures near 200 K but different phase topology. Three-phase events, reentrance and dilute wings show why a single critical temperature does not characterize the comparison. Temperature-dependent contacts also distinguish the energy and entropy terms inserted into the potential from the thermodynamic quantities obtained by differentiation. Each result is developed together with its figure and governing equations; numerical data and an interactive parameter explorer accompany the paper.')
story.append(Paragraph('<b>Abstract.</b> '+esc(abstract),styles['AbstractS']));ht.append('<div class="abstract"><b>Abstract.</b> '+esc(abstract)+'</div>')
h('Introduction and conventions')
p('Local-composition descriptions replace random mixing by temperature-dependent contact populations. The model construction considered here [1] permits two questions to be separated: how enforcing reciprocal contacts changes the mixture, and how the entropy assigned to those contacts changes its phase equilibria. We first establish the contact populations, then construct and compare the resulting free energies figure by figure.')
p('The species have equal size in an incompressible, pressure-independent mixing model. Quantities g and h are per mole of sites; s is per mole of sites per kelvin. Pure-component mixing references are zero. The A mole fraction is x, and the first index of a contact probability denotes the neighbor, the second the central species. All logarithms are natural; 0 ln 0 is interpreted by continuity.')
eq('notation')
p('The unlike-contact energy ε is positive and temperature independent, with zero like-contact energies. It is specified per mole of contacts. A coordination of z and the factor z/2 convert oriented contact weights into energy per mole of sites. Unless varied explicitly, all models use the same calibration:')
eq('parameters')
p('Figure 1 compares reciprocal contacts (R) with independently normalized local fractions (U). They coincide at equimolar composition but differ in the wings. U is the explicitly defined two-fluid construction, distinct from the conventional NRTL excess-Gibbs parameterization. These populations become thermodynamic models once an entropy functional is specified.')

h('Model labels and reading the figures')
table(['Label','Color','Contact population','Inserted entropy'],MODEL_ROWS,[48,59,221,176])
p('R means reciprocal contacts and U means independently normalized contacts. S means ideal single-site entropy and C means one conditional-neighbor entropy per site, without an extra factor z. These labels specify the equations actually compared, including the U construction; they do not assume a conventional NRTL parameterization.')
p('A binodal endpoint is a composition of a globally coexisting phase, obtained from a supporting common tangent. A spinodal is a composition with zero local free-energy curvature. An ordinary critical point is a globally stable merger of coexistence endpoints satisfying the second-, third- and fourth-derivative criteria. A three-phase event has three compositions on the same supporting tangent. A local center threshold is a change of curvature at x = 1/2 and need not be a critical point.')
p('Across the figures, color identifies the model. On phase diagrams, solid curves join refined binodal endpoints and faint dotted curves show spinodals where included. Open stars mark ordinary critical points. Curves are separated at transition events. In energy/component figures, solid lines are homogeneous functions and dashed lines their resolved equilibrium phase averages; dotted segments flag cutoff-limited approximations. Figure 1 instead uses line style for temperature; Figure 7 uses line style for energy scale; Figure 12 uses distinct event symbols. Each caption states its own convention and explains every panel. Panel letters follow reading order, left to right and then top to bottom.')
p('All fractions, probabilities, reduced quantities and logarithmic axes are dimensionless. T is in kelvin; g and h are in J per mole of sites, and s is in J per mole of sites per kelvin. Default parameters are z = 6 and ε/R = 100 K. Plotted points are calculations, not measurements; no error-bar interpretation is intended.')
p('The notation preserves several conventional context-dependent symbols. The gas constant R is distinct from the model prefix R. Species B is distinct from the pair logarithmic sum B. The endpoint b in common-tangent equations is distinct from inverse reduced temperature b = 1/r in contact-response equations. A in the lever rule is a generic property, distinct from species A. The logit u is distinct from unlike-neighbor fractions u_A and u_B. Appendix A identifies its local Taylor-series and grid indices separately.')

story.append(PageBreak());h('Notation and model key')
p('All energies and entropies are mixing contributions relative to the zero pure-component reference. The symbol definitions below apply throughout the manuscript; additional numerical auxiliaries are defined beside their equations. A mole refers to sites unless contacts are explicitly specified.')
table(['Symbol','Definition and units'],SYMBOL_ROWS,[122,382])
story.append(PageBreak());h('1. Reciprocal and independently normalized contacts')
p('The reciprocal construction (R) uses one unlike-contact variable q. The odds relation fixes its temperature dependence, while its two composition marginals remain equal to the bulk fractions:')
eq('rcontacts')
p('The independently normalized construction (U) instead applies the Boltzmann weight within each central-species population:')
eq('ucontacts')
p('The three contact tests are column normalization, bulk neighbor balance and pair reciprocity:')
eq('constraints')
figure(1,'Contact balance and dilute conditional behavior at 100 K. R satisfies both composition marginals and reciprocity. U normalizes each column but generally changes the neighbor marginal away from equimolar composition. The ratio P_AB/x equals C_B|A only for reciprocal contacts.',max_height=340)

page();h('2. Entropy choice and the resulting free-energy curves')
p('S denotes ideal single-site entropy and C denotes one conditional-neighbor entropy per site. The latter carries no additional coordination multiplier or extra ideal term. With the contact energy counted once per bond, the definitions are:')
eq('entropy')
p('Combining each contact rule with each entropy gives four local-composition potentials; random contacts supply the mean-field (MF) reference:')
eq('potentials')
figure(2,'Homogeneous free energies (solid) and their lower convex envelopes (dashed) at six temperatures, from 40 to 330 K. All curves share the same pure-component reference and energy calibration. Straight equilibrium segments describe coexistence. Low-temperature envelopes use the finite composition domain stated in the numerical methods.',max_height=310)
p('For reciprocal contacts, the conditional entropy is the ideal entropy minus R times the pair mutual information, B − 2L. The identity J = B − L remains valid for U, but its neighbor marginal is generally different from the bulk composition. Figure 2 shows how these choices change the shape of g, including the number of convex-envelope segments. The endpoints of those segments define the phase boundaries examined next.')

page();h('3. Coexistence boundaries and local stability')
p('At a fixed temperature, two compositions a and b coexist when their tangent is common and supports the entire free-energy curve:')
eq('equilibrium')
p('This construction is equivalent to equality of the component mixing chemical potentials:')
eq('chemical')
figure(3,'Phase boundaries at z = 6 and ε/R = 100 K. Filled points are globally supported coexistence endpoints; faint crosses are spinodals. All resolved coexistence intervals are included. The five models share the same interaction parameters, so their separation measures the effect of the specified contact and entropy functions.',max_height=320)
p('The binodal is a global equilibrium construction; the spinodal is a local curvature condition. Ordinary criticality also requires a positive fourth derivative and a globally stable branch:')
eq('critical')
p('Figure 3 places MF highest at 300 K. The other upper critical temperatures range from 163.743 to 222.151 K. A centered curvature zero alone does not establish a critical point: R-S and U-C terminate at mirrored off-center critical compositions. The broad composition axis gives the overall comparison, but compresses dilute wings and narrow central intervals.')

page();h('4. Resolving the dilute wings')
p('To resolve small concentrations without changing the underlying calculation, Figure 4 uses the natural-logit coordinate:')
eq('logit')
figure(4,'The coexistence and spinodal data of Figure 3 on the natural-logit composition axis. Reflection about u = 0 corresponds to exchanging A and B. The numerical domain is 10⁻¹⁰ ≤ x ≤ 1 − 10⁻¹⁰; all mirrored compositions are explicitly included in the data.')
p('This representation separates dilute branches that appear close to the pure-component axes in Figure 3. It also makes clear that the contact and entropy choices alter the wings as well as the upper critical region. The calculation retains every detected interval; no single symmetric outer pair is imposed when the lower envelope contains multiple gaps.')
p('The plotted phase endpoints pass tangent refinement and lie inside the composition cutoff. Unresolved tails remain flagged in the data rather than being assigned to exactly pure compositions. Their limiting behavior is examined analytically with Figure 11. Before interpreting the model differences further, the next figures separate the choice of temperature scale from the phase-boundary shape.')

page();h('5. Comparison at a common contact-energy scale')
p('All five potentials are written as ε times a dimensionless function F of composition, r = RT/ε and coordination. Figure 5 therefore compares the models at equal contact energy by using r on the temperature axis. With the present calibration, one unit of r corresponds to 100 K.')
figure(5,'Phase boundaries in reduced energy temperature r = RT/ε. The rescaling is common to all five models and preserves every relative temperature shift seen in Figure 3.')
p('The MF reference provides an analytic check on this scale. Differentiation of its explicit potential gives the curvature, spinodal and symmetric coexistence relation:')
eq('mf')
p('The equimolar limit gives r_c = z/2 = 3, while at x = 0.1 the binodal is r = 2.18457414390441 and the spinodal is r = 1.08. The local-composition models depart from these curves because their contact populations depend on temperature. A second normalization, by each model’s own critical temperature, isolates the remaining differences in shape.')

page();h('6. Scaling by each model’s upper critical temperature')
p('Figure 6 assigns each model its own highest globally stable ordinary critical temperature and plots the distance from that reference:')
eq('critical_scale')
figure(6,'Coexistence boundaries relative to each model’s own upper T_c. Aligning the upper critical temperatures leaves differences in composition, branch shape and lower-temperature topology. R-S and U-C retain paired off-center critical endpoints.',max_height=310)
rows=[]
for m,v in summary['models'].items():
 r=v['highest_ordinary_critical_r'];o=v['offcenter_candidates'];xs=f"{o[0]['x']:.6f}, {1-o[0]['x']:.6f}" if o else '0.500000'
 rows.append([m,f'{100*r:.6f}',xs])
table(['Model','Upper T_c (K)','Critical composition(s)'],rows,[68,150,286])
p('This normalization removes the temperature shift but leaves the critical compositions and phase topology intact. R-C and U-C differ in upper T_c by only 0.0586 K, yet one is centered and the other has an off-center pair. Thus agreement in T_c does not imply agreement in the coexistence diagram.')

page();h('7. Changing the unlike-contact energy')
p('The common reduced-temperature form also gives an exact scaling result. At fixed coordination, model definition and composition, multiplying ε by a positive factor multiplies every transition temperature by that factor:')
eq('scaling')
figure(7,'Effect of ε/R = 50, 100 and 200 K. The physical-temperature curves expand horizontally in direct proportion to ε (left), and collapse when plotted in r (right). The displayed scaling follows exactly from the specified potentials.',max_height=270)
p('The energy scan in Figure 7 changes an overall scale, whereas switching between models in Figures 3–6 changes the function F itself. Consequently, adjusting a single interaction energy cannot remove differences in critical composition, reentrance or the relative locations of distinct transition events.')
p('This relation assumes temperature-independent ε and z and no additional energy scale. Within those assumptions it applies to coexistence, spinodals and three-phase temperatures alike. We now turn from boundary locations to the enthalpy and entropy associated with the same potentials.')

page();h('8. Thermodynamic enthalpy and entropy')
p('The thermodynamic components must be obtained from the full temperature derivative of g at fixed x, ε and z, including the response of the contact probabilities:')
eq('components')
p('Within a two-phase interval, the components of the equilibrium state follow the endpoint lever rule:')
eq('lever')
figure(8,'Thermodynamic g, h and s at 100 and 250 K. Solid curves represent homogeneous states; dashed curves show equilibrium phase averages. Every triplet satisfies g = h − Ts, and the temperature derivative includes the contact response.',max_height=310)
p('At 250 K only MF remains below its upper critical temperature. At 100 K the local-composition models also develop equilibrium segments. Figure 8 therefore compares both the homogeneous functions and their phase-separated averages using one thermodynamic convention. At exact three-phase degeneracy, g is unique but phase fractions and h/s need not be; the displayed snapshots avoid those event temperatures.')
p('The thermodynamic components are not automatically equal to the two terms used to construct the potential. Figure 9 evaluates that distinction directly.')

page();h('9. Contact terms and thermodynamic derivatives')
p('Write the potential as a contact-energy term H plus r times a logarithmic entropy function, denoted by calligraphic J. Here H is the inserted energy divided by ε, and the logarithmic function is L, J_R or J_U. The component difference is fixed by the contact response:')
eq('mismatch')
figure(9,'Thermodynamic-minus-inserted enthalpy and entropy at 40, 100 and 250 K. MF gives zero difference. The four local-composition models produce nonzero differences because their internal contact populations vary with temperature.',max_height=310)
p('The relation between the two rows is exact: the enthalpy difference equals T times the entropy difference. This distinguishes the thermodynamic derivatives of the specified potential from a direct interpretation of its contact and entropy ingredients.')
p('For reciprocal contacts the reason can also be seen by differentiating the potential with respect to its internal variable q and then applying the odds relation:')
eq('stationarity')
p('Thus the R-C contact closure is stationary for this particular functional at z = 2, whereas the comparison uses z = 6. The internal response consequently contributes to h and s and cannot be discarded by a stationarity argument. The same full-derivative convention is used in every component figure and data column.')

page();h('10. Slopes of the coexistence branches')
p('The phase-boundary slope contains information beyond T_c. Differentiating both common-tangent endpoint equations with respect to r gives:')
eq('slopes')
figure(10,'Slopes of each smooth coexistence branch in composition and natural-logit coordinates. The right panel is restricted to ±150 K to resolve its central structure; the CSV includes the full values. Exact critical coalescences and three-phase degeneracies are excluded from the smooth-branch comparison.',max_height=260)
p('The endpoint-motion terms cancel in the derivative of the secant slope because both endpoints have the same tangent. This yields the expressions above for each branch independently, including asymmetric gaps in a symmetric potential. The factor x(1 − x) converts the composition slope into the logit slope and removes a coordinate amplification in the dilute wings.')
p('The mixed derivative is evaluated by the complex-step rule in Appendix A and checked independently against a fourth-order stencil and high-precision scalar differentiation. Near critical coalescence the curvature in the denominator vanishes, so smooth-branch formulas are not evaluated at the event itself. The next figure connects the resolved dilute slopes to analytic limiting behavior.')

page();h('11. Dilute asymptotes and the accessible composition range')
p('The MF coexistence relation gives a logarithmic dilute limit. Expansion of the explicitly defined U-C potential produces a much more rapidly decreasing outer composition:')
eq('tails')
figure(11,'Resolved dilute coexistence endpoints with x < 0.02, together with the MF logarithmic asymptote. No common low-temperature asymptote is imposed on the other models. Composition-cutoff flags are retained in the supplied phase census.',max_height=260)
p('For U-C, the displayed expansion applies for x much smaller than w. It implies a double-exponential suppression of the outer composition as r decreases. A finite composition cutoff therefore becomes relevant well before the mathematical phase boundary reaches a pure component.')
p('Figure 11 separates the resolved numerical trend from the analytic limit. It also explains why the endpoint slopes can differ strongly between models even when the upper critical temperatures nearly coincide. Dilute behavior alone does not determine the number of stable gaps; that requires the global topology examined next.')

page();h('12. Reentrance and off-center criticality')
p('The centered curvatures provide analytic checks and identify local stability thresholds:')
eq('centercurvature')
figure(12,'Resolved reentrant intervals and off-center critical regions. Stars mark ordinary critical points; diamonds mark the center thresholds or three-phase events listed in the event data. A center curvature zero with negative fourth derivative is a local stability threshold, rather than an ordinary critical point.',max_height=240)
p('R-S has two side gaps below 163.743 K. They merge at 162.562 K into one outer gap, then split below 48.0895 K as a central single-phase region becomes stable. U-S also develops a stable central region below 48.0139 K. U-C side gaps merge at 165.122 K; its positive low-temperature center curvature belongs to a metastable central branch.')
page();h('Critical compositions and three-phase events')
p('For the R-S off-center critical pair, the simultaneous second- and third-derivative conditions reduce to:')
eq('offcenter')
p('The selected physical solution has x_c = 0.2975854296 and 0.7024145704 at 163.7430816 K. U-C instead gives x_c = 0.1566063374 and 0.8433936626 at 200.0585925 K. These candidates pass the fourth-derivative and global-support checks.')
p('The three-phase events provide quantitative markers for the changes in the number of equilibrium intervals:')
rows=[]
for m,v in summary['models'].items():
 for a in v['triple_events']:rows.append([m,f"{a['T_K']:.6f}",f"{a['x_a']:.10g}",'0.5',f"{a['x_b']:.10g}"])
table(['Model','T (K)','A-poor x','Middle x','A-rich x'],rows,[45,86,124,62,187])
p('The centered curvature zeros with negative fourth derivative are listed separately below. They locate changes in local stability, while the three-phase events above locate changes in the globally stable coexistence intervals:')
rows=[]
for m,v in summary['models'].items():
 for a in v['center_thresholds']:
  if a['F_xxxx']<0:rows.append([m,f"{a['T_K']:.6f}",f"{a['F_xxxx']:.6f}"])
table(['Model','Center threshold T (K)','Fourth derivative of F'],rows,[68,205,231])
p('In particular, a positive center curvature describes a local minimum, but does not establish that the center lies on the equilibrium convex envelope. This is why the low-temperature central branch of U-C can be locally stable yet remain metastable relative to its outer coexistence pair. The distinction follows from the common-tangent support test in Figure 3.')

page();h('13. Separating contact and entropy effects')
p('The pairwise comparisons in Figure 13 change one model ingredient at a time. At fixed contact rule, the potential difference is entirely entropic; at fixed entropy label, the contact populations change:')
eq('pairwise')
figure(13,'Pairwise phase-boundary comparisons. R-S versus R-C and U-S versus U-C isolate the entropy choice within a fixed closure. R versus U at fixed S or C isolates the effect of the contact rule within that entropy convention.',max_height=340)
p('Replacing U by R with S entropy lowers the upper critical temperature by 58.408 K and introduces paired off-center criticality. The same contact replacement with C entropy changes the upper T_c by only 0.0586 K while changing its critical composition and phase topology. The effect of contact renormalization therefore depends on the entropy functional paired with it.')
p('These controlled comparisons explain why neither a temperature rescaling nor a single entropy correction summarizes the full result. Figure 14 closes the comparison by displaying thermodynamic components on both sides of all upper critical temperatures.')

page();h('14. Components below and above all upper critical temperatures')
p('The same total-derivative definitions and endpoint lever rule used with Figure 8 apply at 40 and 330 K. These temperatures lie below and above every model’s upper T_c, respectively, and expose the contrast between low-temperature coexistence and high-temperature homogeneous mixing.')
figure(14,'Thermodynamic free energy, enthalpy and entropy at 40 K (top) and 330 K (bottom). Solid curves are homogeneous; dashed curves are phase averages. Low-temperature intervals limited by the composition cutoff use the truncated domain and remain flagged in the CSV.',max_height=340)
p('At 330 K each equilibrium curve coincides with its homogeneous counterpart. At 40 K the phase averages span the coexistence intervals selected by each model’s lower convex envelope. R-S and U-S can retain a stable central mixture even though the temperature is below their upper critical point; a statement about T_c alone therefore does not specify the state at every composition.')
p('Together with Figures 8 and 9, this comparison makes the energy convention explicit: h and s are obtained from the full temperature derivative of the same g used to locate coexistence. The inserted contact and entropy terms are supplied separately, so either decomposition can be inspected without conflating the two.')

page();h('Conclusions')
p('Local-contact normalization and entropy choice control both the location and topology of the binary-mixture phase diagram. Reciprocal and independently normalized contacts give markedly different upper critical temperatures with single-site entropy. With conditional-neighbor entropy, nearly matching upper critical temperatures coexist with different critical compositions, dilute wings and three-phase structure.')
p('Global convexification is essential for resolving these differences. Center curvature identifies local stability, while supporting tangents determine coexistence and distinguish reentrant stable regions from metastable central branches. Logit plots, slope comparisons and dilute asymptotes complement the broad phase diagram by resolving behavior that a single critical temperature cannot capture.')
h('Numerical methods and reproducibility')
p('The composition domain is [10⁻¹⁰, 1 − 10⁻¹⁰], combining a linear interior with logarithmic tails and local critical-point refinement. A lower convex hull supplies candidate intervals. Tangents are polished with 50-digit scalar arithmetic, requiring both endpoint corrections below 10⁻²⁴ and relative corrections below 10⁻²⁰. A separate 75-digit evaluation requires a curvature-scaled endpoint error estimate below 10⁻¹⁸. These criteria control position accuracy even where the free energy is very flat. Decimal endpoint strings preserve the high-precision solution; ordinary numeric x columns use double precision.')
p('Global support is checked on the composition grid and at bracketed stationary points of the free-energy-minus-tangent difference, with an allowed deficit of 10⁻¹¹ in F. Refined endpoints are reinserted into the hull, and unsupported or overlapping candidates trigger a rebuilt hull (up to four passes). This resolves topology errors near three-phase transitions. The check remains numerical on a finite domain; it does not prove the absence of arbitrarily narrow gaps.')
num=summary['numerics']; sv=json.loads((HERE/'sampling_validation.json').read_text()); sl=json.loads((HERE/'slope_validation.json').read_text()); vv=json.loads((HERE/'validation.json').read_text())
p('The scan spans 15–360 K. Temperature counts are '+', '.join(m+': '+str(n) for m,n in num['temperature_sample_count_by_model'].items())+'. Geometric event neighborhoods reach Δr = 10⁻⁷ on either side; exact events are supplied separately. Adaptive subdivision targets adjacent endpoint motion below 0.008 in x and 0.18 in logit, and midpoint interpolation discrepancies below 10⁻⁴ in x and 0.005 in logit. Intervals crossing known events are never interpolated. Changes in cutoff/status are localized to Δr ≤ 2 × 10⁻⁶, with a minimum subdivision scale of 2 × 10⁻⁸.')
p('There are '+str(int(num['censored_gap_count']))+' sampled cutoff-limited intervals, retained with flags but excluded from precision phase curves, and '+str(num['unrefined_uncensored_endpoint_rows'])+' uncensored endpoint rows failing refinement. Counts refer to sampled temperature records, not distinct physical branches. Censored tails remain unresolved: their absence in a plot is not evidence for complete miscibility. Exact critical/triple derivatives are not plotted; at exact three-phase degeneracy, two-phase lever-rule selection does not determine unique h and s.')
p('At ε/R = 100 K, the last sampled censored temperatures are 26.087982 K for MF and R-C, 27.972946 K for R-S, 15.445241 K for U-S and 66.878379 K for U-C. These numbers locate the numerical cutoff, not a thermodynamic transition. Among the plotted component snapshots, only U-C at 40 K is cutoff limited, shown dotted in Figures 2 and 14.')
p('Component snapshots are at 20, 40, 48, 100, 160, 163, 170, 200, 250 and 330 K. A common 2,251-node composition grid includes refined phase endpoints, so interpolation does not bridge phase-average corners. Fourteen dimensionless observables are checked at every composition midpoint in each snapshot using:')
eq('resolution')
table(['Check','Result'],[[v['name'],str(v['count'])+' checks; max '+format(v['max_error'],'.3g')+' (limit '+format(v['tolerance'],'.3g')+')'] for v in sv['checks']],[250,254])
p('The scalar and thermodynamic suite also passes 42/42 checks. Independent smooth-branch endpoint differentiation passes all three slope tests at 30 endpoints. The resolution table distinguishes checks over all saved records from selected independent near-event and midpoint probes; the machine-readable validation files give their exact cases and tolerances. High precision controls tangent solution accuracy, whereas interpolation checks control plotted sampling; neither replaces the other.')
table(['Figures','Sampling treatment and remaining limits'],[['1','Composition midpoint checks plus separate logit-midpoint tests for P_AB/x; finite logit range.'],['2, 8, 14','Exact endpoint nodes preserve genuine phase-average corners. Dotted segments disclose cutoff-limited envelopes/averages.'],['3–7, 11–13','Adaptive, event-separated phase curves; critical markers are separate solved events. Unresolved dilute tails are omitted, not connected.'],['9','Homogeneous analytic components on the checked composition grid; nonzero differences are model consequences.'],['10','Analytic branch formulas with complex-step mixed derivatives, independently checked near events. Exact singular events excluded; panel (b) clips the display to ±150 K.']],[75,429])
p('The offline explorer uses the same potentials on 65 temperatures and 999 compositions, with grid-estimated endpoints. Its live curves have lower numerical resolution and can retain grid artifacts near transitions; the interface and exports state this explicitly. Precision comparisons should use the refined report CSVs. Browser scalar and multi-gap regression tests check implementation agreement, not live-grid convergence.')
h('Data availability')
p('The accompanying package contains all 14 figures as PDF, SVG and PNG files; twelve CSV tables; a column and unit dictionary; an offline interactive explorer; and the calculation and validation files. Each numbered figure has a matching numbered filename. The figure manifest identifies its source CSV tables. Equation set WM-1 fixes all model and parameter conventions used here.')
h('Reference')
p('[1] E. B. Sirota, Local-composition model notes (2026), unpublished research notes. The explicit five-potential specification and derived calculations are given in the present paper.')

page();h('Appendix A. Numerical evaluation and independent benchmarks')
p('The reciprocal contacts can be evaluated in algebraically equivalent forms that avoid cancellation, especially in dilute compositions:')
eq('stable')
p('For smooth-branch slopes in Figure 10, the production mixed derivative uses a complex increment in reduced temperature:')
eq('complex_step')
p('An independent fourth-order centered stencil supplies a step-size check; it is not the production derivative:')
eq('fd')
p('The browser evaluates the temperature response through inverse reduced temperature b. The contact derivatives are:')
eq('contact_derivatives')
p('Applying the chain rule to the two inserted components gives the same total thermodynamic derivatives used in the report:')
eq('widget_thermo')
p('The explorer locates its spinodal overlay from sign changes in the uneven-grid curvature:')
eq('grid_curvature')
page();h('Appendix A (continued). Derivatives and scalar checks')
p('The numerical engine stores Taylor coefficients through order four. Products, quotients, exponentials and logarithms follow the recurrences below; multiplication by n! returns the nth derivative. The same explicit contact functions therefore supply both composition and temperature derivatives.')
eq('ad')
p('The following MF values are independent scalar checks at z = 6 and ε/R = 100 K. The first line compares binodal and spinodal temperatures at x = 0.1; the remaining lines give thermodynamic components at equimolar composition and 300 K:')
eq('benchmarks')
p('A near-critical independent MF benchmark is a = 0.495000066667048 and b = 0.504999933332952 at T = 299.99 K, z = 6 and ε/R = 100 K. It follows by solving the analytic MF binodal equation and is sensitive to composition error that can be hidden by a small tangent residual near criticality.')
p('The supplied validation_benchmarks.csv and slope_validation.csv provide machine-readable checks, including units, parameters and expected values. These permit direct comparison with an independent implementation without digitizing any plotted curve.')
for item in figs:item['caption']=CAPTIONS[int(item['id'][:2])]
(OUT/'figures/manifest.json').write_text(json.dumps(figs,indent=2))
assert set(used)==set(maths),(set(maths)-set(used))
assert [f['number'] for f in figure_sequence]==list(range(1,15))
SimpleDocTemplate(str(REPORT/'binary_mixture_report.pdf'),pagesize=letter,leftMargin=54,rightMargin=54,topMargin=45,bottomMargin=49,title=title,author=author,pageCompression=1).build(story,onFirstPage=footer,onLaterPages=footer)
css='''body{max-width:800px;margin:0 auto;padding:48px 36px;background:white;color:#111;font:18px/1.5 "Times New Roman",Times,serif}h1{font-size:30px;line-height:1.18;text-align:center;margin:0 0 18px}h2{font-size:22px;line-height:1.25;margin:34px 0 14px}p{margin:10px 0;text-align:justify}.author{text-align:center;margin-bottom:24px}.abstract{font-size:17px;line-height:1.5;text-align:justify;margin:16px 20px 28px}.small{font-size:15px}table{width:100%;border-collapse:collapse;font-size:15px;border-top:1px solid #111;border-bottom:1px solid #111;margin:18px 0}th,td{text-align:left;padding:7px 8px;vertical-align:top}th{border-bottom:1px solid #111}.mathblock{position:relative;margin:17px 0;padding:4px 40px 4px 0}.mathline{margin:7px 0;overflow-x:auto;text-align:center}.mathline svg{max-width:100%;height:auto;display:block;margin:auto}.eqno{position:absolute;right:0;top:10px;font-size:16px}figure{margin:22px 0 16px;break-inside:avoid}figure img{width:100%;height:auto;display:block}figcaption{font-size:15.5px;line-height:1.4;text-align:justify;margin-top:12px}@media(max-width:600px){body{padding:24px 18px;font-size:17px}.abstract{margin-left:0;margin-right:0}h1{font-size:27px}table{font-size:12px}th,td{padding:5px}p,figcaption{text-align:left}}@media print{body{max-width:none;padding:0;font-size:11pt}h1{font-size:19pt}h2{font-size:13pt}.mathblock,figure{break-inside:avoid}}'''
(REPORT/'binary_mixture_report.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><link rel="icon" href="data:,"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+'</title><style>'+css+'</style></head><body>'+''.join(ht)+'</body></html>')
(HERE/'equation_groups.json').write_text(json.dumps({k:''.join('<div class="mathline" role="img" aria-label="'+html.escape(l)+'">'+v+'</div>' for l,v in zip(maths[k],vv)) for k,vv in svgs.items()}))
(REPORT/'figure_sequence.json').write_text(json.dumps(figure_sequence,indent=2))
# Full editable manuscript source, matching the content sequence of the PDF/HTML.
def tex(s):
 mapping={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}','𝒥':r'\(\mathcal{J}\)'}
 value=re.sub(r'[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+',lambda m:chr(92)+'textsuperscript{'+m.group().translate(SUPERSCRIPTS)+'}', ''.join(mapping.get(c,c) for c in s))
 for token in ('F_x','T_c','r_c','x_c','J_R','J_U'):value=value.replace(token.replace('_',chr(92)+'_'),chr(92)+'('+token+chr(92)+')')
 return value
latex=[r'\documentclass[11pt]{article}',r'\usepackage[letterpaper,margin=0.75in]{geometry}',r'\usepackage{fontspec,amsmath,unicode-math,graphicx,booktabs,tabularx,float}',r'\setmainfont{Times New Roman}',r'\setmathfont{STIX Two Math}',r'\title{'+tex(title)+'}',r'\author{'+author+'}',r'\date{'+date+'}',r'\begin{document}',r'\maketitle',r'\begin{abstract}',tex(abstract),r'\end{abstract}']
for kind,value in events:
 if kind=='p':latex.append(tex(value)+'\n')
 elif kind=='h':latex.append(r'\section*{'+tex(value)+'}')
 elif kind=='eq':latex.extend([r'\begin{equation}\begin{gathered}',(' '+chr(92)*2+'\n').join(maths[value]),r'\end{gathered}\end{equation}'])
 elif kind=='figure':
  f,caption=value;latex.extend([r'\begin{figure}[H]\centering',r'\includegraphics[width=\linewidth]{../figures/'+f['id']+'.pdf}',r'\caption{'+tex(caption)+'}',r'\end{figure}'])
 elif kind=='table':
  headers,rows=value;latex.extend([r'\begin{center}\small\begin{tabularx}{\linewidth}{'+'X'*len(headers)+'}',r'\toprule',' & '.join(tex(str(v)) for v in headers)+r' \\ \midrule',*[' & '.join(tex(str(v)) for v in r)+r' \\' for r in rows],r'\bottomrule\end{tabularx}\end{center}'])
md=['# '+title,author+' — '+date,'## Abstract',abstract]
for kind,value in events:
 if kind=='p':md.append(value)
 elif kind=='h':md.append('## '+value)
 elif kind=='eq':md.extend('$$\n'+line+'\n$$' for line in maths[value])
 elif kind=='figure':
  f,caption=value;md.extend(['!['+f['title']+'](../figures/'+f['id']+'.png)', 'Figure '+str(int(f['id'][:2]))+'. '+caption])
 elif kind=='table':
  headers,rows=value;clean=lambda v:str(v).replace('|',r'\|');md.extend(['| '+' | '.join(map(clean,headers))+' |','| '+' | '.join(['---']*len(headers))+' |',*['| '+' | '.join(map(clean,row))+' |' for row in rows]])
(REPORT/'binary_mixture_report.md').write_text('\n\n'.join(md)+'\n')
latex.append(r'\end{document}');(REPORT/'binary_mixture_report.tex').write_text('\n'.join(latex)+'\n')
print(f'Research paper built: {len(used)} numbered equation groups, {len(manifest)} mathematical lines, {len(figure_sequence)} integrated figures.')
