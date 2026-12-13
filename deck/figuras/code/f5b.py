from icons import *
import sys
R=rows()
def make(pecarn_key,out,pecarn_label,outcome_note):
    A=counts(R["PCT >=0.5 ng/mL, SBI"]); B=counts(R[pecarn_key]); print(out,A,B)
    fig=new_fig()
    for k,(Cc,x0,ttl,sub,tcol) in enumerate([(A,0.02,"PCT sola (≥0,5 ng/mL)","Específica, pero deja escapar a la mitad",ORANGE),
                                           (B,0.52,pecarn_label,"Sensible, pero muchos falsos positivos",BLUE)]):
        fig.text(x0+0.01,0.945,ttl,fontsize=24,fontweight="bold",color=INK,va="center")
        fig.text(x0+0.01,0.89,sub,fontsize=20,color=tcol,fontweight="bold",va="center")
        ax=fig.add_axes([x0,0.39,0.46,0.44]); cats=cat_array(Cc); draw_grid(ax,cats,5,1.0,s=26)
        # fix colour: step5 pinta TP naranja, FN aro, TN verde, FP azul
        y=0.335
        fig.text(x0+0.01,y,f"Sensibilidad {f(Cc['se']*100)} %: detecta {Cc['tp']} de {Cc['sick']} enfermos",fontsize=19,color=INK,va="center")
        fig.text(x0+0.01,y-0.05,f"Especificidad {f(Cc['sp']*100)} %: descarta {Cc['tn']} de {Cc['heal']} sanos",fontsize=19,color=INK,va="center")
        fig.text(x0+0.01,y-0.10,f"{Cc['fn']} enfermos se escapan; {Cc['fp']} sanos en alto riesgo",fontsize=19,color=INK,va="center")
    lax=fig.add_axes([0,0,1,1]); lax.set_xlim(0,1); lax.set_ylim(0,1); lax.axis("off"); lax.patch.set_alpha(0)
    ly=0.185
    items=[(0.03,ORANGE,"enfermo detectado",0),(0.235,"white","enfermo que se escapa",2.2),(0.46,GREEN,"sano descartado",0),(0.66,BLUE,"sano en alto riesgo (falso positivo)",0)]
    for xx,c,t,lw in items:
        lax.scatter([xx],[ly],s=140,c=c,edgecolors=ORANGE if lw else c,linewidths=lw or 0)
        lax.text(xx+0.012,ly,t,fontsize=18,va="center",color=INK)
    fig.text(0.5,0.105,"Sensibilidad: de los enfermos, cuántos detecto.  Especificidad: de los sanos, cuántos descarto.",fontsize=22,fontweight="bold",ha="center",va="center",color=INK)
    fig.text(0.5,0.04,outcome_note,fontsize=18,color=GRAY,ha="center",va="center")
    fig.savefig(OUT+out); plt.close(fig)
make("PECARN, SBI","F5B_pct_vs_pecarn.png","Regla PECARN","Cohorte hipotética de 1000 lactantes en cada lado, con la prevalencia observada en cada análisis (SBI). Cifras de MS1, en revisión.")
make("PECARN (validation), IBI","F5B_alt_pecarn_ibi.png","Regla PECARN (infección invasiva)","Cada lado: 1000 lactantes hipotéticos con la prevalencia de su análisis; desenlaces distintos (PCT: SBI; PECARN: IBI). MS1, en revisión.")
