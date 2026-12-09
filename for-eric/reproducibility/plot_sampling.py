"""Plot connected, explicitly separated scientific branches, never smooth across events."""
from collections import defaultdict
import numpy as np

def curves(ax,rows,xvalue,yvalue,color,label=None,ls='-',lw=1.1,alpha=1.):
    groups=defaultdict(list)
    for row in rows:groups[row.get('branch_segment',str(row.get('gap_id',''))+str(row.get('side','')))].append(row)
    labelled=False
    for key,rr in sorted(groups.items()):
        rr.sort(key=lambda p:p['r']);xs=[];ys=[]
        for p in rr:
            valid=not p.get('censored',False) and p.get('refined',True)
            xs.append(xvalue(p) if valid else np.nan);ys.append(yvalue(p) if valid else np.nan)
        if np.any(np.isfinite(xs)):
            ax.plot(xs,ys,color=color,ls=ls,lw=lw,alpha=alpha,label=label if not labelled else None)
            labelled=True

def equilibrium(ax,x,eq,key,scale,color,lw=1.):
    censored=np.asarray(eq.get('censored',np.zeros(len(x),bool)),bool)
    values=scale*np.asarray(eq[key])
    ax.plot(x,np.where(~censored,values,np.nan),color=color,ls='--',lw=lw)
    if np.any(censored):ax.plot(x,np.where(censored,values,np.nan),color=color,ls=':',lw=lw*1.2)
