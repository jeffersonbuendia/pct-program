from common import *
R=rows()
g=[("PECARN\n≤28 d","PECARN, <=28 days, IBI",BLUE),("AAP con PCT\n8–21 d","AAP with PCT, 8-21 d, IBI",GREEN),("AAP con PCT\n22–28 d","AAP with PCT, 22-28 d, IBI",GREEN),("AAP con PCT\n29–60 d","AAP with PCT, 29-60 d, IBI",GREEN)]
fig=new_fig(); ax=fig.add_axes([0.07,0.23,0.91,0.64])
xs=[0,1.25,2.25,3.25]; bw=0.36
for x,(lab,key,c) in zip(xs,g):
    r=R[key]
    for dx,col,alpha,hatch in [(-bw/2-0.02,"Se",1,None),(bw/2+0.02,"Sp",0.45,None)]:
        v,lo,hi=float(r[col]),float(r[col+"_lo"]),float(r[col+"_hi"])
        ax.bar(x+dx,v,width=bw,color=c,alpha=alpha,zorder=2)
        ax.errorbar(x+dx,v,yerr=[[v-lo],[hi-v]],color=INK,lw=2,capsize=5,zorder=3)
        ax.text(x+dx,hi+2.5 if hi<92 else hi+2.5,f(v),ha="center",va="bottom",fontsize=19,fontweight="bold",color=INK)
ax.set_ylim(0,112); ax.set_xlim(-0.6,3.85); ax.set_xticks(xs)
ax.set_xticklabels([f"{l}\n{R[k]['k']} cohorte{'s' if int(R[k]['k'])>1 else ''}, {R[k]['cases']} IBI" for l,k,_ in g],fontsize=19)
for tl,(l,k,c) in zip(ax.get_xticklabels(),g): tl.set_color(c)
ax.tick_params(axis="x",length=0,pad=12); ax.set_yticks([0,25,50,75,100]); ax.tick_params(labelsize=18)
ax.set_ylabel("%",fontsize=20,rotation=0,labelpad=16,va="center"); ax.grid(axis="y",color="#e3e3e3",zorder=0); ax.spines["bottom"].set_position(("data",0))
ax.plot([0.62,0.62],[0,110],color=LGRAY,lw=1.5,ls="--")
fig.text(0.07,0.945,"Sensibilidad (color pleno)",fontsize=20,fontweight="bold",color=INK,va="center"); fig.text(0.36,0.945,"Especificidad (color claro)",fontsize=20,fontweight="bold",color=GRAY,va="center")
fig.text(0.07,0.04,"IBI = infección bacteriana invasiva. Barras: estimación e IC 95 %. MS1, en revisión.",fontsize=18,color=GRAY,va="center")
fig.savefig(OUT+"F7_por_edad.png")
