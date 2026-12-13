from fbstyle import *
import pandas as pd
B='/home/claude/pct-program/ms3/outputs_v4/'
t=pd.read_csv(B+'S16_table1_by_group_plausibility.csv')
n={'Pneumonia':'Neumonía','Bronchiolitis/lower ARI':'Bronquiolitis/IRA baja','UTI':'ITU','Sepsis':'Sepsis','Meningitis/CNS':'Meningitis/SNC','Osteomyelitis':'Osteomielitis','Septic arthritis':'Artritis séptica'}
t=t[t.group.isin(n)].copy(); t['dx']=t.group.map(n); t=t.iloc[::-1]
r=pd.read_csv(B+'S1_bronchiolitis_rate_by_numerator.csv').set_index('year').loc[2024]
rr=pd.read_csv(B+'S4_rate_ratio_by_year_and_period.csv'); rr=rr[rr.period=='2024'].set_index('numerator_def').rate_ratio
sh=pd.read_csv(B+'S11_headline_2015_2024.csv')
sh=sh[sh.specification.str.contains('share')==False]; lo,hi=sh.percent.min(),sh.percent.max(); print(lo,hi,r.rate_lower_bound_lt1_per1000,r.rate_main_per1000,r.rate_intermediate_per1000,r.rate_high_per1000,rr.to_dict())
f=fig()
ax=f.add_axes([0.26,0.27,0.22,0.6])
cols=[ORANGE if g.startswith('Bronq') else GREY if p=='High plausibility' else BLUE for g,p in zip(t.dx,t.plausibility)]
ax.barh(t.dx,t.individuals,color=cols,height=0.65)
for y,v in enumerate(t.individuals): ax.text(v+100,y,es(v),va='center',fontsize=18)
ax.set_xlim(0,8200); ax.xaxis.set_major_formatter(esf(0)); ax.set_xticks([0,3000,6000]); ax.set_xlabel('Conteos, 2015-2025')
f.text(0.02,0.915,'Volumen: conteos por diagnóstico',fontsize=20,fontweight='bold')
f.text(0.02,0.115,'Conteos por celda: una misma persona\npuede contarse más de una vez.',fontsize=18,color=GREY,va='top')
ax2=f.add_axes([0.62,0.27,0.37,0.6])
labs=['Alta\nplausibilidad','Intermedia','Bronquiolitis/\nIRA baja']
ax2.bar(0,r.rate_high_per1000,color=GREY,width=0.6); ax2.bar(1,r.rate_intermediate_per1000,color=BLUE,width=0.6)
ax2.bar(2,r.rate_lower_bound_lt1_per1000,color=ORANGE,width=0.6); ax2.bar(2,r.rate_main_per1000-r.rate_lower_bound_lt1_per1000,bottom=r.rate_lower_bound_lt1_per1000,color=ORANGE,alpha=0.45,width=0.6)
ax2.text(0,r.rate_high_per1000+0.8,es(r.rate_high_per1000,1),ha='center',fontsize=18,fontweight='bold')
ax2.text(1,r.rate_intermediate_per1000+0.8,es(r.rate_intermediate_per1000,1),ha='center',fontsize=18,fontweight='bold')
ax2.text(2,r.rate_main_per1000+0.8,f'{es(r.rate_lower_bound_lt1_per1000,1)}-{es(r.rate_main_per1000,1)}',ha='center',fontsize=18,fontweight='bold')
ax2.set_xticks(range(3)); ax2.set_xticklabels(['Alta\nplausibilidad','Intermedia','Bronquiolitis/\nIRA baja'],fontsize=18); ax2.set_ylim(0,32); ax2.set_ylabel('PCT por 1000 atendidos, 2024'); ax2.yaxis.set_major_formatter(esf(0))
f.text(0.62,0.915,'Por niño atendido (2024)',fontsize=20,fontweight='bold')
f.text(0.52,0.115,f'Razón de tasas bronquiolitis/IRA baja : alta\nplausibilidad {es(rr["main J20-J22"],2)} ({es(rr["lower bound <1 year"],2)} solo <1 año).\nPotencialmente de bajo valor. No publicado.',fontsize=18,color=GREY,va='top')
ax.text(8100,3.0,f'{es(lo,0)}-{es(hi,0)}% de\nlas PCT\n(2015-2024)',color=ORANGE,fontsize=18,fontweight='bold',ha='right',va='center')
f.savefig(OUT+'F10_uso_por_diagnostico.png')
