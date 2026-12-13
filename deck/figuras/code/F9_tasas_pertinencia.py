from fbstyle import *
import pandas as pd
t=pd.read_csv('/home/claude/ms/code/ms3_outputs/table2_rates.csv'); t=t[t.year<=2024]
f=fig(); ax=f.add_axes([0.1,0.16,0.56,0.78])
ax.axvspan(2021.5,2022.5,color='#fbe9d5',zorder=0)
a=pd.read_csv('/home/claude/ms/code/ms3_outputs/apc.csv').set_index('series')
S=pd.read_csv('/home/claude/pct-program/ms3/outputs_v4/S13_rate_step_by_level.csv'); fold=dict(zip(['High','Intermediate','Low value'],S.fold_rate_2022_vs_2021))
cfg=[('High',BLUE,'Alta plausibilidad',12,60),('Intermediate',GREEN,'Intermedia',-30,0.95),('Low value',ORANGE,'Bronquiolitis/IRA baja\n(potencialmente de bajo valor)',12,7)]
for c,col,lab,off,ly in cfg:
    ax.plot(t.year,t[c],'-o',color=col,lw=3,ms=7,zorder=3)
    for yr in (2021,2022,2024):
        v=t.loc[t.year==yr,c].iloc[0]
        ax.annotate(es(v,2),(yr,v),textcoords='offset points',xytext=(0,off),ha='center',fontsize=18,color=col,fontweight='bold')
    r=a.loc[c]
    ax.text(2024.75,ly,f'{lab}\nEscalón 2022: ×{es(fold[c],1)}',color=col,va='center',fontsize=18,clip_on=False)
ax.set_yscale('log'); ax.set_ylim(0.008,100)
ax.set_yticks([0.01,0.1,1,10]); ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,_: es(v,2) if v<1 else es(v)))
ax.set_ylabel('PCT por 1000 atendidos (escala log)'); ax.set_xticks(range(2015,2025)); ax.tick_params(axis='x',labelsize=16)
ax.set_xlim(2014.6,2024.4); ax.minorticks_off()
ax.text(2022,0.0105,'2022',ha='center',color=ORANGE,fontsize=18,fontweight='bold')
f.text(0.1,0.02,'RIPS/SISPRO, 0-17 años. Datos propios, no publicado.',fontsize=18,color=GREY)
f.savefig(OUT+'F9_tasas_por_pertinencia.png')
