from fbstyle import *
import pandas as pd
d=pd.read_csv('/home/claude/results/rips_pct_long_v3.csv')
p=d[(d.measure=='personas')&~d.grp.str.startswith('Fiebre')&(d.age!='De 18 años')]
s=p.groupby('year').n.sum().astype(int)
print(s.to_dict(), s.sum(), s[2025]/s.sum())
f=fig(); ax=f.add_axes([0.1,0.14,0.86,0.8])
ax.axvspan(2024.5,2025.5,color=LG,zorder=0)
cols=[BLUE]*len(s); 
ax.bar(s.index,s.values,color=[GREY if y==2025 else BLUE for y in s.index],width=0.7,zorder=2)
for y,v in s.items():
    if y in (2015,2019,2024,2025): ax.text(y,v+120,es(v),ha='center',fontsize=18,fontweight='bold')
ax.axvline(2021.5,color=ORANGE,lw=2.5,ls='--',zorder=3)
ax.text(2021.4,5600,'2022: salto\nsimultáneo',color=ORANGE,ha='right',fontsize=18,fontweight='bold')
ax.text(2025,5000,'posible\nartefacto\nde reporte',ha='center',va='center',fontsize=18,color='#333',fontstyle='italic')
ax.set_xticks(range(2015,2026)); ax.set_xticklabels([str(y) for y in range(2015,2026)],fontsize=16)
ax.yaxis.set_major_formatter(esf(0)); ax.set_ylabel('Personas con PCT registrada'); ax.set_ylim(0,8000); ax.set_xlim(2014.4,2025.6)
ax.text(2014.6,7600,'RIPS/SISPRO, 0-17 años, sin fiebre inespecífica (R50).\nDatos propios, no publicado.',fontsize=18,color=GREY,va='top')
f.savefig(OUT+'F8_serie_anual_pct.png'); 
