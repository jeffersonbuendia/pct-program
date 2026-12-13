from common import *
import numpy as np
def counts(row,per=1000):
    n=float(row["n"]); c=float(row["cases"]); se=float(row["Se"])/100; sp=float(row["Sp"])/100
    prev=c/n; sick=round(prev*per); heal=per-sick
    tp=round(sick*se); fn=sick-tp; tn=round(heal*sp); fp=heal-tn
    return dict(prev=prev,sick=sick,heal=heal,tp=tp,fn=fn,tn=tn,fp=fp,se=se,sp=sp,n=int(n),cases=int(c),
                exact=dict(sick=prev*per,tp=prev*per*se,fn=prev*per*(1-se),tn=(1-prev)*per*sp,fp=(1-prev)*per*(1-sp)))
NC,NR=40,25
def cat_array(c):
    # orden: TP, FN, TN, FP (enfermos primero, en las primeras filas)
    return np.array([0]*c["tp"]+[1]*c["fn"]+[2]*c["tn"]+[3]*c["fp"])  # 0 TP,1 FN,2 TN,3 FP
def colors_for(cats,step,reveal=1.0):
    """devuelve (face,edge,lw) por icono segun paso (1..5) y avance de revelado 0..1"""
    N=len(cats); face=[LGRAY]*N; edge=[LGRAY]*N; lw=[0.0]*N
    idx=np.arange(N)
    def vis(mask):  # revela progresivamente dentro de la categoria
        sel=np.where(mask)[0]; k=int(round(len(sel)*reveal)); m=np.zeros(N,bool); m[sel[:k]]=True; return m
    def paint(m,fc,ec=None,w=0.0):
        for i in np.where(m)[0]: face[i]=fc; edge[i]=ec or fc; lw[i]=w
    sick=(cats<=1)
    if step>=2: paint(vis(sick) if step==2 else sick,ORANGE)
    if step>=3:
        paint(vis(cats==1) if step==3 else cats==1,"white",ORANGE,2.2)   # no detectados: aro
    if step>=4:
        paint(vis(cats==2) if step==4 else cats==2,GREEN)
    if step>=5:
        paint(vis(cats==3) if step==5 else cats==3,BLUE)
    return face,edge,lw
def draw_grid(ax,cats,step,reveal=1.0,s=60):
    N=len(cats); xs=np.arange(N)%NC; ys=NR-1-(np.arange(N)//NC)
    face,edge,lw=colors_for(cats,step,reveal)
    ax.scatter(xs,ys,s=s,c=face,edgecolors=edge,linewidths=lw,zorder=2)
    ax.set_xlim(-0.8,NC-0.2); ax.set_ylim(-0.8,NR-0.2); ax.axis("off"); ax.set_aspect("equal")
