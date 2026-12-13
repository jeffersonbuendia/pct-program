from icons import *
import sys
from matplotlib.lines import Line2D
R=rows()["PECARN (validation), IBI"]; C=counts(R)
cats=cat_array(C)
fmt=lambda x:str(x)
def frame(step,reveal=1.0):
    fig=plt.figure(figsize=(13.3334,7.5),dpi=96,facecolor="white")
    cap={1:"1000 lactantes con fiebre",2:f"{C['sick']} tienen infección invasiva",
         3:f"La regla detecta {C['tp']} y deja escapar {C['fn']}",
         4:f"{C['tn']} sanos quedan en bajo riesgo",
         5:f"{C['fp']} sanos quedan en alto riesgo"}[step]
    fig.text(0.03,0.945,cap,fontsize=30,fontweight="bold",color=INK,va="center")
    ax=fig.add_axes([0.02,0.17,0.64,0.70]); draw_grid(ax,cats,step,reveal,s=62)
    if step>=3:
        ax.set_ylim(-0.8,NR+1.6)
        ax.annotate("1 se escapa",xy=(C['tp'],NR-1+0.5),xytext=(C['tp']+4,NR+1.0),fontsize=18,color=INK,va="center",arrowprops=dict(arrowstyle="-|>",color=INK,lw=1.5))
    # panel derecho
    px=0.685
    def t(y,txt,fs=20,c=INK,w="normal"): fig.text(px,y,txt,fontsize=fs,color=c,fontweight=w,va="center")
    pe=f(C['prev']*100).replace("  "," ")
    if step==1:
        t(0.78,"Cohorte hipotética",22,INK,"bold"); t(0.71,"de 1000 lactantes con",20); t(0.66,"fiebre, con la prevalencia",20); t(0.61,f"observada: {f(C['prev']*100)} %",20)
        t(0.52,f"(95 casos de 3838)",20,GRAY)
    if step>=2:
        t(0.80,f"{C['sick']}",44,ORANGE,"bold"); t(0.735,"con infección invasiva",20)
    if step>=3:
        t(0.64,f"{C['tp']} detectados",24,ORANGE,"bold"); t(0.585,f"{C['fn']} se escapa (aro)",20,INK)
        t(0.525,f"Sensibilidad {f(C['se']*100)} %",22,INK,"bold"); t(0.475,"de los enfermos, cuántos detecto",18,GRAY)
    if step>=4:
        t(0.395,f"{C['tn']} sanos en bajo riesgo",22,GREEN,"bold")
        t(0.345,f"Especificidad {f(C['sp']*100)} %",22,INK,"bold"); t(0.295,"de los sanos, cuántos descarto",18,GRAY)
    if step>=5:
        t(0.215,f"{C['fp']} sanos en alto riesgo",22,BLUE,"bold"); t(0.17,"(falsos positivos)",20,BLUE)
    # leyenda directa abajo
    fig.text(0.03,0.095,"Regla PECARN, infección bacteriana invasiva: 5 estudios, 3838 lactantes, 95 casos. Cifras de MS1, en revisión.",fontsize=18,color=GRAY,va="center")
    fig.text(0.03,0.045,"Los 1000 son una cohorte hipotética con la prevalencia observada; cada punto es un lactante. Cifras redondeadas.",fontsize=18,color=GRAY,va="center")
    return fig
if __name__=="__main__":
    print(C)
    for s in range(1,6):
        fg=frame(s); fg.savefig(OUT+f"F5A_{s}.png",dpi=200); plt.close(fg)
