import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch, Rectangle
plt.rcParams["font.family"]="DejaVu Sans"
BL="#1f5a8a"; OR="#d9822b"; GR="#6b6b6b"; GN="#3a7d44"; LG="#eef1f4"; RD="#a63d2f"
OUT="/home/claude/pct-program/deck/figuras/"
def canvas():
    fig=plt.figure(figsize=(13.33,7.5)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,13.33); ax.set_ylim(0,7.5); ax.axis("off"); return fig,ax
def box(ax,x,y,w,h,fc=LG,ec=GR,lw=1.5,r=0.12):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f"round,pad=0,rounding_size={r}",fc=fc,ec=ec,lw=lw))
def save(fig,n): fig.savefig(OUT+n,dpi=200,facecolor="white"); plt.close(fig)
def bullets(ax,x,y,items,fs=20,gap=0.78,color="#222"):
    for i,t in enumerate(items): ax.text(x,y-i*gap,t,fontsize=fs,va="top",color=color,linespacing=1.25)

# F0
fig,ax=canvas()
ax.text(0.9,6.5,"Declaración de conflictos de interés",fontsize=30,weight="bold",color=BL,va="top")
ax.plot([0.9,12.4],[5.75,5.75],color=GR,lw=1.2)
rows=[("Patrocinio","Charla patrocinada por Thermo Fisher Scientific."),
("Financiación","Los análisis presentados no recibieron financiación de Thermo Fisher ni de otra entidad; fueron realizados desde la Universidad de Antioquia."),
("Vínculo previo","Modelador de economía de la salud para AbbVie (contratista independiente, 2024-2025), no relacionado con procalcitonina."),
("Manuscritos","Los manuscritos 1 y 2 están en revisión y disponibles como preprint; el 3 está en preparación.")]
import textwrap
y=5.3
for h,t in rows:
    ax.text(0.9,y,h,fontsize=20,weight="bold",color=OR,va="top")
    w=textwrap.fill(t,56); ax.text(3.6,y,w,fontsize=20,va="top",color="#222",linespacing=1.3)
    y-=0.15+0.42*(w.count("\n")+1)+0.2
save(fig,"F0_conflictos_intereses.png")

# F1
fig,ax=canvas()
cols=[(BL,"A. Evidencia","¿Funciona?","Exactitud diagnóstica de la PCT en lactantes febriles"),
(OR,"B. Práctica","¿Se usa donde debe?","Uso de PCT en niños colombianos"),
(GN,"C. Costo","¿Vale lo que cuesta?","Costo-utilidad de estrategias en lactantes de 29-60 días")]
for i,(c,t,q,d) in enumerate(cols):
    x=0.7+i*4.2
    box(ax,x,2.2,3.6,3.9,fc="white",ec=c,lw=3)
    ax.add_patch(Rectangle((x,5.2),3.6,0.9,fc=c,ec=c))
    ax.text(x+1.8,5.65,t,color="white",fontsize=24,weight="bold",ha="center",va="center")
    ax.text(x+1.8,4.55,q,fontsize=21,weight="bold",ha="center",va="center",color=c)
    ax.text(x+1.8,3.3,textwrap.fill(d,24),fontsize=18,ha="center",va="center",color="#222",linespacing=1.3)
    if i<2: ax.add_patch(FancyArrowPatch((x+3.65,4.1),(x+4.15,4.1),arrowstyle="-|>",mutation_scale=30,color=GR,lw=3))
ax.text(6.67,1.4,"evidencia  →  práctica  →  costo",fontsize=24,ha="center",color=GR,weight="bold")
ax.text(6.67,0.75,"Lactante febril sin foco: 0-90 días en el manuscrito 1; 29-60 días en el manuscrito 2",fontsize=18,ha="center",color="#222")
save(fig,"F1_hoja_de_ruta.png")

# F2
fig,ax=canvas()
for i,(big,lab) in enumerate([("n = 137","niños de 0-36 meses"),("29,9%","con infección bacteriana grave"),("78%","de ellas, urinaria")]):
    x=0.7+i*4.2; box(ax,x,4.5,3.6,2.4,fc=LG,ec="none")
    ax.text(x+1.8,6.0,big,fontsize=44,weight="bold",color=BL if i!=1 else OR,ha="center",va="center")
    ax.text(x+1.8,5.0,textwrap.fill(lab,22),fontsize=18,ha="center",va="center",color="#222")
a=fig.add_axes([0.30,0.17,0.55,0.26])
a.barh(["Días de fiebre","PCR > 80 mg/L"],[2.56,2.79],color=[GN,BL],height=0.55)
a.axvline(1,color=GR,lw=1.5,ls="--"); a.set_xlim(0,3.4)
a.text(1.03,1.52,"sin asociación (OR = 1)",fontsize=18,color=GR,va="bottom")
for yv,v in [(0,2.56),(1,2.79)]: a.text(v+0.05,yv,f"OR {v:.2f}".replace(".",","),fontsize=20,weight="bold",va="center")
a.set_xlabel("Razón de momios (OR) para infección bacteriana grave",fontsize=20)
a.tick_params(labelsize=20); [a.spines[s].set_visible(False) for s in("top","right")]
a.set_ylim(-0.6,1.9)
from matplotlib.ticker import FuncFormatter
a.xaxis.set_major_formatter(FuncFormatter(lambda v,p:f"{v:.1f}".replace(".",",")))
ax.text(12.7,4.1,"Cohorte local de Rionegro; sin medición de PCT",fontsize=18,ha="right",color=GR)
save(fig,"F2_rionegro_cifras_or.png")

# F3
fig,ax=canvas()
ax.text(0.8,7.0,"Seis niños con bacteriemia oculta (6 de 137; 4,4%)",fontsize=26,weight="bold",color=BL,va="top")
for i in range(6):
    x=1.5+i*1.7; hi=i<3
    ax.add_patch(Circle((x,4.9),0.55,fc=OR if hi else "#c9ced4",ec="none"))
    ax.text(x,4.9,str(i+1),fontsize=24,weight="bold",color="white" if hi else "#444",ha="center",va="center")
ax.annotate("",xy=(1.5-0.6,3.95),xytext=(1.5+3.4+0.6,3.95),arrowprops=dict(arrowstyle="-",color=OR,lw=3))
ax.text(3.2,3.7,"3 de 6 tenían PCR < 10 mg/L\n(3,99; 4,89 y 9,2 mg/L)",fontsize=20,ha="center",va="top",color=OR,weight="bold",linespacing=1.3)
ax.text(8.0,3.7,"Fiebre de 18 a 48 h en los seis",fontsize=20,va="top",color="#222",ha="left")
ax.text(8.8,3.0,"",fontsize=18)
box(ax,0.8,0.7,11.7,1.5,fc="#fbeee6",ec=RD,lw=3)
ax.text(6.65,1.45,"La cohorte no midió PCT: es una hipótesis, no un hallazgo",fontsize=24,weight="bold",color=RD,ha="center",va="center")
save(fig,"F3_rionegro_bacteriemias.png")

# two-column helper
def twocol(name,lt,rt,li,ri,lc,rc,fs=20,note=None):
    fig,ax=canvas()
    for x,t,items,c in [(0.5,lt,li,lc),(6.9,rt,ri,rc)]:
        box(ax,x,0.7,5.9,6.3,fc="white",ec=c,lw=3)
        ax.add_patch(Rectangle((x,6.1),5.9,0.9,fc=c,ec=c))
        ax.text(x+2.95,6.55,t,color="white",fontsize=24,weight="bold",ha="center",va="center")
        y=5.8
        for it in items:
            w=textwrap.fill(it,37 if fs==18 else 36); n=w.count("\n")+1
            ax.text(x+0.3,y,"•",fontsize=fs,color=c,va="top"); ax.text(x+0.65,y,w,fontsize=fs,va="top",color="#222",linespacing=1.15)
            y-=0.31*n+0.2
    if note: ax.text(6.67,0.3,note,fontsize=18,ha="center",color=GR)
    save(fig,name)
twocol("F11_datos_vs_hipotesis.png","Lo que muestran los datos","Hipótesis no comprobadas",
["Aumento sostenido 2015-2024","Escalón en 2022 en todos los grupos: mayor en respiratorios (x5,6 a x5,9 en tasas) que en alta plausibilidad (x2,7)","Razón de tasas: 0,05 (2015-2021) a 0,16-0,18 desde 2022","2025 coincide con denominadores que se duplican"],
["Disponibilidad del test","Guías (AAP 2021) en lactantes: en fiebre sin foco el salto fue solo x2,7, lo que pesa en contra","Cambios de reporte o facturación (la factura electrónica explicaría 2025, no 2022)","Práctica defensiva"],BL,OR,fs=18,note="Datos propios, no publicados (manuscrito 3)")
twocol("F16_se_puede_decir.png","Se puede decir","No se puede decir",
["Las reglas con PCT detectan más de 92% de las infecciones bacterianas invasivas, con especificidad cercana a 50%; la PCT sola no descarta infección bacteriana grave","El uso de PCT crece rápido en Colombia; entre 14% y 32% se asocia a bronquiolitis o IRA baja, pero por niño atendido se pide más en infecciones graves","En un modelo, la guía AAP con PCT cuesta menos, pero el resultado depende de un supuesto de especificidad"],
["Que la PCT habría detectado las bacteriemias de Rionegro","Que la guía AAP 2021 causó el aumento","Que el aumento de 2025 sea real","Que el uso en bronquiolitis sea inapropiado en cada caso","Que la PCT sea costo-efectiva fuera de la ruta AAP"],GN,RD,fs=18,
note="Siguiente paso: comparación directa de ambas rutas AAP (prospectiva, Latinoamérica) y manuscrito 4")

# F12 DiD illustrative
fig,ax=canvas()
a=fig.add_axes([0.09,0.2,0.84,0.6])
import numpy as np
t=np.array([0,1,2,3,4,5]); 
ctrl=[2,2.2,2.4,2.6,2.8,3.0]; exp=[3,3.2,3.4,4.4,4.6,4.8]; cf=[3,3.2,3.4,3.6,3.8,4.0]
a.plot(t[:4],ctrl[:4],color=GR,lw=4); a.plot(t[3:],ctrl[3:],color=GR,lw=4)
a.plot(t,exp,color=BL,lw=4); a.plot(t[2:],cf[2:],color=BL,lw=3,ls="--")
a.axvline(2.0,color=OR,lw=2.5); a.text(1.95,5.35,"Guía AAP 2021",fontsize=20,color=OR,ha="right",weight="bold")
a.text(5.1,4.85,"Lactantes 8-60 días\n(expuestos)",fontsize=20,color=BL,va="center")
a.text(5.1,3.0,"Grupos de control",fontsize=20,color=GR,va="center")
a.text(5.1,3.95,"tendencia\ncontrafactual",fontsize=18,color=BL,va="center")
a.annotate("",xy=(4.6,4.75),xytext=(4.6,4.05),arrowprops=dict(arrowstyle="<->",color=RD,lw=2.5))
a.text(4.3,4.1,"efecto\nde la guía",fontsize=18,color=RD,ha="right",va="center")
a.set_xlim(0,6.6); a.set_ylim(1.5,5.6); a.set_xticks([1.25,3.75]); a.set_xticklabels(["Antes","Después"],fontsize=20); a.set_yticks([])
a.set_ylabel("Uso de PCT (unidades arbitrarias)",fontsize=20); [a.spines[s].set_visible(False) for s in("top","right")]
ax.text(0.7,7.2,"Esquema ilustrativo, sin datos",fontsize=26,weight="bold",color=RD,va="top")
box(ax,7.9,6.55,4.9,0.7,fc="#fbeee6",ec=RD,lw=3); ax.text(10.35,6.9,"Sin datos ni resultados todavía",fontsize=18,color=RD,ha="center",va="center",weight="bold")
save(fig,"F12_did_ilustrativo.png")

# F12b cronograma
fig,ax=canvas()
ax.text(0.7,7.2,"Diseño del manuscrito 4 (en curso): cronograma",fontsize=26,weight="bold",color=BL,va="top")
ax.add_patch(Rectangle((0.8,4.3),5.2,0.6,fc="#cfdbe8",ec="none")); ax.add_patch(Rectangle((6.0,4.3),6.5,0.6,fc="#f3d9bd",ec="none"))
ax.text(3.4,4.6,"Antes de la guía (pre)",fontsize=20,ha="center",va="center"); ax.text(9.25,4.6,"Después de la guía (post)",fontsize=20,ha="center",va="center")
ax.plot([6.0,6.0],[4.2,5.4],color=OR,lw=4); ax.text(6.0,5.55,"Guía AAP 2021",fontsize=20,weight="bold",color=OR,ha="center")
ax.text(0.8,4.15,"2015",fontsize=18,color=GR,va="top"); ax.text(12.5,4.15,"2024",fontsize=18,color=GR,va="top",ha="right")
ax.text(6.67,3.55,"serie mensual (SISPRO, mes y edad fina: pendiente de obtener)",fontsize=18,color=GR,ha="center",va="top")
box(ax,0.8,0.8,5.8,2.2,fc="white",ec=BL,lw=3); ax.text(3.7,2.75,"Grupo expuesto",fontsize=20,weight="bold",color=BL,ha="center",va="top")
ax.text(3.7,1.95,"Lactantes de 8 a 60 días",fontsize=20,ha="center",va="top")
box(ax,6.9,0.8,5.8,2.2,fc="white",ec=GR,lw=3); ax.text(9.8,2.75,"Grupos de control",fontsize=20,weight="bold",color=GR,ha="center",va="top")
ax.text(9.8,1.95,"Control negativo: bronquiolitis\n(la guía la excluye)",fontsize=20,ha="center",va="top",linespacing=1.3)
save(fig,"F12b_cronograma_aap2021.png")
