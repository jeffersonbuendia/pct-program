import pandas as pd, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from matplotlib.colors import ListedColormap
OUT='/home/claude/pct-program/deck/v6/figuras/'; BIA='/home/claude/pct-program/ms4/outputs/bia/'
M1='/home/claude/ms/code/ms1_outputs/table2_pooled_accuracy.csv'; M2='/home/claude/ms/code/ms2_outputs/'; M3='/home/claude/pct-program/ms3/outputs_v4/'
plt.rcParams.update({'font.family':'Inter','font.size':18,'axes.spines.top':False,'axes.spines.right':False,'axes.labelsize':18,'xtick.labelsize':18,'ytick.labelsize':18})
def es(x,d=0): return f"{x:,.{d}f}".replace(',','X').replace('.',',').replace('X','.')
BL='#1F5A8A'; OR='#B5532A'; GR='#3A8047'; GY='#8A96A3'; LG='#B9C3CD'; DK='#1B2A3A'
# ---------- R1 puntos 1000 lactantes
fig=plt.figure(figsize=(12.3,4.9)); ax=fig.add_axes([0.0,0.0,0.52,1]); ax.axis('off')
cats=['d']*24+['m']+['t']*406+['f']*569; cols=40
for i,c in enumerate(cats):
    r,k=divmod(i,cols); x,y=k,-r
    if c=='d': ax.scatter(x,y,s=34,color=OR)
    elif c=='m': ax.scatter(x,y,s=34,facecolors='none',edgecolors=OR,linewidths=2)
    elif c=='t': ax.scatter(x,y,s=34,color=GR)
    else: ax.scatter(x,y,s=34,color=BL)
ax.set_xlim(-1,cols); ax.set_ylim(-25.5,1)
def T(y,s,fs=18,c=DK,w='normal'): fig.text(0.55,y,s,fontsize=fs,color=c,fontweight=w,va='center')
T(0.965,'Regla PECARN, en 1.000 lactantes',19,DK,'bold'); T(0.88,'25 con infección invasiva (IBI)',20,OR,'bold'); T(0.80,'24 detectadas, 1 se escapa (aro)')
T(0.72,'Sensibilidad 95,2 %: de los enfermos,',18,DK,'bold'); T(0.66,'cuántos detecto')
T(0.55,'406 sanos en bajo riesgo',20,GR,'bold'); T(0.47,'Especificidad 41,6 %: de los sanos,',18,DK,'bold'); T(0.41,'cuántos descarto')
T(0.29,'569 sanos en alto riesgo',20,BL,'bold'); T(0.21,'(falsos positivos)')
T(0.11,'Cada punto es un lactante.',16,GY); T(0.03,'Cohorte hipotética con la prevalencia de PECARN.',16,GY)
plt.savefig(OUT+'R1_puntos.png',dpi=200); plt.close()
# ---------- datos MS1
t=pd.read_csv(M1).set_index('analysis')
def r(n): x=t.loc[n]; return x
# ---------- R2 forest reglas
rules=[('PECARN','PECARN (validation), IBI'),('Step-by-Step','Step-by-Step, IBI'),('AAP con PCT','AAP with PCT, IBI')]
fig,axs=plt.subplots(1,2,figsize=(12.3,3.9),sharey=True); ys=[2,1,0]
for ax,(m,lo,hi,xl) in zip(axs,[('Se','Se_lo','Se_hi',(70,100)),('Sp','Sp_lo','Sp_hi',(0,100))]):
    for y,(nm,k) in zip(ys,rules):
        x=t.loc[k]; ax.plot([x[lo],x[hi]],[y,y],color=BL,lw=3); ax.scatter(x[m],y,s=130,color=BL,zorder=3)
        ax.text(x[m],y+0.18,f"{es(x[m],1)} ({es(x[lo],1)}-{es(x[hi],1)})",ha='center',va='bottom',fontsize=18)
    ax.set_xlim(*xl); ax.set_ylim(-0.6,2.9); ax.set_xlabel('Sensibilidad (%)' if m=='Se' else 'Especificidad (%)')
axs[1].tick_params(axis='y',left=False); axs[0].set_yticks(ys); axs[0].set_yticklabels([f"{n}\n{int(t.loc[k].k)} est., n = {es(t.loc[k].n)}, {int(t.loc[k].cases)} casos" for n,k in rules],fontsize=16); axs[0].tick_params(axis='y',length=0); axs[0].spines['left'].set_visible(False); axs[1].spines['left'].set_visible(False)
plt.tight_layout(w_pad=1.5); plt.savefig(OUT+'R2_forest_reglas.png',dpi=200); plt.close()
# ---------- R3 PCT sola + metarregresion
fig,axs=plt.subplots(1,2,figsize=(12.3,4.0))
a=t.loc['PCT >=0.5 ng/mL, SBI']
ax=axs[0]; ax.set_title('PCT sola, infección bacteriana grave',loc='left',fontsize=18)
for y,(m,lo,hi,c,l) in zip([1,0],[('Se','Se_lo','Se_hi',OR,'Sensibilidad'),('Sp','Sp_lo','Sp_hi',BL,'Especificidad')]):
    ax.plot([a[lo],a[hi]],[y,y],color=c,lw=3); ax.scatter(a[m],y,s=130,color=c,zorder=3)
    ax.text(0.01,y+0.2,f"{l}: {es(a[m],1)} % ({es(a[lo],1)}-{es(a[hi],1)})",ha='left',fontsize=18,va='bottom',transform=ax.get_yaxis_transform())
ax.set_xlim(0,100); ax.set_ylim(-0.5,1.9); ax.set_yticks([]); ax.set_xlabel('%'); ax.spines['left'].set_visible(False)
ax=axs[1]; ax.set_title('Regla con PCT frente a PCT sola',loc='left',fontsize=18)
for y,(v,lo,hi,c,l) in zip([1,0],[(8.36,2.66,26.22,OR,'Sensibilidad'),(0.11,0.06,0.20,BL,'Especificidad')]):
    ax.plot([lo,hi],[y,y],color=c,lw=3); ax.scatter(v,y,s=130,color=c,zorder=3)
    ax.text(0.01,y+0.2,f"{l}: OR {es(v,2 if v<1 else 1)} ({es(lo,2 if lo<1 else 1)}-{es(hi,2 if hi<1 else 1)})",ha='left',fontsize=18,va='bottom',transform=ax.get_yaxis_transform(),bbox=dict(fc='white',ec='none',pad=1.5),zorder=4)
ax.set_xscale('log'); ax.axvline(1,color=DK,lw=0.8,ls=(0,(2,3)),zorder=0); ax.set_xlim(0.03,120); ax.set_ylim(-0.5,1.9); ax.set_yticks([]); ax.set_xticks([0.1,1,10]); ax.set_xticklabels(['0,1','1','10']); ax.set_xlabel('OR (escala logarítmica)'); ax.spines['left'].set_visible(False)
plt.tight_layout(w_pad=2); plt.savefig(OUT+'R3_pct_sola.png',dpi=200); plt.close()
# ---------- R4 edad
rows=[('PECARN\n≤28 d','PECARN, <=28 days, IBI'),('AAP con PCT\n8-21 d','AAP with PCT, 8-21 d, IBI'),('AAP con PCT\n22-28 d','AAP with PCT, 22-28 d, IBI'),('AAP con PCT\n29-60 d','AAP with PCT, 29-60 d, IBI')]
fig,ax=plt.subplots(figsize=(12.3,4.4)); x=np.arange(4); w=0.38
try:
    for i,(n,k) in enumerate(rows):
        v=t.loc[k]
        ax.bar(i-w/2,v.Se,w,color=BL,yerr=[[v.Se-v.Se_lo],[v.Se_hi-v.Se]],ecolor=DK,capsize=4); ax.bar(i+w/2,v.Sp,w,color=LG,yerr=[[v.Sp-v.Sp_lo],[v.Sp_hi-v.Sp]],ecolor=DK,capsize=4)
        ax.text(i-w/2,v.Se_hi+2,es(v.Se,1),ha='center',fontsize=18); ax.text(i+w/2,v.Sp_hi+2,es(v.Sp,1),ha='center',fontsize=18)
except KeyError as e: print('KEY',e,[i for i in t.index if 'days' in i])
ax.set_xticks(x); ax.set_xticklabels([n for n,_ in rows]); ax.set_ylim(0,135); ax.set_yticks([0,50,100]); ax.set_ylabel('%')
ax.bar(0,0,color=BL,label='Sensibilidad'); ax.bar(0,0,color=LG,label='Especificidad'); ax.legend(frameon=False,ncol=2,loc='upper center',fontsize=18)
plt.tight_layout(); plt.savefig(OUT+'R4_edad.png',dpi=200); plt.close()
# ---------- R5 especificidad + CEAC
c=pd.read_csv(M2+'fig3_ceac.csv'); g=c.iloc[:,0]/10063.0
fig,axs=plt.subplots(1,2,figsize=(12.3,4.6),gridspec_kw={'width_ratios':[1.15,1]})
ax=axs[0]; sets=[('Combinadas (base)\nóptima: AAP con PCT',55.2,43.6),('REVISE II\nóptima: AAP con PCT',63.4,36.7),('Individuales\nóptima: AAP con PCR',46.7,50.7)]
yv=[2,1,0]
for y,(n,a,b) in zip(yv,sets):
    ax.plot([a,b],[y,y],color=LG,lw=4,zorder=1); ax.scatter(a,y,s=170,color=BL,zorder=3); ax.scatter(b,y,s=170,color=GR,zorder=3)
    ax.text(a+(2.0 if a>b else -2.0),y,es(a,1),ha='left' if a>b else 'right',va='center',fontsize=18,color=BL); ax.text(b+(-2.0 if a>b else 2.0),y,es(b,1),ha='right' if a>b else 'left',va='center',fontsize=18,color=GR)
ax.set_yticks(yv); ax.set_yticklabels([n for n,_,_ in sets],fontsize=16); ax.tick_params(axis='y',length=0); ax.spines['left'].set_visible(False)
ax.set_xlim(25,75); ax.set_ylim(-0.6,3.3); ax.set_xlabel('Especificidad (%)'); ax.set_title('Especificidad que se asume',loc='left',fontsize=18)
ax.scatter([],[],s=120,color=BL,label='AAP con PCT'); ax.scatter([],[],s=120,color=GR,label='AAP con PCR'); ax.legend(frameon=False,fontsize=17,loc='upper right',ncol=2,bbox_to_anchor=(1.0,1.0),handletextpad=0.1,columnspacing=1.0)
ax=axs[1]
for col,lab,cc,ls in [('AAP with PCT','AAP con PCT',BL,'-'),('AAP with CRP','AAP con PCR',GR,'-'),('PECARN','PECARN',GY,'--')]:
    ax.plot(g,c[col]*100,color=cc,lw=3,ls=ls,label=lab)
ax.axvline(0.86,color=DK,lw=1.3,ls=':'); ax.text(0.04,18,'Umbral de\nColombia\n(0,86 PIB):\n85 % con PCT',fontsize=16,va='bottom')
for tx,ty,lb,cl in [(0.35,96,'AAP con PCT',BL),(2.0,10,'AAP con PCR',GR),(1.85,28,'PECARN',GY)]: ax.text(tx,ty,lb,fontsize=17,color=cl,fontweight='bold')
ax.set_xlim(0,3); ax.set_ylim(0,105); ax.set_xlabel('Disposición a pagar (veces el PIB)'); ax.set_ylabel('Probabilidad de ser\ncosto-efectiva (%)'); ax.set_xticks([0,1,2,3]); ax.set_xticklabels(['0','1','2','3']); ax.set_title('Con el caso base',loc='left',fontsize=18)
plt.tight_layout(w_pad=2); plt.savefig(OUT+'R5_especificidad_ceac.png',dpi=200); plt.close()
# ---------- MS3
s=pd.read_csv(M3+'S3_share_by_year.csv'); s=s[s.year<=2024]
fig,ax=plt.subplots(figsize=(8.4,4.4)); ax.bar(s.year,s.n_total_classified_plus_covid,color=BL)
for yv,v in zip(s.year,s.n_total_classified_plus_covid):
    if yv in(2015,2019,2022,2024): ax.text(yv,v+40,es(v),ha='center',fontsize=18)
ax.set_xticks([2015,2019,2022,2024]); ax.yaxis.set_major_formatter(FuncFormatter(lambda x,p:es(x))); ax.set_ylabel('Recuentos de PCT\n(no depurados por persona)'); ax.set_ylim(0,2500)
plt.tight_layout(); plt.savefig(OUT+'M3_F1_serie_anual.png',dpi=200); plt.close()
tt=pd.read_csv(M3+'S16_table1_by_group_plausibility.csv'); tt=tt[tt.group!='COVID-19'].iloc[::-1]
nm={'Pneumonia':'Neumonía','Bronchiolitis/lower ARI':'Bronquiolitis / IRA baja','UTI':'Infección urinaria','Sepsis':'Sepsis','Meningitis/CNS':'Meningitis / SNC','Osteomyelitis':'Osteomielitis','Septic arthritis':'Artritis séptica'}
fig,ax=plt.subplots(figsize=(8.4,4.4)); ax.barh([nm[g] for g in tt.group],tt.pct_total,color=[OR if g.startswith('Bronch') else BL for g in tt.group])
for i,v in enumerate(tt.pct_total): ax.text(v+0.6,i,es(v,1)+' %',va='center',fontsize=18)
ax.set_xlim(0,52); ax.set_xlabel('% de los recuentos, 2015-2025'); ax.tick_params(axis='y',length=0)
plt.tight_layout(); plt.savefig(OUT+'M3_F2_uso_por_diagnostico.png',dpi=200); plt.close()

# ---------- MS3 ratio de recuentos baja vs alta evidencia
d4=pd.read_csv(M3+'S4_rate_ratio_by_year_and_period.csv'); m=d4[(d4.numerator_def=='main J20-J22')&d4.period.str.fullmatch(r'\d{4}')].copy(); m['y']=m.period.astype(int); m['r']=m.n_low/m.n_high
fig,ax=plt.subplots(figsize=(8.4,4.4)); ax.bar(m.y,m.r,color=[OR if y>=2022 else LG for y in m.y],width=0.7)
for y,v in zip(m.y,m.r): ax.text(y,v+0.08,es(v,1),ha='center',fontsize=17)
ax.axhline(1,color=DK,lw=1.3,ls=':'); pass
ax.set_xticks([2015,2017,2019,2021,2023]); ax.set_ylim(0,4.9); ax.set_ylabel('Recuentos en bronquiolitis\npor cada uno en diagnósticos\nde alta plausibilidad',fontsize=16); ax.set_yticks([0,1,2,3,4]); ax.set_yticklabels(['0','1','2','3','4'])
plt.tight_layout(); plt.savefig(OUT+'M3_F3_razon_recuentos.png',dpi=200); plt.close()
m.to_csv('/tmp/v/ratio_counts.csv',index=False)
# ---------- MS2 costo-efectividad
fig,axs=plt.subplots(1,2,figsize=(12.3,4.7),gridspec_kw={'width_ratios':[1.25,1]})
ax=axs[0]
S={'AAP con PCT':(2.4,554),'Step-by-Step':(2.1,582),'Rochester':(4.6,584),'PECARN':(1.4,590),'AAP con PCR':(1.0,609)}
fr=['AAP con PCT','PECARN','AAP con PCR']; ax.plot([S[k][0] for k in fr],[S[k][1] for k in fr],color=BL,lw=2,ls='--',zorder=1)
for k,(x_,y_) in S.items():
    c_=GR if k=='AAP con PCT' else (BL if k in fr else GY); ax.scatter(x_,y_,s=240 if k=='AAP con PCT' else 150,color=c_,marker='o' if k in fr else 'X',zorder=3)
offs={'AAP con PCT':(14,-8,'left'),'Step-by-Step':(14,-6,'left'),'Rochester':(0,-30,'center'),'PECARN':(-12,6,'right'),'AAP con PCR':(14,2,'left')}
for k,(x_,y_) in S.items():
    dx,dy,ha=offs[k]; ax.annotate(k,(x_,y_),xytext=(dx,dy),textcoords='offset points',fontsize=18,ha=ha,color=GR if k=='AAP con PCT' else DK,fontweight='bold' if k=='AAP con PCT' else 'normal')
ax.text(0.60,0.98,'Tratar a todos:\nUSD 889, 0 IBI\nsin detectar\n(fuera del eje)',transform=ax.transAxes,fontsize=16,va='top',color=DK)
ax.set_xlim(0.0,5.4); ax.set_ylim(540,632); ax.set_xlabel('IBI sin detectar por 1.000 lactantes'); ax.set_ylabel('Costo por lactante (USD)'); ax.set_title('Menor costo, más IBI sin detectar',loc='left',fontsize=18)
ax=axs[1]; labs=['PECARN frente a\nAAP con PCT','AAP con PCR frente\na PECARN','Tratar a todos frente\na AAP con PCR']; vals=[91951/8654,118700/8654,828891/8654]
ax.barh([2,1,0],vals,color=OR,height=0.55); ax.axvline(1,color=DK,lw=2)
for y_,v in zip([2,1,0],vals): ax.text(v+2,y_,es(v,1)+' veces',va='center',fontsize=18)
ax.text(4,2.62,'umbral = 1',fontsize=16,color=DK,va='bottom'); ax.set_yticks([2,1,0]); ax.set_yticklabels(labs,fontsize=17); ax.tick_params(axis='y',length=0); ax.spines['left'].set_visible(False)
ax.set_xlim(0,135); ax.set_ylim(-0.5,2.95); ax.set_xlabel('Costo por AVAC, en veces el umbral\n(USD 8.654)'); ax.set_title('Costo de ganar sensibilidad',loc='left',fontsize=18)
plt.tight_layout(w_pad=2); plt.savefig(OUT+'M2_F1_costo_efectividad.png',dpi=200); plt.close()
# ---------- MS4 frente a tratar a todos (3 paneles)
d=pd.read_csv(BIA+'bia_TratarATodos_menos_alternativa.csv'); d['h']=d.horizonte_anios.astype(str)
base=d[(d.h=='3')&(d.adopcion=='media')&(d.escenario_mortalidad.str.startswith('MS2'))]
cc=base[(base.especificidad.str.startswith('combinadas'))&(base.rol=='CENTRAL')].set_index('alternativa')
order=['AAP+PCT','AAP+PCR','PECARN','Step-by-Step','Rochester']; lab={'AAP+PCT':'AAP con PCT','AAP+PCR':'AAP con PCR','PECARN':'PECARN','Step-by-Step':'Step-by-Step','Rochester':'Rochester'}
yy=np.arange(5)[::-1]; T_='TratarATodos_menos_alternativa'
fig,axs=plt.subplots(1,3,figsize=(12.3,4.0),sharey=True)
specs=[('Gasto menor\n(millones de COP)','costo_cop_'+T_,1e6,1,BL,0,(0,3500),'costo_cop_'+T_+'_IC95_PSA_p2_5','costo_cop_'+T_+'_IC95_PSA_p97_5'),
 ('Hospitalizaciones\nevitadas','hospitalizaciones_'+T_,1,1,BL,0,(0,820),'hospitalizaciones_'+T_+'_IC95_PSA_p2_5','hospitalizaciones_'+T_+'_IC95_PSA_p97_5'),
 ('Falsos negativos\nadicionales','falsos_negativos_'+T_,1,-1,OR,1,(0,11),'falsos_negativos_'+T_+'_IC95_PSA_p97_5','falsos_negativos_'+T_+'_IC95_PSA_p2_5')]
tab=[]
for ax,(tl,col,dv,sg,colr,dec,xl,lo,hi) in zip(axs,specs):
    for y,a in zip(yy,order):
        v=sg*cc.loc[a,col]/dv; l_=(sg*cc.loc[a,lo]/dv) if sg>0 else -cc.loc[a,lo]/dv; h_=(sg*cc.loc[a,hi]/dv) if sg>0 else -cc.loc[a,hi]/dv
        if sg<0: l_,h_=-cc.loc[a,hi]/dv*-1*-1,0
        ax.barh(y,v,color=colr,height=0.6,alpha=0.92)
        if col.startswith('falsos'): l_=-cc.loc[a,'falsos_negativos_'+T_+'_IC95_PSA_p97_5']; h_=-cc.loc[a,'falsos_negativos_'+T_+'_IC95_PSA_p2_5']
        ax.plot([l_,h_],[y,y],color=DK,lw=1.8); ax.text(h_+0.025*xl[1],y,es(v,dec),va='center',fontsize=18)
        tab.append((tl.replace('\n',' '),a,v,l_,h_))
    ax.set_xlim(*xl); ax.set_title(tl,loc='left',fontsize=18); ax.spines['left'].set_visible(False); ax.tick_params(axis='y',length=0)
    ax.set_xticks([0,1000,2000,3000] if xl[1]>1000 else ([0,400,800] if xl[1]>100 else [0,5,10])); ax.set_xticklabels([es(t_) for t_ in ([0,1000,2000,3000] if xl[1]>1000 else ([0,400,800] if xl[1]>100 else [0,5,10]))])
axs[0].set_yticks(yy); axs[0].set_yticklabels([lab[a] for a in order])
plt.tight_layout(w_pad=0.8); plt.savefig(OUT+'M4_F1_vs_tratar_a_todos.png',dpi=200); plt.close()
pd.DataFrame(tab,columns=['panel','alt','valor','p2_5','p97_5']).to_csv('/tmp/v/ms4_vsTaT.csv',index=False)
# F2 exactitud
sets=[('combinadas (MS2)','Cohortes combinadas\n(caso base)'),('REVISE II 29-60 d','REVISE II\n(mismos lactantes)'),('cohortes individuales (Velasco / Montreal)','Cohortes individuales\n(escenario)†')]
def gv(sp,al,col): return base[(base.especificidad==sp)&(base.alternativa==al)][col].iloc[0]
fig,axs=plt.subplots(1,3,figsize=(12.3,4.4),sharey=True); yv=np.array([2.0,1.0,0.0]); h=0.34
mets=[('Gasto menor\n(millones de COP)','costo_cop_'+T_,1e6,1,0,(0,2000)),('Hospitalizaciones\nevitadas','hospitalizaciones_'+T_,1,1,0,(0,900)),('Falsos negativos\nadicionales','falsos_negativos_'+T_,1,-1,1,(0,4.9))]
for ax,(tl,col,dv,sg,dec,xl) in zip(axs,mets):
    for off,al,cl in [(h/2+0.02,'AAP+PCT',BL),(-h/2-0.02,'AAP+PCR',GR)]:
        vals=[sg*gv(s_,al,col)/dv for s_,_ in sets]
        ax.barh(yv+off,vals,height=h,color=cl,label='AAP con PCT' if al=='AAP+PCT' else 'AAP con PCR')
        for yi,v in zip(yv+off,vals): ax.text(v+0.02*xl[1],yi,es(v,dec),va='center',fontsize=18)
    ax.set_xlim(*xl); ax.set_title(tl,loc='left',fontsize=18); ax.set_xticks([]); ax.spines['bottom'].set_visible(False); ax.spines['left'].set_visible(False); ax.tick_params(axis='y',length=0)
axs[0].set_yticks(yv); axs[0].set_yticklabels([n for _,n in sets],fontsize=17)
h_,l_=axs[0].get_legend_handles_labels(); fig.legend(h_,l_,frameon=False,fontsize=18,ncol=2,loc='lower center')
plt.tight_layout(w_pad=1.0,rect=(0,0.08,1,1)); plt.savefig(OUT+'M4_F2_sensibilidad_exactitud.png',dpi=200); plt.close()
# ---------- Rochester como comparador
r=pd.read_csv(BIA+'ref_Rochester/bia_Rochester_menos_alternativa.csv')
r=r[(r.especificidad.str.startswith('combinadas'))&(r.rol=='CENTRAL')&(r.escenario_mortalidad.str.startswith('MS2'))&(r.escenario=='adopcion del protocolo (media), 3 anios acumulado')].set_index('alternativa')
alts=['AAP+PCT','PECARN','Step-by-Step']; yy3=[2,1,0]; Rn='Rochester_menos_alternativa'
fig,axs=plt.subplots(1,3,figsize=(12.3,3.9),sharey=True)
sp=[('Gasto menor\n(millones de COP)','costo_cop_'+Rn,1e6,'costo_cop_'+Rn,BL,0,(-250,700),[0,300,600]),
    ('Hospitalizaciones\nevitadas','hospitalizaciones_'+Rn,1,'hospitalizaciones_'+Rn,BL,0,(0,220),[0,100,200]),
    ('Falsos negativos adicionales\n(negativo = menos)','falsos_negativos_'+Rn,-1,'falsos_negativos_'+Rn,OR,1,(-8.5,3.2),[-6,-3,0])]
tab=[]
for ax,(tl,col,dv,ic,colr,dec,xl,tk) in zip(axs,sp):
    for y,a in zip(yy3,alts):
        v=r.loc[a,col]/abs(dv)*(1 if dv>0 else -1); lo_=r.loc[a,'IC95_PSA_'+ic+'_p2_5']/abs(dv)*(1 if dv>0 else -1); hi_=r.loc[a,'IC95_PSA_'+ic+'_p97_5']/abs(dv)*(1 if dv>0 else -1); lo_,hi_=min(lo_,hi_),max(lo_,hi_)
        ax.barh(y,v,color=colr,height=0.55,alpha=0.92); ax.plot([lo_,hi_],[y,y],color=DK,lw=1.8)
        ax.text(max(hi_,v,0)+0.03*(xl[1]-xl[0]),y,es(v,dec),va='center',fontsize=18); tab.append((tl.replace('\n',' '),a,v,lo_,hi_))
    ax.axvline(0,color=DK,lw=1); ax.set_xlim(*xl); ax.set_xticks(tk); ax.set_xticklabels([es(t_) for t_ in tk]); ax.set_title(tl,loc='left',fontsize=17); ax.spines['left'].set_visible(False); ax.tick_params(axis='y',length=0)
axs[0].set_yticks(yy3); axs[0].set_yticklabels(['AAP con PCT','PECARN','Step-by-Step'])
plt.tight_layout(w_pad=0.8); plt.savefig(OUT+'M4_F4_vs_Rochester.png',dpi=200); plt.close()
pd.DataFrame(tab,columns=['panel','alt','valor','p2_5','p97_5']).to_csv('/tmp/v/ms4_vsRoch.csv',index=False)

# ================= v6 =================
# M3: proporciones por diagnostico + razon de recuentos por periodo
fig,axs=plt.subplots(1,2,figsize=(12.3,4.3),gridspec_kw={'width_ratios':[1.3,1]})
ax=axs[0]; tt=pd.read_csv(M3+'S16_table1_by_group_plausibility.csv'); tt=tt[tt.group!='COVID-19'].iloc[::-1]
nm={'Pneumonia':'Neumonía','Bronchiolitis/lower ARI':'Bronquiolitis / IRA baja','UTI':'Infección urinaria','Sepsis':'Sepsis','Meningitis/CNS':'Meningitis / SNC','Osteomyelitis':'Osteomielitis','Septic arthritis':'Artritis séptica'}
ax.barh([nm[g] for g in tt.group],tt.pct_total,color=[OR if g.startswith('Bronch') else BL for g in tt.group])
for i,v in enumerate(tt.pct_total): ax.text(v+0.8,i,es(v,1)+' %',va='center',fontsize=18)
ax.set_xlim(0,56); ax.set_xlabel('% de los recuentos, 2015-2025'); ax.tick_params(axis='y',length=0); ax.set_title('Distribución por diagnóstico',loc='left',fontsize=18)
ax=axs[1]; vals=[199/210,1691/469]; ax.bar([0,1],vals,color=[LG,OR],width=0.6)
for x_,v,t_ in zip([0,1],vals,['199 / 210','1.691 / 469']): ax.text(x_,v+0.12,es(v,1),ha='center',fontsize=20,fontweight='bold'); ax.text(x_,0.12,t_,ha='center',fontsize=16,color='white' if x_ else DK)
ax.axhline(1,color=DK,lw=1.2,ls=':'); ax.set_xticks([0,1]); ax.set_xticklabels(['2015-2021','2022-2024']); ax.set_ylim(0,4.6); ax.set_yticks([0,1,2,3,4]); ax.set_ylabel('Bronquiolitis / IRA baja\npor cada recuento en graves',fontsize=17)
ax.set_title('Razón de recuentos',loc='left',fontsize=18)
plt.tight_layout(w_pad=2); plt.savefig(OUT+'M3_F4_bronq_razon.png',dpi=200); plt.close()
# MS3b difusion por enfermedad
dis=['Sepsis','Meningitis','Osteomielitis','Neumonía','Infección urinaria']; rate=[164,88,19,8.6,1.6]; gr=[34.1,55.6,69.3,65.4,87.5]
fig,axs=plt.subplots(1,2,figsize=(12.3,3.7),sharey=True); yv=np.arange(5)[::-1]
axs[0].barh(yv,rate,color=BL,height=0.6); [axs[0].text(v+3,y_,es(v,1 if v<10 else 0),va='center',fontsize=18) for y_,v in zip(yv,rate)]
axs[0].set_xlim(0,200); axs[0].set_title('Pruebas por 1.000 atendidos, 2024',loc='left',fontsize=18); axs[0].set_yticks(yv); axs[0].set_yticklabels(dis)
axs[1].barh(yv,gr,color=OR,height=0.6); [axs[1].text(v+2,y_,es(v,1)+' %',va='center',fontsize=18) for y_,v in zip(yv,gr)]
axs[1].set_xlim(0,115); axs[1].set_title('Crecimiento anual ajustado (%)',loc='left',fontsize=18)
for a_ in axs: a_.tick_params(axis='y',length=0); a_.spines['left'].set_visible(False)
plt.tight_layout(w_pad=1.5); plt.savefig(OUT+'M3_F5_difusion.png',dpi=200); plt.close()
# MS2 costo vs IBI (un panel)
fig,ax=plt.subplots(figsize=(6.4,4.5))
S={'AAP con PCT':(2.4,554),'Step-by-Step':(2.1,582),'Rochester':(4.6,584),'PECARN':(1.4,590),'AAP con PCR':(1.0,609)}
fr=['AAP con PCT','PECARN','AAP con PCR']; ax.plot([S[k][0] for k in fr],[S[k][1] for k in fr],color=BL,lw=2,ls='--',zorder=1)
for k,(x_,y_) in S.items(): ax.scatter(x_,y_,s=240 if k=='AAP con PCT' else 150,color=GR if k=='AAP con PCT' else (BL if k in fr else GY),marker='o' if k in fr else 'X',zorder=3)
offs={'AAP con PCT':(12,-8,'left'),'Step-by-Step':(10,-24,'left'),'Rochester':(0,12,'center'),'PECARN':(-10,-24,'right'),'AAP con PCR':(12,2,'left')}
for k,(x_,y_) in S.items():
    dx,dy,ha=offs[k]; ax.annotate(k,(x_,y_),xytext=(dx,dy),textcoords='offset points',fontsize=18,ha=ha,color=GR if k=='AAP con PCT' else DK,fontweight='bold' if k=='AAP con PCT' else 'normal')
ax.text(0.97,0.98,'Tratar a todos:\nUSD 889, 0 IBI\n(fuera del eje)',transform=ax.transAxes,fontsize=17,va='top',ha='right',color=DK)
ax.set_xlim(0,5.5); ax.set_ylim(540,632); ax.set_xlabel('IBI sin detectar por 1.000'); ax.set_ylabel('Costo por lactante (USD)')
plt.tight_layout(); plt.savefig(OUT+'M2_F2_costo_ibi.png',dpi=200); plt.close()
# MS4 vs tratar a todos, valores en columna
def panels(fname,figsize,rows,specs,labs,order,xt):
    fig,axs=plt.subplots(1,3,figsize=figsize,sharey=True); yy_=np.arange(len(order))[::-1]; out=[]
    for ax,(tl,vf,lof,hif,colr,dec,xl,tk) in zip(axs,specs):
        for y,a in zip(yy_,order):
            v,lo,hi=vf(a),lof(a),hif(a); ax.barh(y,v,color=colr,height=0.6,alpha=0.92); ax.plot([lo,hi],[y,y],color=DK,lw=1.8)
            ax.text(xl[1],y,es(v,dec),va='center',ha='right',fontsize=18,fontweight='bold'); out.append((tl.replace('\n',' '),a,v,lo,hi))
        ax.axvline(0,color=DK,lw=1); ax.set_xlim(*xl); ax.set_xticks(tk); ax.set_xticklabels([es(t_) for t_ in tk]); ax.set_title(tl,loc='left',fontsize=17); ax.spines['left'].set_visible(False); ax.tick_params(axis='y',length=0)
    axs[0].set_yticks(yy_); axs[0].set_yticklabels([labs[a] for a in order]); plt.tight_layout(w_pad=0.8); plt.savefig(OUT+fname,dpi=200); plt.close(); return out
lab={'AAP+PCT':'AAP con PCT','AAP+PCR':'AAP con PCR','PECARN':'PECARN','Step-by-Step':'Step-by-Step','Rochester':'Rochester'}
T_='TratarATodos_menos_alternativa'; g=lambda a,c: cc.loc[a,c]
o5=['AAP+PCT','AAP+PCR','PECARN','Step-by-Step','Rochester']
sp=[('Gasto menor\n(millones de COP)',lambda a:g(a,'costo_cop_'+T_)/1e6,lambda a:g(a,'costo_cop_'+T_+'_IC95_PSA_p2_5')/1e6,lambda a:g(a,'costo_cop_'+T_+'_IC95_PSA_p97_5')/1e6,BL,0,(0,3700),[0,1000,2000]),
 ('Hospitalizaciones\nevitadas',lambda a:g(a,'hospitalizaciones_'+T_),lambda a:g(a,'hospitalizaciones_'+T_+'_IC95_PSA_p2_5'),lambda a:g(a,'hospitalizaciones_'+T_+'_IC95_PSA_p97_5'),BL,0,(0,900),[0,400,800]),
 ('Falsos negativos\nadicionales',lambda a:-g(a,'falsos_negativos_'+T_),lambda a:-g(a,'falsos_negativos_'+T_+'_IC95_PSA_p97_5'),lambda a:-g(a,'falsos_negativos_'+T_+'_IC95_PSA_p2_5'),OR,1,(0,12.5),[0,5,10])]
o=panels('M4_F5_vs_TaT.png',(12.3,3.9),None,sp,lab,o5,None); pd.DataFrame(o,columns=['panel','alt','valor','p2_5','p97_5']).to_csv('/home/claude/pct-program/deck/v6/code/datos_ms4_vs_tratar_a_todos.csv',index=False)
# Rochester con 4 alternativas
Rn='Rochester_menos_alternativa'; g=lambda a,c: r.loc[a,c]
def ic(a,c,k): return r.loc[a,'IC95_PSA_'+c+'_'+k]
o4=['AAP+PCT','AAP+PCR','PECARN','Step-by-Step']
sp=[('Gasto menor, millones COP\n(negativo = gasta más)',lambda a:g(a,'costo_cop_'+Rn)/1e6,lambda a:ic(a,'costo_cop_'+Rn,'p2_5')/1e6,lambda a:ic(a,'costo_cop_'+Rn,'p97_5')/1e6,BL,0,(-260,780),[-200,0,300]),
 ('Hospitalizaciones evitadas\n(negativo = más)',lambda a:g(a,'hospitalizaciones_'+Rn),lambda a:ic(a,'hospitalizaciones_'+Rn,'p2_5'),lambda a:ic(a,'hospitalizaciones_'+Rn,'p97_5'),BL,0,(-60,260),[0,100,200]),
 ('Falsos negativos evitados\n(menos que Rochester)',lambda a:g(a,'falsos_negativos_'+Rn),lambda a:ic(a,'falsos_negativos_'+Rn,'p2_5'),lambda a:ic(a,'falsos_negativos_'+Rn,'p97_5'),OR,1,(-1,11.5),[0,5,10])]
o=panels('M4_F6_vs_Rochester.png',(12.3,3.9),None,sp,lab,o4,None); pd.DataFrame(o,columns=['panel','alt','valor','p2_5','p97_5']).to_csv('/home/claude/pct-program/deck/v6/code/datos_ms4_vs_Rochester.csv',index=False)
print([ (x[1],round(x[2],2)) for x in o])
print('ok6')
