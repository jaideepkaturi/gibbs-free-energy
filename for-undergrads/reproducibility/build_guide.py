"""Build the undergraduate learning guide from editable Markdown lessons.

Only local supplied material is used. Research figures/data are copied unchanged.
Run python3 build_guide.py. No external fonts or rendering services are fetched.
"""
from pathlib import Path
from io import BytesIO
import json,re,html,base64,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from teaching_math import DERIVATIONS
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams.update({'mathtext.fontset':'stix','font.family':'serif','font.serif':['Times New Roman','STIXGeneral','DejaVu Serif']})
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
from PIL import Image as PILImage
from svglib.svglib import svg2rlg
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate,PageTemplate,Frame,Paragraph,Spacer,PageBreak,KeepTogether,Image,Table,TableStyle
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT,TA_CENTER
HERE=Path(__file__).resolve().parent;OUT=HERE.parent;GUIDE=OUT/'guide';MATH=GUIDE/'math';MATH.mkdir(parents=True,exist_ok=True)
eric=json.loads((HERE/'eric_equations.json').read_text());figs=json.loads((OUT/'figures/manifest.json').read_text());schems={s['id']:s for s in json.loads((OUT/'schematics/manifest.json').read_text())}
fontdir=Path('/System/Library/Fonts/Supplemental');fontfiles={'TeachRoman':'Times New Roman.ttf','TeachBold':'Times New Roman Bold.ttf','TeachItalic':'Times New Roman Italic.ttf','TeachBoldItalic':'Times New Roman Bold Italic.ttf'}
if all((fontdir/f).exists() for f in fontfiles.values()):
 for name,f in fontfiles.items():pdfmetrics.registerFont(TTFont(name,str(fontdir/f)))
 pdfmetrics.registerFontFamily('TeachRoman',normal='TeachRoman',bold='TeachBold',italic='TeachItalic',boldItalic='TeachBoldItalic');roman,bold,italic='TeachRoman','TeachBold','TeachItalic'
else:roman,bold,italic='Times-Roman','Times-Bold','Times-Italic'
styles={
'body':ParagraphStyle('TeachBody',fontName=roman,fontSize=11,leading=15.2,spaceAfter=8,allowWidows=0,allowOrphans=0),
'h1':ParagraphStyle('TeachH1',fontName=bold,fontSize=18,leading=21,spaceAfter=15,keepWithNext=True),
'h2':ParagraphStyle('TeachH2',fontName=bold,fontSize=12.5,leading=15.2,spaceBefore=10,spaceAfter=7,keepWithNext=True),
'caption':ParagraphStyle('TeachCaption',fontName=roman,fontSize=9.6,leading=12.3,spaceAfter=12),
'small':ParagraphStyle('TeachSmall',fontName=roman,fontSize=9.3,leading=12),
'box':ParagraphStyle('TeachBox',fontName=roman,fontSize=10.5,leading=14.3,spaceBefore=4,spaceAfter=8,borderPadding=9,backColor=colors.HexColor('#f0f5f8'),borderColor=colors.HexColor('#acc0c9'),borderWidth=.5),
'center':ParagraphStyle('TeachCenter',fontName=roman,fontSize=12,leading=17,alignment=TA_CENTER,spaceAfter=12),
'cover':ParagraphStyle('TeachCover',fontName=bold,fontSize=28,leading=32,alignment=TA_CENTER,spaceAfter=22)}
SUP=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺','0123456789-+')
def rich(s):
 s=html.escape(s)
 protected={}
 def protect(m):
  key='ZZFILE'+str(len(protected))+'ZZ';protected[key]=m[0];return key
 s=re.sub(r'\b[\w./-]+\.(?:csv|json|html|py|md|pdf)\b',protect,s)
 s=re.sub(r'[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+',lambda m:'<sup>'+m[0].translate(SUP)+'</sup>',s)
 s=re.sub(r'\b([A-Za-z]+)_\(([^)]+)\)',lambda m:'<i>'+m[1]+'</i><sub>'+m[2]+'</sub>',s)
 s=re.sub(r'\b([A-Za-z]+)_([A-Za-z]+)\b',lambda m:'<i>'+m[1]+'</i><sub>'+m[2]+'</sub>',s)
 s=re.sub(r'\b([A-Za-z]+)\^([A-Z])\b',lambda m:'<i>'+m[1]+'</i><sup>'+m[2]+'</sup>',s)
 for key,value in protected.items():s=s.replace(key,value)
 return s
class Paper(BaseDocTemplate):
 def __init__(self,*args,**kwargs):
  super().__init__(*args,**kwargs);self.addPageTemplates(PageTemplate(id='guide',frames=Frame(54,51,504,695,id='body',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0),onPage=self.footer))
 def footer(self,c,d):
  c.saveState();c.setFont(roman,8.3);c.setFillColor(colors.HexColor('#555555'));c.drawString(54,30,'From mixing to phase diagrams • WM-1 learning edition');c.drawRightString(558,30,str(d.page));c.restoreState()
 def afterFlowable(self,flowable):
  if hasattr(flowable,'chapter_key'):
   text=flowable.getPlainText();key=flowable.chapter_key;self.canv.bookmarkPage(key);self.canv.addOutlineEntry(text,key,level=0,closed=False);self.notify('TOCEntry',(0,text,self.page,key))
svgcache={};mathmanifest=[];coverage={};deriv_numbers={};figure_used=[];schem_used=[];htmlparts=[];story=[];mdparts=[];chapter=''
def p(text,style='body'):
 para=Paragraph(rich(text),styles[style]);story.append(KeepTogether([para]) if style=='box' else para);htmlparts.append('<'+('aside' if style=='box' else 'p')+'>'+rich(text)+'</'+('aside' if style=='box' else 'p')+'>');mdparts.append(('> ' if style=='box' else '')+text+'\n')
def render(group,lines,prefix):
 if group not in svgcache:
  svgcache[group]=[]
  for i,latex in enumerate(lines):
   buf=BytesIO();math_to_image('$'+latex+'$',buf,prop=FontProperties(size=12.5),format='svg',color='#111111',dpi=220);raw=buf.getvalue().decode();raw=raw[raw.index('<svg'):]
   raw=re.sub(r'<metadata>.*?</metadata>|<!--.*?-->|<g id="patch_1">.*?</g>','',raw,flags=re.S)
   for ident in set(re.findall(r'id="([^"]+)"',raw)):
    unique=group+'_'+str(i)+'_'+ident;raw=raw.replace('id="'+ident+'"','id="'+unique+'"').replace('href="#'+ident+'"','href="#'+unique+'"').replace('url(#'+ident+')','url(#'+unique+')')
   name=group+'_'+str(i+1)+'.svg';(MATH/name).write_text(raw);svgcache[group].append(raw);mathmanifest.append(dict(group=group,label=prefix,line=i+1,latex=latex,file='math/'+name))
 items=[]
 for j,raw in enumerate(svgcache[group]):
  draw=svg2rlg(BytesIO(raw.encode()));scale=min(1,455/draw.width);draw.scale(scale,scale);draw.width*=scale;draw.height*=scale
  items.append([draw,Paragraph(prefix if j==0 else '',styles['small'])])
 t=Table(items,colWidths=[467,37]);t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('ALIGN',(0,0),(0,-1),'CENTER'),('ALIGN',(1,0),(1,-1),'RIGHT'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
 heading=[story.pop()] if story and isinstance(story[-1],Paragraph) and story[-1].style.name=='TeachH2' else []
 story.append(KeepTogether(heading+[t,Spacer(1,8)]));htmlparts.append('<div class="mathblock" id="'+group+'"><span class="eqno">'+prefix+'</span>'+''.join('<div class="mathline" role="img" aria-label="'+html.escape(l)+'">'+s+'</div>' for l,s in zip(lines,svgcache[group]))+'</div>')
 mdparts.append('Equation '+prefix+'\n\n'+'\n\n'.join('$$\n'+s+'\n$$' for s in lines)+'\n')
def equation(kind,key):
 if kind=='E':
  item=eric[key];label='E'+str(item['number']);lines=item['lines'];coverage[key]=dict(eric_equation=item['number'],chapter=chapter,lines=len(lines));group='E_'+key
 else:
  deriv_numbers.setdefault(key,len(deriv_numbers)+1);label='T'+str(deriv_numbers[key]);lines=DERIVATIONS[key];group='T_'+key
 render(group,lines,label)
def picture(path,label,caption,alt,maxh):
 w,h=PILImage.open(path).size;scale=min(500/w,maxh/h)
 story.append(KeepTogether([Image(str(path),width=w*scale,height=h*scale),Spacer(1,7),Paragraph('<b>'+rich(label)+'.</b> '+rich(caption),styles['caption'])]))
 htmlparts.append('<figure><img alt="'+html.escape(alt)+'" src="data:image/png;base64,'+base64.b64encode(path.read_bytes()).decode()+'"><figcaption><b>'+rich(label)+'.</b> '+rich(caption)+'</figcaption></figure>');mdparts.append('!['+label+': '+alt+'](../'+str(path.relative_to(OUT))+')\n\n'+label+'. '+caption+'\n')
def figure(n):
 f=figs[n-1];figure_used.append(n);picture(OUT/'figures'/f"{f['id']}.png",'Research Figure '+str(n),f['caption'],f['title'],365)
def schematic(key):
 s=schems[key];schem_used.append(key);picture(OUT/'schematics'/f'{key}.png','Schematic S'+str(int(key[1:3])),s['caption'],s['title'],285)
def table(rows):
 cells=[[Paragraph(('<b>'+rich(c)+'</b>') if i==0 else rich(c),styles['small']) for c in row] for i,row in enumerate(rows)]
 n=len(cells[0]);widths=[504/n]*n
 if n==2:widths=[140,364]
 t=Table(cells,colWidths=widths,repeatRows=1,hAlign='LEFT');t.setStyle(TableStyle([('LINEABOVE',(0,0),(-1,0),.7,colors.black),('LINEBELOW',(0,0),(-1,0),.5,colors.black),('LINEBELOW',(0,-1),(-1,-1),.5,colors.black),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),2.2 if len(rows)>20 else 5),('BOTTOMPADDING',(0,0),(-1,-1),2.2 if len(rows)>20 else 5)]));story.extend([t,Spacer(1,10)])
 htmlparts.append('<div class="tablewrap"><table>'+''.join('<tr>'+''.join('<'+('th' if i==0 else 'td')+'>'+rich(c)+'</'+('th' if i==0 else 'td')+'>' for c in row)+'</tr>' for i,row in enumerate(rows))+'</table></div>');mdparts.append('\n'.join('| '+' | '.join(r)+' |' for r in rows)+'\n')
# Title and a reading roadmap are part of the resource, rather than project administration.
story.append(Spacer(1,60));story.append(Paragraph('From mixing<br/>to phase diagrams',styles['cover']));story.append(Paragraph('An illustrated undergraduate companion to<br/>Contact statistics, entropy and phase equilibria<br/>in symmetric binary mixtures',styles['center']));story.append(Spacer(1,18));story.append(Paragraph('Same notation. Same model equations. Same research figures.<br/>A step-by-step path from high-school thermodynamics.',styles['center']));story.append(Spacer(1,35))
p('Prepared for learning and independent exploration. Equation set WM-1; 7 December 2026. The model definitions and data match the Eric-facing research paper. The guide introduces the probability, logarithms and calculus used to interpret them. It distinguishes explicit model choices from mathematical consequences.',style='box')
story.append(PageBreak());h=Paragraph('How to use this learning resource',styles['h1']);story.append(h)
p('Begin with Chapters 1–3 for the physical question, notation and energy counting. Chapters 4–9 build contacts, entropy, free energy and phase stability. Chapters 10–12 compare composition and temperature coordinates. Chapters 13–19 interpret thermodynamic components and detailed phase topology. Chapters 20–22 provide the advanced numerical bridge; Chapters 23–24 supply experiments, exercises, worked answers and a glossary.')
p('Use the first pass to understand the physical argument and the figures. On a second pass, reproduce the worked algebra with a calculator or spreadsheet. The advanced derivative and numerical sections are included for completeness; they are not prerequisites for understanding mixing or reading the first phase diagram.')
p('Labels E1–E30 reproduce the equation groups of the Eric report without alteration. Labels T1 onward add teaching derivations. Research Figures 1–14 are the original plots and retain their original numbers. Schematics S1–S8 are additional explanations. The report deliberately uses the same symbols, including b for both inverse reduced temperature and a right coexistence endpoint; context is stated whenever the distinction matters.')
p('The offline explorer opens from widgets/index.html. It allows you to vary temperature, the interaction energy and coordination, compare selected models, and export curves. Use it to test predictions after forming them on paper. The precision research CSVs contain refined endpoints, while the explorer estimates boundaries on a coarser grid.')
story.append(PageBreak());story.append(Paragraph('Contents',styles['h1']));toc=TableOfContents();toc.levelStyles=[ParagraphStyle('TeachTOC',fontName=roman,fontSize=10,leading=12.4,spaceBefore=2,leftIndent=0,firstLineIndent=0)];story.append(toc)
chapters=sorted(p for p in (OUT/'chapters').glob('*.md') if not p.name.endswith('.expanded.md'));titles=[]
for path in chapters:
 lines=path.read_text().splitlines();chapter=lines[0][2:];titles.append((path.stem,chapter));story.append(PageBreak());hh=Paragraph(rich(chapter),styles['h1']);hh.chapter_key=path.stem;story.append(hh);htmlparts.append('<section id="'+path.stem+'"><h2>'+rich(chapter)+'</h2>');mdparts.append('# '+chapter+'\n');start_html=len(htmlparts)-1;start_md=len(mdparts)-1
 i=1
 while i<len(lines):
  line=lines[i].strip()
  if not line:i+=1;continue
  if line.startswith('## '):
   text=line[3:];story.append(Paragraph(rich(text),styles['h2']));htmlparts.append('<h3>'+rich(text)+'</h3>');mdparts.append('## '+text+'\n');i+=1
  elif line.startswith('!E ') or line.startswith('!D '):equation(line[1],line[3:]);i+=1
  elif line.startswith('!F '):figure(int(line[3:]));i+=1
  elif line.startswith('!S '):schematic(line[3:]);i+=1
  elif line.startswith('|'):
   rows=[]
   while i<len(lines) and lines[i].strip().startswith('|'):
    row=[s.strip() for s in re.split(r'\s+\|\s+',lines[i].strip().strip('|').strip())]
    # A vertical bar in conditional notation is not used in these lookup tables.
    rows.append(row);i+=1
   assert all(len(r)==len(rows[0]) for r in rows),rows
   table(rows)
  else:
   para=[line];i+=1
   while i<len(lines) and lines[i].strip() and not lines[i].startswith(('## ','!E ','!D ','!F ','!S ','|')):para.append(lines[i].strip());i+=1
   text=' '.join(para);p(text[2:] if text.startswith('> ') else text,'box' if text.startswith('> ') else 'body')
 htmlparts.append('</section>')
 (OUT/'chapters'/(path.stem+'.expanded.md')).write_text('\n'.join(mdparts[start_md:]))
 # Per-chapter HTML is saved with the same embedded assets as the complete guide.
 (GUIDE/(path.stem+'.fragment.html')).write_text(''.join(htmlparts[start_html:]))
# Every equation can be located by a printed chapter crosswalk.
story.append(PageBreak());story.append(Paragraph('Equation crosswalk to the Eric report',styles['h1']));htmlparts.append('<h2>Equation crosswalk to the Eric report</h2>');mdparts.append('# Equation crosswalk to the Eric report\n')
p('Every research equation is reproduced without alteration. E labels match the equation groups of the Eric report; the chapter column identifies the lesson that develops the equation. Additional T equations supply intermediate teaching steps.')
rows=[['Research equation','Topic','Learning chapter']]
for key,item in sorted(eric.items(),key=lambda kv:kv[1]['number']):
 record=coverage.get(key);rows.append(['E'+str(item['number']),key.replace('_',' '),'Chapter '+record['chapter'].split('.')[0] if record else 'Not yet written'])
table(rows)
(GUIDE/'equation_crosswalk.md').write_text('# Equation crosswalk\n\n'+'\n'.join('| '+' | '.join(row)+' |' for row in rows)+'\n')

# Do not include generated expanded files in the next build's chapter discovery.
doc=Paper(str(GUIDE/'from_mixing_to_phase_diagrams.pdf'),pagesize=(612,792),title='From mixing to phase diagrams',author='Jaideep Katuri',pageCompression=1);doc.multiBuild(story)
css='''body{max-width:900px;margin:0 auto;padding:36px 30px;font:19px/1.58 "Times New Roman",Times,serif;color:#171717;background:#fff}h1{font-size:42px;line-height:1.1;margin-bottom:14px}h2{font-size:29px;line-height:1.2;margin:50px 0 20px;padding-top:18px;border-top:1px solid #9aabb3}h3{font-size:23px;margin:30px 0 12px}p{margin:13px 0}aside{padding:15px 20px;margin:22px 0;background:#f0f5f8;border-left:3px solid #7095a5;font-size:18px}nav{background:#f6f7f8;padding:18px 24px}nav a{display:block;margin:7px 0;color:#205c7a;text-decoration:none}figure{margin:28px 0}figure img{display:block;width:100%;height:auto}figcaption{font-size:16px;line-height:1.45;margin-top:12px}.mathblock{position:relative;margin:22px 0;padding:8px 44px 8px 0}.mathline{margin:9px 0;overflow-x:auto;text-align:center}.mathline svg{display:block;margin:auto;max-width:100%;height:auto}.eqno{position:absolute;right:0;top:10px;font-size:15px;color:#444}table{width:100%;border-collapse:collapse;font-size:16px;border-top:1px solid #333;border-bottom:1px solid #333}th,td{padding:9px;text-align:left;vertical-align:top}th{border-bottom:1px solid #333}.tablewrap{overflow-x:auto}sub,sup{line-height:0}a{color:#205c7a}@media(max-width:600px){body{padding:20px 16px;font-size:18px}h1{font-size:32px}h2{font-size:26px}table{font-size:14px}aside{padding:12px}}@media print{nav{display:none}body{font-size:11pt;padding:0}h2{break-before:page}.mathblock,figure{break-inside:avoid}}'''
head='<!doctype html><html lang="en"><head><meta charset="utf-8"><link rel="icon" href="data:,"><meta name="viewport" content="width=device-width,initial-scale=1"><title>From mixing to phase diagrams</title><style>'+css+'</style></head><body>'
nav='<nav aria-label="Contents"><b>Contents</b>'+''.join('<a href="#'+k+'">'+html.escape(t)+'</a>' for k,t in titles)+'</nav>'
(GUIDE/'from_mixing_to_phase_diagrams.html').write_text(head+'<h1>From mixing to phase diagrams</h1><p>An illustrated undergraduate companion, using the equations and figures of the Eric report.</p>'+nav+''.join(htmlparts)+'</body></html>')
for stem,title in titles:
 fragment=(GUIDE/(stem+'.fragment.html'));(GUIDE/(stem+'.html')).write_text(head+'<p><a href="from_mixing_to_phase_diagrams.html">Complete learning guide</a></p>'+fragment.read_text()+'</body></html>');fragment.unlink()
(GUIDE/'manuscript.md').write_text('# From mixing to phase diagrams\n\n'+ '\n'.join(mdparts))
(GUIDE/'equation_coverage.json').write_text(json.dumps(dict(complete=set(coverage)==set(eric),research_groups=coverage,research_mathematical_lines=sum(v['lines'] for v in coverage.values()),research_figures=figure_used,schematics=schem_used,teaching_derivations=deriv_numbers),indent=2))
(GUIDE/'equation_manifest.json').write_text(json.dumps(mathmanifest,indent=2))
print(json.dumps(dict(status='COMPLETE' if set(coverage)==set(eric) and len(set(figure_used))==14 else 'CHAPTERS SAVED; WRITING IN PROGRESS',chapters=len(chapters),research_equation_groups=len(coverage),research_figures=len(set(figure_used)),teaching_derivations=len(deriv_numbers))))
