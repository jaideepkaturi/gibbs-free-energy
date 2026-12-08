from pathlib import Path
import csv,json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
here=Path(__file__).resolve().parent;out=here.parent if here.name=='reproducibility' else here.parents[1]/'outputs/eric-science-v2';rows=list(csv.DictReader((out/'data/free_energy_components_and_equilibrium.csv').open()))
colors={'MF':'#202d3a','R-S':'#c84c27','R-C':'#007d8a','U-S':'#915cab','U-C':'#507d2a'}
plt.rcParams.update({'font.family':'serif','font.serif':['Times New Roman','STIXGeneral','DejaVu Serif'],'mathtext.fontset':'stix','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','legend.fontsize':7,'svg.fonttype':'none','pdf.fonttype':42,'savefig.dpi':320,'axes.grid':True,'grid.alpha':.18})
fig,axs=plt.subplots(2,3,figsize=(11,6.8))
for i,T in enumerate([40,330]):
 for m,col in colors.items():
  rr=[r for r in rows if r['model']==m and float(r['T_K'])==T];x=[float(r['x']) for r in rr]
  for j,(a,b,label) in enumerate([('g_hom_J_mol','g_eq_J_mol','g (J/mol)'),('h_thermo_J_mol','h_eq_J_mol','h (J/mol)'),('s_thermo_J_mol_K','s_eq_J_mol_K','s (J/mol/K)')]):
   axs[i,j].plot(x,[float(r[a]) for r in rr],color=col,label=m,lw=1.2)
   axs[i,j].plot(x,[float(r[b]) for r in rr],color=col,ls='--',lw=1)
   axs[i,j].set_title(f'{label}, T={T} K');axs[i,j].set_xlabel('x')
axs[0,0].legend(ncols=2)
fig.suptitle('Components below and above all upper critical temperatures',fontsize=13,fontweight='bold');fig.tight_layout(rect=[0,.025,1,.94]);fig.text(.012,.008,'WM-1 | z=6 | epsilon/R=100 K',fontsize=7,color='#555')
name='14_components_low_and_high_temperature'
for ext in ['png','pdf','svg']:fig.savefig(out/'figures'/f'{name}.{ext}',bbox_inches='tight')
manifest=json.loads((out/'figures/manifest.json').read_text());manifest=[f for f in manifest if f['id']!=name];manifest.append({'id':name,'title':'Components below and above all upper critical temperatures','caption':'At 40 K all five functions lie below their upper critical temperatures, with distinct possible phase topologies. At 330 K all are above them. Solid: homogeneous thermodynamic components; dashed: lever-rule equilibrium. Censored low-temperature intervals remain truncated-domain approximations, explicitly flagged in the CSV. These are total derivative h and s, not the inserted formula ingredients.','data':['free_energy_components_and_equilibrium.csv'],'files':[f'figures/{name}.{ext}' for ext in ['pdf','svg','png']]});(out/'figures/manifest.json').write_text(json.dumps(manifest,indent=2))
summary=json.loads((out/'reproducibility/results_summary.json').read_text());summary['figures']=14;(out/'reproducibility/results_summary.json').write_text(json.dumps(summary,indent=2))
print('Figure 14 built directly from exported component CSV.')
