from common import *
R=rows()
spec=[("PECARN (validación)","PECARN (validation), IBI",BLUE),("Step-by-Step","Step-by-Step, IBI",ORANGE),("AAP con PCT","AAP with PCT, IBI",GREEN)]
fig=new_fig()
axL=fig.add_axes([0.31,0.20,0.29,0.62]); axR=fig.add_axes([0.67,0.20,0.31,0.62])
ys=[2,1,0]
for ax,col,lab in [(axL,"Se","Sensibilidad (%)"),(axR,"Sp","Especificidad (%)")]:
    for (name,key,c),y in zip(spec,ys):
        r=R[key]; v,lo,hi=float(r[col]),float(r[col+"_lo"]),float(r[col+"_hi"])
        ax.plot([lo,hi],[y,y],color=c,lw=5,solid_capstyle="butt",zorder=2)
        ax.scatter([v],[y],s=420,color=c,zorder=3,edgecolor="white",linewidth=2)
        ax.text(v if col=="Sp" else min(v,92),y+0.28,f"{f(v)}  ({f(lo)}–{f(hi)})",ha="center",va="bottom",fontsize=19,fontweight="bold",color=c)
    ax.set_xlim(*((70,100) if col=="Se" else (0,100))); ax.set_ylim(-0.7,2.8); ax.set_yticks([]); ax.set_xticks([70,80,90,100] if col=="Se" else [0,25,50,75,100])
    ax.tick_params(labelsize=18); ax.set_xlabel(lab,fontsize=20); ax.spines["left"].set_visible(False)
    ax.grid(axis="x",color="#e3e3e3",zorder=0)
    ax.axvline(100,color="none")
# etiquetas de fila
for (name,key,c),y in zip(spec,ys):
    r=R[key]; yy=0.20+0.62*(y+0.7)/3.5
    fig.text(0.015,yy+0.012,name,fontsize=22,fontweight="bold",color=c,va="center")
    fig.text(0.015,yy-0.040,f"{r['k']} estudios, n = {n_fmt(r['n'])}, {r['cases']} casos",fontsize=18,color=GRAY,va="center")
fig.text(0.015,0.07,"Infección bacteriana invasiva. Estimaciones agrupadas con IC 95 %; el eje de sensibilidad empieza en 70 %. MS1, en revisión.",fontsize=18,color=GRAY,va="center")
fig.savefig(OUT+"F5_forest_reglas_ibi.png")
