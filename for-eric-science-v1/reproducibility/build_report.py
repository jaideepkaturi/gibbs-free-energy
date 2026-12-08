"""Build the science-facing PDF and standalone HTML with embedded vector mathematics."""
from pathlib import Path
from io import BytesIO
import json,base64,html,re
import matplotlib
matplotlib.use('Agg')
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
from svglib.svglib import svg2rlg
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,KeepTogether,Image,Table,TableStyle
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from PIL import Image as PILImage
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
'fd':[r'F_{xr}\simeq\frac{-F_x(r+2d)+8F_x(r+d)-8F_x(r-d)+F_x(r-2d)}{12d}',r'd=\max(10^{-5},10^{-4}r)'],
'contact_derivatives':[r'\frac{\partial q}{\partial b}=-\frac{2}{2/q+1/(x-q)+1/(y-q)}',r'u_A=C^U_{B\mid A},\quad u_B=C^U_{A\mid B},\qquad\frac{\partial u_j}{\partial b}=-u_j(1-u_j)'],
'widget_thermo':[r's=s_{\rm form}+\frac{b}{T}\frac{\partial h_{\rm form}}{\partial b}-b\frac{\partial s_{\rm form}}{\partial b}',r'h=h_{\rm form}+b\frac{\partial h_{\rm form}}{\partial b}-Tb\frac{\partial s_{\rm form}}{\partial b}',r'\frac{\partial s_C}{\partial b}=-R\sum_{ij}\frac{\partial P_{ij}}{\partial b}\ln C_{i\mid j}'],
'grid_curvature':[r'g_{xx,i}\simeq\frac{2}{x_{i+1}-x_{i-1}}\left[\frac{g_{i+1}-g_i}{x_{i+1}-x_i}-\frac{g_i-g_{i-1}}{x_i-x_{i-1}}\right]'],
'stable':[r'q=\frac{2wxy}{w+\sqrt{w^2+4(1-w^2)xy}}',r'd_0=1+D,\quad P_{AA}=\frac{2x^2}{d_0}\left(1+\frac{2(K-1)y}{d_0}\right)',r'P_{BB}=\frac{2y^2}{d_0}\left(1+\frac{2(K-1)x}{d_0}\right)'],
'ad':[r'a_n=\frac{f^{(n)}}{n!},\qquad (ab)_n=\sum_{k=0}^n a_kb_{n-k}',r'c=a/b:\quad c_0=a_0/b_0,\quad c_n=\frac{a_n-\sum_{k=1}^n b_kc_{n-k}}{b_0}',r'c=e^a:\quad c_0=e^{a_0},\quad c_n=\frac{1}{n}\sum_{k=1}^n ka_kc_{n-k}',r'c=\ln a:\quad c_0=\ln a_0,\quad c^{\prime}=a^{\prime}/a,\qquad\sqrt{a}=e^{(\ln a)/2}'],
'benchmarks':[r'x=0.1:\quad r_{{\rm bin},{\rm MF}}=\frac{4.8}{\ln9}=2.18457414390441,\quad r_{{\rm sp},{\rm MF}}=1.08',r'x=0.5,\ T=300\ {\rm K}:\quad g=-481.774503770208\ {\rm J\ mol^{-1}}',r'h=1247.169392722986\ {\rm J\ mol^{-1}},\quad s=5.763146321643979\ {\rm J\ mol^{-1}\ K^{-1}}']}
# Render every mathematical line once; the PDF, HTML and widget share these assets.
svgs={};manifest=[]
for group,lines in maths.items():
 svgs[group]=[]
 for i,latex in enumerate(lines):
  buf=BytesIO();math_to_image('$'+latex+'$',buf,prop=FontProperties(size=12),format='svg',color='#173a42',dpi=220)
  raw=buf.getvalue().decode();raw=raw[raw.index('<svg'):];raw=re.sub(r'<!--.*?-->','',raw,flags=re.S)
  raw=re.sub(r'<g id="patch_1">.*?</g>','',raw,flags=re.S)
  raw=re.sub(r'<metadata>.*?</metadata>','',raw,flags=re.S)
  for ident in set(re.findall(r'id="([^"]+)"',raw)):
   unique=group+'_'+str(i)+'_'+ident
   raw=raw.replace('id="'+ident+'"','id="'+unique+'"').replace('href="#'+ident+'"','href="#'+unique+'"').replace('url(#'+ident+')','url(#'+unique+')')
  name=f'{group}_{i+1:02}.svg';(EQ/name).write_text(raw);svgs[group].append(raw)
  manifest.append(dict(group=group,file='equations/'+name,latex=latex))
(REPORT/'equation_manifest.json').write_text(json.dumps(manifest,indent=2))
(REPORT/'equations.tex').write_text('\\documentclass{article}\n\\usepackage{amsmath,amssymb}\n\\begin{document}\n'+'\n'.join('\\section*{'+k.replace('_',' ')+'}\n'+'\n'.join('\\['+v+'\\]' for v in lines) for k,lines in maths.items())+'\n\\end{document}\n')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyS',fontName='Helvetica',fontSize=10,leading=14,spaceAfter=8,textColor=colors.HexColor('#25373f')))
styles.add(ParagraphStyle(name='H1S',fontName='Times-Roman',fontSize=27,leading=30,spaceAfter=14,textColor=colors.HexColor('#173a42')))
styles.add(ParagraphStyle(name='H2S',fontName='Times-Roman',fontSize=18,leading=21,spaceBefore=13,spaceAfter=10,keepWithNext=True,textColor=colors.HexColor('#173a42')))
styles.add(ParagraphStyle(name='SmallS',fontName='Helvetica',fontSize=8,leading=10.8,spaceAfter=5))
styles.add(ParagraphStyle(name='CaptionS',fontName='Helvetica',fontSize=9,leading=12.4,spaceAfter=8))
story=[];ht=[];eqn=0
esc=html.escape

def p(text,small=False):
 story.append(Paragraph(esc(text),styles['CaptionS' if small else 'BodyS']));ht.append('<p>'+esc(text)+'</p>')
def h(text):
 story.append(Paragraph(esc(text),styles['H2S']));ht.append('<h2>'+esc(text)+'</h2>')
def page():story.append(PageBreak())
def eq(group):
 global eqn
 eqn+=1;items=[]
 for j,raw in enumerate(svgs[group]):
  drawing=svg2rlg(BytesIO(raw.encode()));factor=min(1,444/drawing.width)
  drawing.scale(factor,factor);drawing.width*=factor;drawing.height*=factor
  items.append([drawing,Paragraph('('+str(eqn)+')' if j==0 else '',styles['SmallS'])])
 t=Table(items,colWidths=[450,30],hAlign='LEFT');t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
 story.append(KeepTogether([t,Spacer(1,7)]))
 ht.append('<div class="mathblock"><span class="eqno">('+str(eqn)+')</span>'+''.join('<div class="mathline" role="img" aria-label="'+esc(l)+'">'+s+'</div>' for l,s in zip(maths[group],svgs[group]))+'</div>')
def table(headers,rows,widths=None):
 data=[[Paragraph(esc(str(v)),styles['SmallS']) for v in r] for r in [headers]+rows]
 t=Table(data,colWidths=widths or [480/len(headers)]*len(headers),repeatRows=1,hAlign='LEFT');t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e4ede8')),('LINEBELOW',(0,0),(-1,0),.5,colors.HexColor('#294e54')),('LINEBELOW',(0,1),(-1,-1),.3,colors.HexColor('#ccd7d4')),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]));story.extend([t,Spacer(1,9)])
 ht.append('<table><thead><tr>'+''.join('<th>'+esc(str(v))+'</th>' for v in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+esc(str(v))+'</td>' for v in r)+'</tr>' for r in rows)+'</tbody></table>')
def footer(c,d):
 c.saveState();c.setStrokeColor(colors.HexColor('#baccc7'));c.line(54,41,558,41);c.setFont('Helvetica',8);c.setFillColor(colors.HexColor('#526963'));c.drawString(54,29,'Binary-mixture phase equilibria | WM-1 | 7 December 2026');c.drawRightString(558,29,str(d.page));c.restoreState()

title='Binary-mixture phase equilibria'
story.append(Paragraph(title,styles['H1S']));ht.append('<h1>'+title+'</h1>')
p('Contact renormalization, entropy choice and temperature scaling')
p('Jaideep Katuri | Calculations for Eric B. Sirota | 7 December 2026',True)
h('Principal results')
p('Five symmetric binary free energies are compared at a common unlike-contact energy and coordination. The contact rule and entropy expression are varied independently, separating renormalization effects from entropy effects. The calculations resolve global coexistence, spinodals, critical points, phase-boundary slopes and homogeneous/equilibrium energy and entropy.')
rows=[]
for m,v in summary['models'].items():
 r=v['highest_ordinary_critical_r'];o=v['offcenter_candidates'];xs=f"{o[0]['x']:.6f}, {1-o[0]['x']:.6f}" if o else '0.500000'
 rows.append([m,f'{100*r:.6f}',xs,'Off-center pair' if o else 'Centered'])
table(['Model','Upper Tc (K)','Critical composition(s)','Critical structure'],rows,[54,94,184,148])
p('R-S and U-C exhibit paired off-center critical points. R-S has two three-phase events and a reentrant central single-phase region; U-S also recovers a stable central region at low temperature. R-C and U-C have almost the same upper critical temperature, yet their coexistence topology differs substantially.')
p('Temperature-dependent contacts make the contact-energy and entropy terms in the free-energy expression differ from the thermodynamic enthalpy and entropy derived from g. Both decompositions are tabulated. At fixed coordination, changing the contact-energy scale multiplies every transition temperature by the same factor.')
p('Figures 1-5 compare phase boundaries and temperature scales; Figures 6-9 show free energies, components and contact balance; Figures 10-14 resolve slopes, dilute tails, phase topology, pairwise comparisons and low/high-temperature components. All plotted values are supplied as CSV data.',True)
page();h('1. Definitions and parameter convention')
p('The mixture consists of equal-size A and B species in an incompressible, pressure-independent mixing model. All free energies and enthalpies are per mole of sites; entropies are per mole of sites per kelvin. Pure-component mixing references are zero. All logarithms are natural, and endpoint terms use the continuous limit 0 ln 0 = 0. The first index of P denotes the neighbor and the second the central species.')
eq('notation')
p('The unlike-contact energy is positive and temperature independent; both like-contact energies are zero. Epsilon is measured per mole of contacts, while the factor z/2 converts oriented contact weights into energy per mole of sites. The same physical parameters are used for all five models. The mean-field model sets the 300 K calibration.')
eq('parameters')
p('R denotes reciprocal, renormalized contacts. U denotes independently normalized two-fluid local contacts. S denotes ideal single-site entropy; C denotes conditional-neighbor entropy. These labels refer to the formulas below. The U comparator is the local-fraction construction, rather than the conventional NRTL excess-Gibbs parameterization.')
table(['Label','Contact rule','Entropy in the potential'],[['MF','Random contacts','Ideal single-site'],['R-S','Reciprocal renormalized','Ideal single-site'],['R-C','Reciprocal renormalized','Conditional neighbor'],['U-S','Two-fluid local fractions','Ideal single-site'],['U-C','Two-fluid local fractions','Conditional neighbor']],[54,220,206])
page();h('2. Local contacts and five free energies')
p('A reciprocal contact population satisfies normalization, bulk composition balance and pair symmetry. For a symmetric binary Boltzmann kernel, both marginals can be imposed using a single unlike-contact variable q.')
eq('constraints');eq('rcontacts')
p('The two-fluid construction normalizes each central-species column independently:')
eq('ucontacts')
p('Each U column sums to one, but the neighbor marginal and pair reciprocity generally differ from their bulk-balanced values away from equimolar composition. Figure 9 measures both residuals.')
page();h('Entropy and free-energy definitions')
p('The two entropy choices are the ideal site entropy and one conditional-neighbor entropy per site. Combining each with the same contact-energy expression gives the four local-composition models; random contacts recover the mean-field baseline.')
eq('entropy');eq('potentials')
p('For R contacts, J_R = B_R - L and the conditional entropy equals the ideal entropy minus R times the pair mutual information, B_R - 2L. For U, J_U = B_U - L still follows from the central-species marginal; the bulk-balanced mutual-information identity does not apply.')
p('No coordination multiplier or additional ideal term is included in s_C. The choice is therefore explicit: replacing this conditional entropy by a pair-counting entropy defines a different potential. All following results use precisely the five functions above.')
page();h('3. Thermodynamic components')
p('Phase equilibria follow from g. Thermodynamic entropy and enthalpy require total temperature derivatives at fixed composition, contact energy and coordination, including the temperature response of local contacts:')
eq('components')
p('To compare the thermodynamic quantities with the terms inserted into the potential, write the latter as H and a logarithmic entropy function. Here the calligraphic J represents L for S and J_R or J_U for C.')
eq('mismatch')
p('The differences vanish for MF. At 100 K the maximum component differences over the composition grid are:')
rows=[]
for m,v in summary['consistency'].items():rows.append([m,f"{v['at_T100K_max_abs_h_thermo_minus_form_J_mol']:.6g}",f"{v['at_T100K_max_abs_s_thermo_minus_form_J_mol_K']:.6g}"])
table(['Model','max |h - h_form| (J/mol)','max |s - s_form| (J/mol/K)'],rows,[54,213,213])
p('Equal maxima for R and U occur at their shared equimolar contact state; they do not imply equal component curves. Figure 8 shows the full composition dependence.')
h('Contact stationarity')
eq('stationarity')
p('The reciprocal odds relation is stationary with respect to q for R-C at z=2. At the default z=6, the closure is not the minimizer of that particular energy/conditional-entropy functional. This explains why the internal contact response contributes to the thermodynamic derivative; it must be retained when evaluating h and s.')
page();h('4. Phase equilibrium, stability and slopes')
p('Each coexistence pair is obtained from a common tangent that supports the full free-energy curve. The construction retains all disconnected intervals, including asymmetric intervals in a symmetric potential.')
eq('equilibrium');eq('chemical');eq('critical')
p('A centered curvature zero with a negative fourth derivative is a local stability threshold. Ordinary criticality additionally requires global stability; the resulting phase diagram need not have its critical composition at one half.')
p('For an overall composition between two coexisting endpoints, equilibrium components follow the endpoint lever rule:')
eq('lever')
p('At an exact three-phase degeneracy, equilibrium g is unique while the phase fractions and corresponding h/s decomposition need not be. The tabulated component snapshots avoid the exact three-phase temperatures.')
page();h('Boundary derivatives and temperature scaling')
p('Differentiating both endpoint tangent conditions gives the branch slopes. The secant derivative below includes the endpoint motion; its contributions cancel by the common-tangent conditions.')
eq('slopes')
p('Each branch is differentiated separately. The natural-logit derivative removes the coordinate divergence from converting a small change in dilute composition into a large logarithmic change.')
eq('scaling')
p('Epsilon scaling holds because each potential has the form epsilon times F(x,RT/epsilon,z), with fixed z and no additional energy scale. A common-energy comparison and a normalization by each model\'s own upper Tc answer different questions; both are plotted. Figure 5 uses epsilon/R = 50, 100 and 200 K, with temperature on the horizontal axis.')
page();h('5. Phase topology and concentration regimes')
p('At z=6, the R-S side gaps emerge below 163.743 K, join at 162.562 K into one outer coexistence interval, and split again below 48.0895 K as a central single-phase region becomes stable. U-S shows the low-temperature central region below 48.0139 K. The U-C side gaps merge below 165.122 K; its lower-temperature positive center curvature describes a metastable central branch.')
rows=[]
for m,v in summary['models'].items():
 for a in v['triple_events']:rows.append([m,f"{a['T_K']:.6f}",f"{a['x_a']:.10g}",'0.5',f"{a['x_b']:.10g}"])
table(['Model','Three-phase T (K)','A-poor x','Middle x','A-rich x'],rows,[45,110,110,105,110])
p('The center thresholds below have negative fourth derivative and are distinct from the ordinary critical points in the opening table.')
rows=[]
for m,v in summary['models'].items():
 for a in v['center_thresholds']:
  if a['F_xxxx']<0:rows.append([m,f"{a['T_K']:.6f}",f"{a['F_xxxx']:.6f}"])
table(['Model','Center threshold T (K)','Fourth derivative of F'],rows,[60,210,210])
p('Changing the contact rule from U to R lowers the S upper critical temperature by 58.408 K and creates an off-center critical pair. With C entropy, the upper critical temperatures differ by only 0.0586 K, but R-C remains centered while U-C has off-center criticality and a three-phase merger. Changing S to C therefore has a different effect in the R and U families.')
h('Dilute behavior')
eq('tails')
p('The U-C outer composition becomes double-exponentially small as r decreases. The dilute calculation therefore retains a finite composition cutoff rather than replacing an unresolved tail by exactly pure material. Figures 2, 9 and 11 show the resolved tails; Figure 10 distinguishes slopes in composition and logit coordinates.')
page();h('6. Numerical method and checks')
p('The composition domain is [10^-10, 1-10^-10], using a linear central grid, logarithmic tails and their mirror. A lower convex hull brackets all coexistence intervals. Bounded common-tangent refinement in logit coordinates avoids the trivial equal-composition solution; supporting lines are checked on the full sampled grid. Composition derivatives through fourth order and the total temperature derivative are propagated algebraically through the contact functions.')
p('There are 357 sampled temperatures per model over 15-360 K, with extra points near transition events. Component snapshots use 20, 40, 48, 100, 160, 163, 170, 200, 250 and 330 K. The main phase plots use refined, uncensored intervals. Solver status, tangent residuals and boundary cutoffs remain in the CSV files.')
eq('fd')
table(['Validation','Result'],[['Main numerical checks','42/42 pass'],['Endpoint shift under doubled composition grid','Maximum 8.56 x 10^-10 in 11 selected cases'],['Accepted production tangent residual','Maximum 1.505 x 10^-7 in dimensionless F_x'],['Slope check at 30 selected endpoints','Scaled dx/dr error <= 2.30 x 10^-6'],['Mixed derivative, complex-step comparison','Scaled error <= 3.75 x 10^-12'],['Python / browser scalar values','135 comparisons; max scaled difference 1.48 x 10^-13'],['Browser multi-gap topology fixtures','6/6 pass']],[260,220])
p('The production trace includes 112 cutoff-limited intervals and 24 uncensored endpoint rows that fail the refinement threshold; these are retained as flagged diagnostics. Global support and gap detection are finite-grid tests. Boundary derivatives at critical coalescence or exact three-phase degeneracy are excluded from the smooth-branch comparison.',True)
eq('benchmarks')
p('The offline explorer uses 65 temperatures and 999 compositions and recalculates the same potentials. Its endpoints are grid estimates; the CSV/report boundaries are refined. All equation rendering in this report and the explorer is embedded and works offline.',True)
page();h('7. Figure atlas and data')
table(['Figures','Scientific comparison','CSV inputs'],[['1-4','Linear/logit phase boundaries and temperature normalizations','binodal; spinodal; critical events'],['5','Contact-energy scaling','epsilon_temperature_scaling'],['6-8','Free energy, thermodynamic components and component differences','free_energy_components_and_equilibrium'],['9','Contact balance and dilute limits','free_energy_components_and_equilibrium'],['10-12','Slopes, dilute wings, reentrance and off-center criticality','binodal; phase_census; critical events'],['13-14','Pairwise models and low/high-temperature components','binodal; free_energy_components_and_equilibrium']],[55,240,185])
p('Every figure is available separately as vector PDF/SVG and 320-dpi PNG. The eight CSV tables include all numerical results plus scalar and slope-validation benchmarks. DATA_DICTIONARY.md defines the columns, units and plotting filters. Model IDs and the WM-1 equation-set identifier are common across the report, data, figures and explorer.')
p('To plot precise coexistence points, select censored=False and refined=True. Each gap has two endpoint rows and a gap ID local to that temperature; gap IDs should not be connected blindly across mergers. Full mirrored compositions are already included.',True)
p('Reference: E. B. Sirota, Local-composition model notes (2026), unpublished research notes. The present equations define the specific five-model calculation; analytic derivations and numerical checks are supplied below and in the accompanying calculation files.',True)
for i,f in enumerate(figs,1):
 page();h(f"Figure {i}. {f['title']}")
 image=OUT/'figures'/f"{f['id']}.png";w0,h0=PILImage.open(image).size;scale=min(480/w0,480/h0)
 story.append(Image(str(image),width=w0*scale,height=h0*scale));story.append(Spacer(1,10))
 p(f['caption']);p('Data: '+', '.join(f['data'])+'. Parameters: z=6; epsilon/R=100 K unless varied in Figure 5.',True)
 ht.append('<figure><img alt="'+esc(f['title'])+'" src="data:image/png;base64,'+base64.b64encode(image.read_bytes()).decode()+'"></figure>')
page();h('Appendix. Analytic relations and evaluation formulas')
p('The mean-field stationarity and curvature equations give closed-form coexistence and spinodal temperatures:')
eq('mf')
p('The four center-curvature expressions provide independent checks and show why a center zero need not be an ordinary critical point:')
eq('centercurvature')
p('For R-S, simultaneous second- and third-derivative conditions at an off-center composition reduce to:')
eq('offcenter')
page();h('Stable contact evaluation and temperature response')
p('The following algebraic forms avoid cancellation in the reciprocal contact probabilities:')
eq('stable')
p('For the browser implementation, differentiating with respect to b gives compact contact-response formulas:')
eq('contact_derivatives');eq('widget_thermo')
p('The grid-spinodal overlay interpolates sign changes of the uneven-grid curvature:')
eq('grid_curvature')
page();h('Derivative propagation')
p('The numerical engine stores truncated Taylor coefficients through order four. Products, divisions, exponentials and logarithms obey the following recurrences. Multiplication by n! recovers the nth derivative. This propagates composition and temperature derivatives through the same explicit contact formulas.')
eq('ad')
p('The scalar fixtures and independently computed analytic relations test this derivative implementation. The CSV benchmarks permit comparison against another implementation without digitizing figures.')
h('Scientific conclusions')
p('Contact renormalization and entropy choice change both the location and topology of phase boundaries. The R-S/U-S comparison isolates a substantial upper-critical-temperature shift; the R-C/U-C comparison shows that nearly coincident upper critical temperatures can coexist with different critical compositions and three-phase structure. Boundary slopes and dilute tails therefore carry information that a single Tc comparison misses.')
p('The contact-energy/entropy decomposition and the total-temperature-derivative decomposition are distinct for the four local-composition potentials. Reporting both identifies the thermodynamic consequences of the chosen closure and entropy functional. Their separation is essential for comparing homogeneous and phase-separated states on a common basis.')
SimpleDocTemplate(str(REPORT/'binary_mixture_report.pdf'),pagesize=letter,leftMargin=54,rightMargin=54,topMargin=48,bottomMargin=56,title=title,author='Jaideep Katuri',pageCompression=1).build(story,onFirstPage=footer,onLaterPages=footer)
css='body{max-width:1000px;margin:0 auto;padding:44px 30px;background:#fffefa;color:#243840;font:17px/1.65 Georgia,serif}h1{font:42px/1.1 Georgia,serif}h2{font:29px/1.2 Georgia,serif;margin-top:45px;border-top:1px solid #a4bbb0;padding-top:20px}table{width:100%;border-collapse:collapse;font:14px/1.5 Arial,sans-serif}th,td{text-align:left;padding:10px;border-bottom:1px solid #c6d5ce;vertical-align:top}th{background:#e4ede8}.mathblock{position:relative;margin:20px 0;padding:12px 38px 12px 12px;background:#f0f4ef;border-left:2px solid #4c8278}.mathline{margin:8px 0;overflow-x:auto}.mathline svg{max-width:100%;height:auto;display:block}.eqno{position:absolute;right:10px;top:14px;font:13px Arial;color:#536a64}figure{margin:24px 0}figure img{width:100%;height:auto}@media(max-width:600px){body{padding:18px}table{font-size:11px}th,td{padding:6px}}@media print{body{font-size:11pt}.mathblock,figure{break-inside:avoid}}'
(REPORT/'binary_mixture_report.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><link rel="icon" href="data:,"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+'</title><style>'+css+'</style></head><body>'+''.join(ht)+'</body></html>')
# Pre-rendered equation groups also power the offline explorer.
(HERE/'equation_groups.json').write_text(json.dumps({k:''.join('<div class="mathline" role="img" aria-label="'+esc(l)+'">'+v+'</div>' for l,v in zip(maths[k],vv)) for k,vv in svgs.items()}))
print(f'Report built: {eqn} numbered equation groups; {len(manifest)} rendered mathematical lines; {len(figs)} figure families.')
