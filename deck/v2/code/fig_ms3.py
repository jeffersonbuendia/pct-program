import pandas as pd, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
O='/home/claude/pct-program/ms3/outputs_v4/'; OUT='/home/claude/pct-program/deck/v2/figuras/'
plt.rcParams.update({'font.family':'Inter','font.size':18,'axes.spines.top':False,'axes.spines.right':False})
es=lambda x,d=0: f"{x:,.{d}f}".replace(',','X').replace('.',',').replace('X','.')
B='#1F5A8A'; G='#B9C3CD'; DK='#1B2A3A'
s=pd.read_csv(O+'S3_share_by_year.csv')
fig,ax=plt.subplots(figsize=(12,5.2))
cols=[B if y<2025 else '#D9A58F' for y in s.year]
ax.bar(s.year,s.n_total_classified_plus_covid,color=cols)
for y,v in zip(s.year,s.n_total_classified_plus_covid):
    if y in (2015,2019,2022,2024,2025): ax.text(y,v+120,es(v),ha='center',fontsize=18)
ax.set_xticks(s.year); ax.set_xticklabels([str(y) if y in(2015,2019,2022,2024,2025) else '' for y in s.year])
ax.yaxis.set_major_formatter(FuncFormatter(lambda x,p:es(x))); ax.set_ylabel('Recuentos de niños con PCT')
ax.text(2025,5200,'2025\nprovisional',ha='center',fontsize=18,color='#8a4a2a')
plt.tight_layout(); plt.savefig(OUT+'M3_F1_serie_anual.png',dpi=200); plt.close()
t=pd.read_csv(O+'S16_table1_by_group_plausibility.csv'); t=t[t.group!='COVID-19']
nm={'Pneumonia':'Neumonía','Bronchiolitis/lower ARI':'Bronquiolitis / IRA baja','UTI':'Infección urinaria','Sepsis':'Sepsis','Meningitis/CNS':'Meningitis / SNC','Osteomyelitis':'Osteomielitis','Septic arthritis':'Artritis séptica'}
fig,ax=plt.subplots(figsize=(12,5.2)); t=t.iloc[::-1]
colr=[('#D9A58F' if g.startswith('Bronch') else B) for g in t.group]
ax.barh([nm[g] for g in t.group],t.pct_total,color=colr)
for i,v in enumerate(t.pct_total): ax.text(v+0.6,i,es(v,1)+' %',va='center',fontsize=18)
ax.set_xlim(0,48); ax.set_xlabel('% de los recuentos de PCT, 2015-2025 (excluye fiebre inespecífica)'); ax.tick_params(axis='y',length=0)
plt.tight_layout(); plt.savefig(OUT+'M3_F2_uso_por_diagnostico.png',dpi=200); plt.close()
