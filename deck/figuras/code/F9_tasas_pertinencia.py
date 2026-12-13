from fbstyle import *
import pandas as pd
t=pd.read_csv('/home/claude/ms/code/ms3_outputs/table2_rates.csv'); t=t[t.year<=2024]
f=fig(); ax=f.add_axes([0.1,0.16,0.60,0.78])
ax.axvspan(2021.5,2022.5,color='#fbe9d5',zorder=0)
a=pd.read_csv('/home/claude/ms/code/ms3_outputs/apc.csv').set_index('series')
cfg=[('High',BLUE,'Alta pertinencia',12,26),('Intermediate',GREEN,'Intermedia',-30,1.3),('Low value',ORANGE,'Bronquiolitis (valor bajo)',12,6.5)]
for c,col,lab,off,ly in cfg:
    ax.plot(t.year,t[c],'-o',color=col,lw=3,ms=7,zorder=3)
    for yr in (2021,2022,2024):
        v=t.loc[t.year==yr,c].iloc[0]
        ax.annotate(es(v,2),(yr,v),textcoords='offset points',xytext=(0,off),ha='center',fontsize=18,color=col,fontweight='bold')
    r=a.loc[c]
    ax.text(2024.55,ly,f'{lab}\nCambio anual {es(r.apc,1)}%\n({es(r.lo,1)}-{es(r.hi,1)})',color=col,va='center',fontsize=18,clip_on=False)
ax.set_yscale('log'); ax.set_ylim(0.008,60)
ax.set_yticks([0.01,0.1,1,10]); ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,_: es(v,2) if v<1 else es(v)))
ax.set_ylabel('PCT por 1000 atendidos (escala log)'); ax.set_xticks(range(2015,2025)); ax.tick_params(axis='x',labelsize=16)
ax.set_xlim(2014.6,2024.4); ax.minorticks_off()
ax.text(2022,0.0105,'2022',ha='center',color=ORANGE,fontsize=18,fontweight='bold')
f.text(0.1,0.02,'RIPS/SISPRO, 0-17 años. Datos propios, no publicado.',fontsize=18,color=GREY)
f.savefig(OUT+'F9_tasas_por_pertinencia.png')
