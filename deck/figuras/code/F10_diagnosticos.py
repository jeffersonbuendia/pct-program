from fbstyle import *
import pandas as pd
t=pd.read_csv('/home/claude/ms/code/ms3_outputs/table1_by_group.csv')
n={'Pneumonia':'Neumonía','Bronchiolitis/lower ARI':'Bronquiolitis','UTI':'ITU','Sepsis':'Sepsis','Meningitis/CNS':'Meningitis/SNC','Osteomyelitis':'Osteomielitis','Septic arthritis':'Artritis séptica'}
t=t[t.group.isin(n)].copy(); t['dx']=t.group.map(n); t=t.iloc[::-1]
f=fig(); ax=f.add_axes([0.2,0.22,0.5,0.73])
hi={'Bronquiolitis':ORANGE,'Neumonía':BLUE}
cols=[ORANGE if d=='Bronquiolitis' else GREY if a=='High' else BLUE for d,a in zip(t.dx,t.appropriateness)]
ax.barh(t.dx,t.individuals,color=cols,height=0.65)
for y,(v,p) in enumerate(zip(t.individuals,t.pct_total)): ax.text(v+80,y,f'{es(v)} ({es(p,1)}%)',va='center',fontsize=18)
ax.set_xlim(0,6800); ax.xaxis.set_major_formatter(esf(0)); ax.set_xlabel('Personas con PCT'); ax.tick_params(axis='y',labelsize=18)
f.text(0.72,0.62,'Bronquiolitis\n33,5% del total\n53,4% en <1 año',color=ORANGE,fontsize=20,fontweight='bold',va='center')
f.text(0.72,0.34,'2025, alta\npertinencia:\n47,8 por 1000\natendidos',color=GREY,fontsize=18,va='center',fontweight='bold')
f.text(0.02,0.01,'Gris: alta pertinencia; azul: intermedia. RIPS/SISPRO, sin R50, COVID-19 aparte.\nDatos propios, no publicado.',fontsize=18,color=GREY)
f.savefig(OUT+'F10_uso_por_diagnostico.png')
