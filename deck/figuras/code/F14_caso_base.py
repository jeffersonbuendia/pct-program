from fbstyle import *
import pandas as pd
from matplotlib.patches import Rectangle
t=pd.read_csv('/home/claude/ms/code/ms2_outputs/table2_base_case.csv')
t['strategy']=t.strategy.replace({'AAP with PCT':'AAP con PCT','AAP with CRP':'AAP con PCR','Treat all':'Tratar a todos'})
t=t.sort_values('cost_usd')
f=fig(); ax=f.add_axes([0,0,1,1]); ax.set_xlim(0,13.33); ax.set_ylim(0,7.5); ax.axis('off')
xs=[0.4,3.9,6.0,8.2,10.6]; hd=['Estrategia','Costo\n(USD)','Perdidas\npor 1000','Admitidos\npor 1000','ICER\n(USD/AVAC)']
ax.add_patch(Rectangle((0.3,5.75),12.7,1.2,color=BLUE))
for x,h in zip(xs,hd): ax.text(x,6.35,h,color='white',fontsize=18,fontweight='bold',va='center')
y=5.25
for _,r in t.iterrows():
    ref=r.strategy=='AAP con PCT'
    if ref: ax.add_patch(Rectangle((0.3,y-0.3),12.7,0.6,color='#fbe9d5'))
    icer='referencia' if ref else ('dominada' if r.status=='dominada' else es(r.icer_usd_per_qaly))
    vals=[r.strategy,es(r.cost_usd),es(r.missed_per_1000,2),es(r.admitted_per_1000),icer]
    for x,v in zip(xs,vals): ax.text(x,y,v,fontsize=18,va='center',fontweight='bold' if ref else 'normal',color=GREY if v=='dominada' else 'black')
    y-=0.65
ax.add_patch(Rectangle((0.3,0.2),12.7,1.35,fill=False,ec=ORANGE,lw=2.5))
ax.text(0.5,0.88,'Perdidas = infecciones invasivas no detectadas por 1000 lactantes. AAP con PCT detecta\nmenos que PECARN y AAP con PCR; gana por menos ingresos.\nUmbral: USD 8\u202f654/AVAC. Datos propios, en revisión.',fontsize=18,va='center')
f.savefig(OUT+'F14_caso_base_ms2.png')
