from common import *
import numpy as np
R=rows(); P=R["PCT >=0.5 ng/mL, SBI"]; I=R["PCT >0.5 ng/mL, IBI"]
M={}
for r in csv.DictReader(open(CSV+"table3_metaregression.csv")):
    M[(r["model"],r["measure"],r["covariate"])]=r
se=M[("multivariable","sensitivity","rule vs PCT alone")]; sp=M[("multivariable","specificity","rule vs PCT alone")]
fig=new_fig()
ax1=fig.add_axes([0.06,0.27,0.40,0.54]); ax2=fig.add_axes([0.58,0.27,0.38,0.52])
fig.text(0.06,0.93,"PCT sola (≥0,5 ng/mL), infección bacteriana grave",fontsize=22,fontweight="bold",va="center")
fig.text(0.06,0.875,f"{P['k']} estudios, n = {P['n']}, {P['cases']} casos",fontsize=18,color=GRAY,va="center")
fig.text(0.58,0.93,"Regla con PCT frente a PCT sola",fontsize=22,fontweight="bold",va="center")
fig.text(0.58,0.875,"razón de odds (metarregresión multivariable)",fontsize=18,color=GRAY,va="center")
for y,col,c,name in [(1,"Se",ORANGE,"Sensibilidad"),(0,"Sp",BLUE,"Especificidad")]:
    v,lo,hi=float(P[col]),float(P[col+"_lo"]),float(P[col+"_hi"])
    ax1.plot([lo,hi],[y,y],color=c,lw=6,solid_capstyle="butt"); ax1.scatter([v],[y],s=500,color=c,edgecolor="white",linewidth=2,zorder=3)
    ax1.text(0,y+0.3,f"{name}: {f(v)} % ({f(lo)}–{f(hi)})",ha="left",fontsize=20,fontweight="bold",color=c)
ax1.set_xlim(0,100); ax1.set_ylim(-0.6,1.7); ax1.set_yticks([]); ax1.spines["left"].set_visible(False)
ax1.set_xticks([0,25,50,75,100]); ax1.tick_params(labelsize=18); ax1.set_xlabel("%",fontsize=20); ax1.grid(axis="x",color="#e3e3e3",zorder=0)
ax1.axvline(50,color=GRAY,lw=1.2,ls=":")
for y,row,c,name in [(1,se,ORANGE,"Sensibilidad"),(0,sp,BLUE,"Especificidad")]:
    v,lo,hi=float(row["OR"]),float(row["lo"]),float(row["hi"])
    ax2.plot([lo,hi],[y,y],color=c,lw=6,solid_capstyle="butt"); ax2.scatter([v],[y],s=500,color=c,edgecolor="white",linewidth=2,zorder=3)
    d=lambda x:f(x,1) if x>=1 else f(x,2)
    ax2.text(0.04,y+0.3,f"{name}: OR {d(v)} ({d(lo)}–{d(hi)})",ha="left",fontsize=20,fontweight="bold",color=c)
ax2.set_xscale("log"); ax2.set_xlim(0.04,60); ax2.axvline(1,color=INK,lw=1.5); ax2.set_ylim(-0.6,1.7); ax2.set_yticks([]); ax2.spines["left"].set_visible(False)
ax2.set_xticks([0.1,1,10]); ax2.set_xticklabels(["0,1","1","10"]); ax2.tick_params(labelsize=18); ax2.minorticks_off()
ax2.set_xlabel("OR (escala logarítmica); 1 = sin diferencia",fontsize=20)
fig.text(0.06,0.125,f"PCT sola frente a infección invasiva: 1 estudio, 6 casos, sensibilidad {f(I['Se'])} % ({f(I['Se_lo'])}–{f(I['Se_hi'])}).",fontsize=18,color=INK,va="center")
fig.text(0.06,0.082,"OR > 1: la regla sube la sensibilidad; OR < 1: la regla baja la especificidad.",fontsize=18,color=GRAY,va="center")
fig.text(0.06,0.039,"Metarregresión no prespecificada: descriptiva, no causal. Datos propios de MS1, en revisión.",fontsize=18,color=GRAY,va="center")
fig.savefig(OUT+"F6_pct_sola_metarregresion.png")
print(se["OR"],se["lo"],se["hi"],sp["OR"],sp["lo"],sp["hi"])
