import sys, pandas as pd, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
BIA='/home/claude/pct-program/ms4/outputs/bia/'; OUT='/home/claude/pct-program/deck/v2/figuras/'
plt.rcParams.update({'font.family':'Inter','font.size':18,'axes.spines.top':False,'axes.spines.right':False,'axes.titlesize':18,'axes.labelsize':18,'xtick.labelsize':18,'ytick.labelsize':18})
def es(x,dec=0):
    s=f"{x:,.{dec}f}"
    return s.replace(',','X').replace('.',',').replace('X','.')
BLUE='#1F5A8A'; GRAY='#8A96A3'; ORG='#B5532A'; DK='#1B2A3A'
d=pd.read_csv(BIA+'bia_TratarATodos_menos_alternativa.csv'); d['h']=d.horizonte_anios.astype(str)
base=d[(d.h=='3')&(d.adopcion=='media')&(d.escenario_mortalidad.str.startswith('MS2'))]
# ---- Figura 1: consecuencias a 3 anios, combinadas
c=base[(base.especificidad.str.startswith('combinadas'))&(base.rol=='CENTRAL')].set_index('alternativa')
order=['AAP+PCT','AAP+PCR','PECARN','Step-by-Step','Rochester']
lab={'AAP+PCT':'AAP con PCT','AAP+PCR':'AAP con PCR','PECARN':'PECARN','Step-by-Step':'Step-by-Step','Rochester':'Rochester'}
fig,axs=plt.subplots(1,4,figsize=(16,6.4),sharey=True)
y=np.arange(len(order))[::-1]
def panel(ax,vals,lo,hi,col,title,dec,neg=False):
    for yi,a in zip(y,order):
        v=vals[a]; ax.barh(yi,v,color=BLUE if a=='AAP+PCT' and col==BLUE else (col if a=='AAP+PCT' else GRAY if col==BLUE else '#D9A58F'),height=0.6)
        if lo is not None: ax.plot([lo[a],hi[a]],[yi,yi],color=DK,lw=1.6)
        ax.text(max(v,hi[a] if hi is not None else v)+0.03*ax.get_xlim()[1] if False else 0,yi,'',ha='left')
    ax.set_title(title,loc='left',fontsize=18)
    ax.set_yticks(y); ax.set_yticklabels([lab[a] for a in order])
cost={a:c.loc[a,'costo_cop_TratarATodos_menos_alternativa']/1e6 for a in order}
clo={a:c.loc[a,'costo_cop_TratarATodos_menos_alternativa_IC95_PSA_p2_5']/1e6 for a in order}
chi={a:c.loc[a,'costo_cop_TratarATodos_menos_alternativa_IC95_PSA_p97_5']/1e6 for a in order}
hos={a:c.loc[a,'hospitalizaciones_TratarATodos_menos_alternativa'] for a in order}
fn={a:-c.loc[a,'falsos_negativos_TratarATodos_menos_alternativa'] for a in order}
fnlo={a:-c.loc[a,'falsos_negativos_TratarATodos_menos_alternativa_IC95_PSA_p97_5'] for a in order}
fnhi={a:-c.loc[a,'falsos_negativos_TratarATodos_menos_alternativa_IC95_PSA_p2_5'] for a in order}
mu={a:-c.loc[a,'muertes_tardio_TratarATodos_menos_alternativa_PSA_mediana'] for a in order}
mulo={a:-c.loc[a,'muertes_tardio_TratarATodos_menos_alternativa_IC95_PSA_p97_5'] for a in order}
muhi={a:-c.loc[a,'muertes_tardio_TratarATodos_menos_alternativa_IC95_PSA_p2_5'] for a in order}
spec=[(cost,clo,chi,BLUE,'Gasto menor\n(millones de COP)',0,(0,3000)),
      (hos,None,None,BLUE,'Hospitalizaciones\nevitadas',0,(0,800)),
      (fn,fnlo,fnhi,ORG,'IBI no detectadas\nadicionales',1,(0,10)),
      (mu,mulo,muhi,ORG,'Muertes esperadas\nadicionales',2,(0,0.8))]
for ax,(v,lo,hi,col,t,dec,xl) in zip(axs,spec):
    for yi,a in zip(y,order):
        hl=(a=='AAP+PCT')
        colr=col if hl else ('#B9C3CD' if col==BLUE else '#E3BBA8')
        ax.barh(yi,v[a],color=colr,height=0.62)
        if lo is not None: ax.plot([lo[a],hi[a]],[yi,yi],color=DK,lw=1.8); ax.plot([lo[a]]*2,[yi-.13,yi+.13],color=DK,lw=1.8); ax.plot([hi[a]]*2,[yi-.13,yi+.13],color=DK,lw=1.8)
    for yi,a in zip(y,order):
        ax.text(((hi[a] if hi is not None else v[a]))+0.03*xl[1],yi,es(v[a],dec),va='center',fontsize=18,color=DK)
    ax.set_xlim(xl[0],xl[1]*1.25); ax.set_title(t,loc='left',fontsize=18)
    ax.set_yticks(y); ax.set_yticklabels([lab[a] for a in order])
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x,p,dec=dec: es(x,dec)))
    ax.set_xticks({0:[0,1000,2000],1:[0,400,800],2:[0,5,10],3:[0,0.4,0.8]}[list(axs).index(ax)])
    ax.tick_params(axis='y',length=0)
    ax.spines['left'].set_visible(False)
axs[0].tick_params(axis='y',labelleft=True)
for ax in axs[1:]: ax.tick_params(axis='y',labelleft=False)
plt.tight_layout(w_pad=1.2)
plt.savefig(OUT+'M4_F1_consecuencias_3anios.png',dpi=200); plt.close()
# datos de salida para verificacion
rows=[]
for a in order: rows.append([a,cost[a],clo[a],chi[a],hos[a],fn[a],fnlo[a],fnhi[a],mu[a],mulo[a],muhi[a]])
pd.DataFrame(rows,columns='alt,gasto_M,lo,hi,hosp,fn,fn_lo,fn_hi,muertes_med,m_lo,m_hi'.split(',')).to_csv(OUT+'M4_F1_datos.csv',index=False)

# ---- Figura 2: sensibilidad a la exactitud diagnostica (PCT vs PCR)
sets=[('combinadas (MS2)','Cohortes\ncombinadas'),('REVISE II 29-60 d','REVISE II'),('cohortes individuales (Velasco / Montreal)','Cohortes\nindividuales')]
def get(sp,alt,col):
    r=base[(base.especificidad==sp)&(base.alternativa==alt)]
    return r[col].iloc[0]
fig,axs=plt.subplots(1,4,figsize=(16,6.2))
metrics=[('costo_cop_TratarATodos_menos_alternativa',1e6,'Gasto menor\n(millones de COP)',0,1),
         ('hospitalizaciones_TratarATodos_menos_alternativa',1,'Hospitalizaciones\nevitadas',0,1),
         ('falsos_negativos_TratarATodos_menos_alternativa',1,'IBI no detectadas\nadicionales',1,-1),
         ('muertes_tardio_TratarATodos_menos_alternativa',1,'Muertes esperadas\nadicionales*',3,-1)]
x=np.arange(3); w=0.38
for ax,(col,div,t,dec,sgn) in zip(axs,metrics):
    pct=[sgn*get(s,'AAP+PCT',col)/div for s,_ in sets]; pcr=[sgn*get(s,'AAP+PCR',col)/div for s,_ in sets]
    ax.bar(x-w/2,pct,w,color=BLUE,label='AAP con PCT'); ax.bar(x+w/2,pcr,w,color=GRAY,label='AAP con PCR')
    for xi,v in zip(x-w/2,pct): ax.text(xi,v,es(v,dec),ha='center',va='bottom',fontsize=18,rotation=90)
    for xi,v in zip(x+w/2,pcr): ax.text(xi,v,es(v,dec),ha='center',va='bottom',fontsize=18,rotation=90)
    ax.set_xticks(x); ax.set_xticklabels([n for _,n in sets],fontsize=16); ax.set_title(t,loc='left')
    ax.set_ylim(0,max(pct+pcr)*1.55); ax.set_yticks([])
    ax.spines['left'].set_visible(False)
axs[0].legend(loc='upper left',frameon=False,fontsize=16,bbox_to_anchor=(0,1.0))
plt.tight_layout(w_pad=1.0)
plt.savefig(OUT+'M4_F2_sensibilidad_exactitud.png',dpi=200); plt.close()
# ---- Figura 3: frontera costo-muertes
f=pd.read_csv(BIA+'umbral_frontera_costo_muertes.csv')
f=f[f.especificidad=='combinadas (MS2)']
nm={'Step-by-Step':'Step-by-Step','PECARN':'PECARN','AAP+PCT':'AAP con PCT','AAP+PCR':'AAP con PCR','Rochester':'Rochester','Tratar a todos':'Tratar a todos'}
fig,axs=plt.subplots(1,2,figsize=(16,6.2),sharex=True)
off={'AAP+PCT':(12,16,'left'),'PECARN':(10,10,'left'),'AAP+PCR':(10,12,'left'),'Tratar a todos':(-8,14,'right'),'Step-by-Step':(10,6,'left'),'Rochester':(10,-4,'left')}
for ax,(esc,tt) in zip(axs,[('MS2 original (mort 7,08%, bdd 0)','Mortalidad del modelo original'),('recalibrada BIA (mort 4%, bdd 0)','Mortalidad recalibrada (4%)')]):
    g=f[f.escenario_mortalidad==esc].copy(); g['x']=g.costo_por_1000/1e6; g['yv']=g.muertes_tardio_por_1000
    fr=g[g.en_frontera].sort_values('x'); ax.plot(fr.x,fr.yv,color=BLUE,lw=2)
    for _,r in g.iterrows():
        on=r.en_frontera
        ax.scatter(r.x,r.yv,s=110,color=BLUE if on else GRAY,marker='o' if on else 'X',zorder=3)
        dx,dy,ha=off[r.estrategia]; ax.annotate(nm[r.estrategia],(r.x,r.yv),xytext=(dx,dy),textcoords='offset points',ha=ha,fontsize=18)
    ax.set_title(tt,loc='left'); ax.set_xlabel('Costo por 1000 lactantes (millones de COP)')
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x,p: es(x,0))); ax.yaxis.set_major_formatter(FuncFormatter(lambda x,p: es(x,2)))
    ax.set_ylim(-0.004,max(g.yv)*1.15)
axs[0].set_ylabel('Muertes esperadas\n(por 1000)')
plt.tight_layout(w_pad=2)
plt.savefig(OUT+'M4_F3_frontera_costo_muertes.png',dpi=200); plt.close()
print('ok')
