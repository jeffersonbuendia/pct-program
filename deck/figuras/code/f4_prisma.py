from common import *
fig=new_fig(); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,13.333); ax.set_ylim(0,7.5); ax.axis("off")
def rect(x,y,w,h,fc="white",ec=INK,lw=1.8): ax.add_patch(plt.Rectangle((x,y),w,h,fc=fc,ec=ec,lw=lw,zorder=2))
w,h,gap=1.75,1.5,0.35; x0=(13.333-(6*w+5*gap))/2; yb=5.3
xs=[x0+i*(w+gap) for i in range(6)]
main=[("501","registros\nidentificados"),("202","registros\ncribados"),("38","informes\nevaluados"),("15","estudios\nnuevos"),("14","previos\n(Norman-Bruce\n2024)"),("29","estudios\nen total")]
for i,(n,t) in enumerate(main):
    rect(xs[i],yb,w,h,fc="#eaf1f7" if i==5 else "white")
    ax.text(xs[i]+w/2,yb+h-0.38,n,ha="center",va="center",fontsize=32,fontweight="bold",color=BLUE,zorder=3)
    ax.text(xs[i]+w/2,yb+0.52,t,ha="center",va="center",fontsize=18,color=INK,linespacing=1.0,zorder=3)
for i in range(3):
    ax.annotate("",xy=(xs[i+1],yb+h/2),xytext=(xs[i]+w,yb+h/2),arrowprops=dict(arrowstyle="-|>",color=INK,lw=1.8),zorder=1)
for i in (3,4):
    ax.text(xs[i]+w+gap/2,yb+h/2,"+" if i==3 else "=",ha="center",va="center",fontsize=30,fontweight="bold",zorder=3)
ew,eh,ey=1.9,1.9,3.0
ex=["299 eliminados\nantes del cribado\n(duplicados,\nfuera de tema)","161 excluidos\nen el cribado\n(población, tema\no diseño)","3 sin recuperar;\n23 excluidos tras\nleer el informe"]
for i,t in enumerate(ex):
    cx=xs[i]+w+gap/2
    ax.annotate("",xy=(cx,ey+eh),xytext=(cx,yb+h/2),arrowprops=dict(arrowstyle="-|>",color=INK,lw=1.8),zorder=1)
    rect(cx-ew/2,ey,ew,eh)
    ax.text(cx,ey+eh/2,t,ha="center",va="center",fontsize=18,linespacing=1.1,zorder=3)
ax.add_patch(plt.Rectangle((0.4,0.3),12.53,2.3,fc="#fbf1e6",ec=ORANGE,lw=2))
ax.text(0.6,2.28,"Advertencias",fontsize=22,fontweight="bold",color="#8a4e0e",va="center")
ws=["Riesgo de sesgo alto en\nselección: 11 de 15\nestudios nuevos","Ningún estudio\nde Latinoamérica","Embase no fue\nbuscado","El segundo revisor\nfue un agente de IA"]
cw=12.53/4
for i,t in enumerate(ws):
    ax.text(0.4+cw*i+cw/2,1.2,t,ha="center",va="center",fontsize=20,color=INK,linespacing=1.1)
    if i: ax.plot([0.4+cw*i]*2,[0.5,1.95],color=ORANGE,lw=1)
ax.text(0.4,7.1,"Búsqueda actualizada: 19 jun 2023 a dic 2026",ha="left",va="center",fontsize=18,color=GRAY)
ax.text(12.93,7.1,"Borrador no publicado, sin registro de protocolo",ha="right",va="center",fontsize=18,color=GRAY)
fig.savefig(OUT+"F4_prisma_es.png")
