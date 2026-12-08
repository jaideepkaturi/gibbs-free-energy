from pathlib import Path
import json,csv,html,base64,shutil,textwrap
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,KeepTogether,Image,Table,TableStyle,Preformatted
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from PIL import Image as PILImage
HERE=Path(__file__).resolve().parent
OUT=HERE.parent if HERE.name=='reproducibility' else HERE.parents[1]/'outputs/eric-research-v1';REPORT=OUT/'report';REPORT.mkdir(exist_ok=True)
meta=json.loads((HERE/'docs/REPORT_TEXT.json').read_text());summary=json.loads((OUT/'reproducibility/results_summary.json').read_text());valid=json.loads((OUT/'reproducibility/validation.json').read_text());figs=json.loads((OUT/'figures/manifest.json').read_text())
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyResearch',fontName='Helvetica',fontSize=10,leading=14.3,spaceAfter=9,textColor=colors.HexColor('#243640')))
styles.add(ParagraphStyle(name='SectionResearch',fontName='Times-Bold',fontSize=19,leading=22,spaceBefore=14,spaceAfter=13,keepWithNext=True,textColor=colors.HexColor('#173b45')))
styles.add(ParagraphStyle(name='CaptionResearch',fontName='Helvetica',fontSize=9,leading=12.5,spaceAfter=9,textColor=colors.HexColor('#384e55')))
styles.add(ParagraphStyle(name='SmallResearch',fontName='Helvetica',fontSize=8,leading=10.8,spaceAfter=6))
styles.add(ParagraphStyle(name='EquationResearch',fontName='Courier',fontSize=8.25,leading=12,spaceBefore=2,spaceAfter=7,leftIndent=8,borderPadding=8,backColor=colors.HexColor('#eef2ef')))
styles.add(ParagraphStyle(name='CoverResearch',fontName='Times-Roman',fontSize=32,leading=35,spaceAfter=20,textColor=colors.HexColor('#173b45')))
styles.add(ParagraphStyle(name='SubResearch',fontName='Helvetica',fontSize=13,leading=18,spaceAfter=15,textColor=colors.HexColor('#526966')))
story=[];md=[];ht=[]
def clean(s):
 return str(s).replace('−','-').replace('–','-').replace('—','-').replace('≥','>=').replace('≤','<=').replace('≈','~').replace('ε','epsilon').replace('×','x').replace('Δ','Delta').replace('Σ','sum').replace('·',' / ')
def p(s,small=False):
 s=clean(s);story.append(Paragraph(html.escape(s),styles['CaptionResearch' if small else 'BodyResearch']));md.append(s+'\n');ht.append('<p>'+html.escape(s)+'</p>')
def h(s):
 s=clean(s);story.append(Paragraph(html.escape(s),styles['SectionResearch']));md.append('## '+s+'\n');ht.append('<h2>'+html.escape(s)+'</h2>')
def eq(label,s):
 s=clean(s);text='('+label+')\n'+s
 lines=[]
 for line in text.splitlines():lines.extend(textwrap.wrap(line,83,break_long_words=False,break_on_hyphens=False) or [''])
 story.append(KeepTogether([Preformatted('\n'.join(lines),styles['EquationResearch'])]));md.append('```text\n'+text+'\n```\n');ht.append('<pre>'+html.escape(text)+'</pre>')
def table(headers,rows,widths=None):
 data=[[Paragraph(html.escape(clean(c)),styles['SmallResearch']) for c in row] for row in [headers]+rows]
 t=Table(data,colWidths=widths or [468/len(headers)]*len(headers),repeatRows=1,hAlign='LEFT');t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dfe9e4')),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,0),.7,colors.HexColor('#173b45')),('LINEBELOW',(0,1),(-1,-1),.3,colors.HexColor('#d7dfdc')),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),6)]));story.extend([t,Spacer(1,10)])
 md.append('| '+' | '.join(map(str,headers))+' |\n|'+'|'.join(['---']*len(headers))+'|\n'+'\n'.join('| '+' | '.join(str(v).replace('|','/') for v in row)+' |' for row in rows)+'\n')
 ht.append('<table><thead><tr>'+''.join('<th>'+html.escape(str(x))+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(str(x))+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table>')
def page():story.append(PageBreak())
def section(sec):
 h(sec['title'])
 for t in sec.get('paragraphs',[]):p(t)
 for label,t in sec.get('equations',[]):eq(label,t)

def footer(canvas,doc):
 canvas.saveState();canvas.setStrokeColor(colors.HexColor('#b4c4bf'));canvas.setLineWidth(.4);canvas.line(54,41,558,41);canvas.setFont('Helvetica',8);canvas.setFillColor(colors.HexColor('#526966'));canvas.drawString(54,29,'WM-1 | Explicit provisional models | 7 December 2026');canvas.drawRightString(558,29,str(doc.page));canvas.restoreState()
# Cover
story.append(Spacer(1,46));story.append(Paragraph('RESEARCH WORKING PAPER',styles['SubResearch']));story.append(Paragraph(meta['title'],styles['CoverResearch']));story.append(Paragraph(meta['subtitle'],styles['SubResearch']));story.append(Spacer(1,20));p(meta['status']);p(meta['version']);p('Prepared for Eric B. Sirota and Jaideep Katuri. All scientific results in this release are conditional on the explicitly declared WM-1 interpretations.');p('Companion assets: CSV data, separate PDF/SVG/PNG plots, an offline HTML explorer, complete equations, source photographs, reproduction code and validation records.');p('This is a complete first working-model research package. It is ready for equation review and numerical exploration; it does not claim final confirmation of the source terminology.');md.insert(0,'# '+meta['title']+'\n');ht.insert(0,'<h1>'+meta['title']+'</h1>');page()
h('Abstract')
p('Five explicit symmetric binary mixing free energies are constructed from the supplied local-composition model and email requirements. Single entropy is interpreted as ideal site entropy, corrected entropy as conditional neighbor entropy, renormalized contacts as the reciprocal Boltzmann construction, and the NRTL-labelled comparator as the photographed unbalanced two-fluid construction. The default coordination is z=6 and the unlike-contact energy is epsilon/R=100 K, giving a 300 K mean-field critical temperature. All interpretations are provisional and authorized for this exploratory comparison.')
p('The highest ordinary critical temperatures are 300.000 K (MF), 163.743 K (R-S), 200.000 K (R-C), 222.151 K (U-S) and 200.059 K (U-C). R-S and U-C have paired off-center critical compositions. R-S exhibits upper and lower three-phase degeneracies, and U-S exhibits a lower three-phase degeneracy. These features are missed by a solver restricted to one symmetric coexistence gap. Center-curvature zeros with negative fourth derivative are local stability thresholds rather than ordinary critical points.')
p('Temperature-dependent contacts also make the assigned contact energy and inserted entropy differ from thermodynamic enthalpy and entropy derived from the same free energy. That distinction is retained in every dataset. Forty-two numerical checks pass; independent source-only derivations reproduce the principal critical and triple-event values. The production domain is 15-360 K with composition tails down to 10^-10. Censored tails and failed endpoint refinements are explicit. Fourteen plot families, full-precision CSVs and an offline parameter explorer accompany the report.')
h('Reading map')
table(['Part','What it establishes'],[['Specification','Background, units, contact probabilities, five scalar potentials and their source-to-interpretation mapping.'],['Thermodynamics and methods','Temperature derivatives, common tangents, global convexification, critical classification and numerical tolerances.'],['Results','Critical/triple events, model comparisons, component consistency, dilute behavior and temperature scaling.'],['Figure atlas','Every report plot with its source CSV and interpretation. Separate vector/raster files are provided.'],['Reproduction and provenance','Validation records, CSV dictionary, widget usage, assumptions and actual research references.']],[110,358])
page()
for sec in meta['sections'][:9]:
 section(sec)
 if sec['title'] in ('Notation, units and reference state','The five complete free-energy definitions','Equilibrium, stability and temperature scaling','Numerical methods and reproducibility'):page()
# Additional exact numerical formulas
h('Branch slopes and low-temperature diagnostics')
p('The branch derivative below follows by differentiating both endpoint tangent conditions. It permits asymmetric coexistence pairs. F_xr is evaluated by a fourth-order centered difference in r of the analytic F_x; the step is max(10^-5,10^-4 r). The derivative is not reported at exact critical or triple degeneracy, and values from unrefined or censored intervals should not be used. The right-hand slope panel clips the view to +/-150 K; the CSV retains the full values.')
eq('E27','sigma=[F(b,r)-F(a,r)]/(b-a)\nsigma_r=[F_r(b,r)-F_r(a,r)]/(b-a)\nda/dr=[sigma_r-F_xr(a,r)]/F_xx(a,r)\ndb/dr=[sigma_r-F_xr(b,r)]/F_xx(b,r)\ndT/dx=(epsilon/R)/(dx/dr)')
eq('E28','F_xr(x,r) ~ [-F_x(x,r+2h)+8F_x(x,r+h)\n                 -8F_x(x,r-h)+F_x(x,r-2h)]/(12h)\nh=max(1e-5,1e-4 r)')
p('For U-C, the small-x expansion at fixed r and x much smaller than w explains why a finite grid eventually loses the outer coexistence endpoint. The following is an asymptotic diagnostic only, not a replacement for a resolved supporting-tangent calculation.')
eq('E29','F_U-C ~ x[z(1+w)/2-w(1+r)+rw ln x]\nln x_bin ~ 1/r-z(1+w)/(2rw), w=exp(-1/r)\nMF: r_bin ~ z/ln(1/x), x -> 0')
p('The U-C dilute endpoint is double-exponentially small as r tends to zero. The report therefore does not extrapolate a grid endpoint to an exactly pure finite-temperature phase. The dimensionless scaling study changes epsilon/R to 50, 100 and 200 K, retaining every other equation and parameter.')
page()
h('Results: critical points and global phase topology')
p('The table reports the highest ordinary critical temperature supported by the derivative test, positive fourth derivative, sampled global support and independent calculations. The many printed digits in CSVs are reproducibility values; they are not experimental measurement precision.')
rows=[]
for m,v in summary['models'].items():
 rc=v['highest_ordinary_critical_r'];oc=[c for c in v['offcenter_candidates'] if c['F_xxxx']>0]
 xx=f"{oc[0]['x']:.9f}, {1-oc[0]['x']:.9f}" if oc else '0.500000000'
 rows.append([m,f'{100*rc:.6f}',xx,'Paired off-center' if oc else 'Centered'])
table(['Model','Upper Tc (K)','Critical composition(s)','Character'],rows,[50,90,195,133])
p('Renormalization is not a uniform vertical shift of the two-fluid phase diagram. With ideal entropy, R-S lowers the upper critical temperature by about 58.41 K relative to U-S and changes its topology from a centered critical point to a pair of off-center critical points. With conditional entropy, R-C and U-C have nearly equal upper critical temperatures (about 0.0586 K apart), yet R-C has a centered critical point whereas U-C has two off-center critical points and a three-phase merger. A critical-temperature comparison alone would conceal the largest structural difference.')
p('Within the R family, changing the inserted entropy from ideal to conditional raises the upper critical temperature from 163.743 K to 200 K and removes the reentrant central stable interval found in R-S. Within U, the same entropy-label change lowers the upper critical temperature from 222.151 K to 200.059 K and introduces paired off-center criticality. These signs are properties of the specified potentials, not universal statements about entropy corrections.')
h('Three-phase degeneracies and stability thresholds')
rows=[]
for m,v in summary['models'].items():
 for c in v['triple_events']:rows.append([m,f"{c['T_K']:.6f}",f"{c['x_a']:.10g}",'0.5',f"{c['x_b']:.10g}"])
table(['Model','T (K)','x_A-poor','Middle x','x_A-rich'],rows,[50,84,120,70,144])
p('For R-S, two side miscibility gaps appear below 163.743 K, join at 162.562 K into one outer coexistence interval, then split again below 48.0895 K as a central homogeneous mixture becomes globally stable. U-S similarly develops a globally stable central interval below 48.0139 K. U-C side gaps join at 165.122 K; its later recovery of positive equimolar curvature is only local metastability, because the central phase remains above the global tangent.')
rows=[]
for m,v in summary['models'].items():
 for c in v['center_thresholds']:
  if c['F_xxxx']<0:rows.append([m,f"{c['T_K']:.6f}",f"{c['F_xxxx']:.6f}"])
table(['Model','Center threshold T (K)','F_xxxx < 0; not ordinary Tc'],rows,[64,180,224])
p('At an exact three-phase degeneracy, g_eq is unique but its decomposition into phase fractions need not be. Lever-rule h and s at that temperature can depend on the chosen phase representation, and the equilibrium temperature derivative may jump. The component snapshots avoid the exact listed triple temperatures.')
page()
h('Results: energy, entropy and contact balance')
p('At 100 K, the maximum absolute discrepancies over the exported composition grid are shown below. The identities g=h_th-Ts_th and g=h_form-Ts_form both hold, but the components are not interchangeable. The equal maxima in R and U do not imply equal curves; the largest values occur at the shared equimolar contact state.')
rows=[]
for m,v in summary['consistency'].items():rows.append([m,f"{v['at_T100K_max_abs_h_thermo_minus_form_J_mol']:.6g}",f"{v['at_T100K_max_abs_s_thermo_minus_form_J_mol_K']:.6g}",f"{v['at_T100K_max_abs_reciprocity']:.6g}"])
table(['Model','max |h_th-h_form| J/mol','max |s_th-s_form| J/mol/K','max |P_AB-P_BA|'],rows,[45,142,153,128])
p('MF satisfies the component derivative identities exactly apart from rounding. R preserves contact reciprocity and both bulk marginals, but retains the thermodynamic component mismatch when its closure is combined with the assigned entropies. U adds a nonzero reciprocal-contact imbalance away from equimolar composition. These are distinct issues and are displayed separately in Figures 8 and 9.')
p('Figures 6, 7 and 14 distinguish homogeneous curves from the globally convexified equilibrium branches, including temperatures above all upper critical points and below them. Dashed equilibrium enthalpy and entropy follow the endpoint lever rule for the thermodynamically differentiated components. Censored intervals use the declared truncated-domain approximation and are flagged in the tables.')
h('Results: scales, slopes and dilute limits')
p('The shared physical-energy comparison, each-model critical normalization and epsilon-scaling study answer different questions. Holding epsilon fixed compares the models under the same declared interaction energy. Scaling each by its own upper Tc tests shape and topology, which do not collapse across the five models. Multiplying epsilon within any one fixed-z model, in contrast, produces exact multiplicative physical-temperature scaling because its scalar function depends on temperature only through r=RT/epsilon.')
p('Coexistence slopes vary strongly by branch and can reverse sign where the central stable region reappears. A single dT/dx curve without branch identity is therefore inadequate. The logit derivative suppresses the trivial endpoint-coordinate divergence and reveals different tail behaviors. Both slopes and all endpoints are in binodal.csv; spinodal.csv remains a separate local-stability dataset.')
p('The dilute study resolves only endpoints inside [10^-10,1-10^-10] and the stated temperature range. At 112 sampled coexistence intervals at least one endpoint reaches the domain edge. There are also 24 uncensored endpoint rows whose tangent refinements fail the 2x10^-7 dimensionless derivative residual criterion. Those records are retained as diagnostics but excluded from the primary phase plots and accepted scaling subsets. Their absence from a plot is not an assertion that the phase boundary terminates there.')
page()
h('Numerical validation and reproducibility benchmarks')
p(f"The validation suite passes {sum(v['passed'] for v in valid['checks'])} of {len(valid['checks'])} checks. The independent review separately derived or recomputed the critical and triple-event values. Neither exercise confirms the physical interpretation of the open source terminology; they check the mathematics and numerical implementation of WM-1.")
checks=['First x and r derivatives versus independent complex step','Contact normalization','Renormalized contact bulk marginals','Renormalized contact odds identity','Composition symmetry','Tangent endpoint stability under 2x grid refinement','Resolved tangent residuals in refinement cases']
rows=[]
for c in valid['checks']:
 if c['name'] in checks:rows.append([c['name'],f"{c['max_absolute_error']:.3g}",f"{c['tolerance']:.3g}"])
table(['Check','Maximum error','Tolerance'],rows,[324,72,72])
p('The composition refinement compares 11 selected cases, including dilute endpoints, multi-gap regions and near-critical states. Refined endpoint changes are below 8.6x10^-10 in those cases. This sample does not certify every point arbitrarily close to a singularity. Across the full accepted production trace the maximum tangent residual is 1.505x10^-7; global support is checked on a finite grid. Values failing refinement remain flagged.')
eq('E30','MF benchmark, x=0.1:\nr_bin=4.8/ln(9)=2.18457414390441\nr_spin=1.08\nMF at x=0.5, T=300 K:\ng=-481.774503770208 J/mol\nh=1247.169392722986 J/mol\ns=5.763146321643979 J/(mol K)')
p('Supplementary slope checks cover 30 endpoints on ten smooth model/temperature cases. F_xr agrees with complex-step differentiation to 3.75x10^-12 in scaled error; halving its finite-difference step changes it by at most 3.37x10^-11. Differentiating separately recomputed coexistence endpoints gives dx/dr within 2.30x10^-6 using |difference|/max(1,|reference|). These checks exclude exact degeneracies. The full comparisons are in slope_validation.csv and slope_validation.json; shared scalar benchmarks are also supplied as validation_benchmarks.csv.')
p('The cross-language fixture check compares 135 scalar values between Python and the browser implementation, including g, both component definitions and all four oriented probabilities. The maximum scaled discrepancy is 1.48x10^-13 against a 10^-10 tolerance. Six separate phase-topology cases check the widget hull. The browser phase endpoints intentionally remain coarser than the refined production endpoints.')
p('All validation records and executable definitions accompany the outputs. The production CSVs retain 357 sampled temperatures per model and ten component snapshots, as documented in the data dictionary.')
page()
h('Coverage of Eric\'s requested assets')
coverage=[['Five variants and pairwise comparisons','Figs. 1-4, 13; equation E11'],['Linear/logit x, mirrored values, dilute wings','Figs. 1-2, 9, 11; binodal.csv and spinodal.csv'],['T, RT/epsilon and each-model reduced T','Figs. 1, 3-4'],['Room-temperature scale and varying epsilon','E3; Fig. 5; epsilon_temperature_scaling.csv'],['Critical-temperature and phase-topology comparison','Results tables; Fig. 12; critical_and_triple_events.csv'],['Boundary values/slopes across regimes','Figs. 10-13; branch-aware binodal.csv'],['Free energy, enthalpy and entropy above/below Tc','Figs. 6-8, 14; component CSV with homogeneous/equilibrium values'],['Reusable data, separate plots, interactive tools','data/, figures/, widgets/index.html; manifest and instructions']]
table(['Request','Location'],coverage,[240,228])
p('The numerical limits and provisional definition choices are part of this coverage, rather than missing curve segments to be filled with an invented extrapolation. The original handoff requirements R1-R13 are retained in the package for detailed traceability.')
page()
# Every separately supplied figure embedded in report.
for i,f in enumerate(figs,1):
 h('Figure '+str(i)+'. '+f['title'])
 image_path=OUT/'figures'/(f['id']+'.png');w0,h0=PILImage.open(image_path).size
 width=492;height=width*h0/w0
 if height>500:width*=500/height;height=500
 story.append(Image(str(image_path),width=width,height=height,hAlign='CENTER'));story.append(Spacer(1,12))
 p(f['caption']);p('Data: '+', '.join(f['data'])+'. Definitions: WM-1, E1-E19 unless a more specific benchmark is stated.',True)
 md.append(f"![Figure {i}: {f['title']}](../figures/{f['id']}.png)\n")
 imgdata=base64.b64encode(image_path.read_bytes()).decode();ht.append('<figure><img alt="'+html.escape(f['title'])+'" src="data:image/png;base64,'+imgdata+'"></figure>')
 if i<len(figs):page()
page()
for sec in meta['sections'][9:]:section(sec)
h('Conclusions for review')
p('Under WM-1, renormalization and entropy choice can change the topology of phase separation as well as numerical boundary locations. Similar upper critical temperatures do not imply similar coexistence curves. Global convexification, higher-derivative critical classification and explicit tail limits are necessary to interpret the comparison.')
p('The formula-level energy/entropy decomposition and the thermodynamic derivative decomposition answer different questions in four of the five working variants. Keeping both makes the construction auditable and highlights where a revised entropy or contact-stationarity rule would change the physics. Eric can inspect those alternatives against a concrete, reproducible first package rather than an implicit model definition.')
# Render all formats.
SimpleDocTemplate(str(REPORT/'research_report.pdf'),pagesize=letter,rightMargin=60,leftMargin=60,topMargin=54,bottomMargin=57,title=meta['title'],author='Prepared for Jaideep Katuri and Eric B. Sirota',pageCompression=1).build(story,onFirstPage=footer,onLaterPages=footer)
(REPORT/'research_report.md').write_text('\n'.join(md))
css='body{max-width:980px;margin:0 auto;padding:48px 34px;background:#fffefa;color:#203a43;font:17px/1.65 Georgia,serif}h1{font-size:48px;line-height:1.12}h2{margin-top:50px;font-size:29px;border-top:1px solid #aabdb5;padding-top:25px}pre{white-space:pre-wrap;background:#edf2ef;padding:18px;font:14px/1.7 monospace;border-left:3px solid #137e7b}table{border-collapse:collapse;width:100%;font:14px/1.5 Arial,sans-serif}th,td{text-align:left;vertical-align:top;border-bottom:1px solid #c7d4cd;padding:12px}th{background:#e2ece6}img{width:100%;height:auto}figure{margin:24px 0}@media print{body{font-size:11pt;padding:0}h2{break-after:avoid}pre,table,figure{break-inside:avoid}}'
(REPORT/'research_report.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+html.escape(meta['title'])+'</title><style>'+css+'</style></head><body>'+''.join(ht)+'</body></html>')
print('Rendered research report PDF, editable Markdown and standalone HTML with',len(figs),'figure families.')
