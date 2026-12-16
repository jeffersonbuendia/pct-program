import pandas as pd, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from matplotlib.colors import ListedColormap
OUT='/home/claude/pct-program/deck/v4/figuras/'; BIA='/home/claude/pct-program/ms4/outputs/bia/'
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
T(0.90,'25 con infección invasiva (IBI)',20,OR,'bold'); T(0.82,'24 detectadas, 1 se escapa (aro)')
T(0.74,'Sensibilidad 95,2 %: de los enfermos,',18,DK,'bold'); T(0.68,'cuántos detecto')
T(0.56,'406 sanos en bajo riesgo',20,GR,'bold'); T(0.48,'Especificidad 41,6 %: de los sanos,',18,DK,'bold'); T(0.42,'cuántos descarto')
T(0.30,'569 sanos en alto riesgo',20,BL,'bold'); T(0.22,'(falsos positivos)')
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
    ax.text(0.01,y+0.2,f"{l}: OR {es(v,2 if v<1 else 1)} ({es(lo,2 if lo<1 else 1)}-{es(hi,2 if hi<1 else 1)})",ha='left',fontsize=18,va='bottom',transform=ax.get_yaxis_transform())
ax.set_xscale('log'); ax.axvline(1,color=DK,lw=1.2); ax.set_xlim(0.03,120); ax.set_ylim(-0.5,1.9); ax.set_yticks([]); ax.set_xticks([0.1,1,10]); ax.set_xticklabels(['0,1','1','10']); ax.set_xlabel('OR (escala logarítmica)'); ax.spines['left'].set_visible(False)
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
# ---------- R5 CEAC y mapa
c=pd.read_csv(M2+'fig3_ceac.csv'); g=c.iloc[:,0]/10063.0
d=pd.read_csv(M2+'fig2_two_way_optimal_index.csv',index_col=0)
fig,axs=plt.subplots(1,2,figsize=(12.3,4.9),gridspec_kw={'width_ratios':[1,1.05]})
ax=axs[0]; cm=ListedColormap(['#9BB5CB','#D8DDE2',BL,'#E8B98F'])  # 0 SbS,1 PECARN,2 PCT,3 PCR
X=np.array([float(k) for k in d.columns])*100; Y=d.index.values*100
ax.pcolormesh(X,Y,d.values,cmap=cm,vmin=0,vmax=3,shading='nearest')
ax.text(52,61,'AAP con PCR óptima',fontsize=15,color=DK,ha='center'); ax.text(66,53,'AAP con PCT\nóptima',fontsize=15,color='white',ha='center'); ax.text(41,34,'Step-by-Step',fontsize=14,color=DK,ha='center')
for (px,py,lab,dx,dy) in [(55.2,43.6,'Base',1.5,1.0),(63.4,36.7,'REVISE II',-9.5,-1.5),(46.7,50.7,'Individuales',-7,2.5)]:
    ax.scatter(px,py,s=110,color='white',edgecolor=DK,linewidths=2,zorder=4); ax.text(px+dx,py+dy,lab,fontsize=15,color=DK,zorder=5,bbox=dict(fc='white',ec='none',alpha=0.8,pad=1))
ax.set_xlabel('Especificidad AAP con PCT (%)'); ax.set_ylabel('Especificidad AAP con PCR (%)'); ax.set_title('Estrategia óptima',loc='left',fontsize=18)
ax=axs[1]
for col,lab,cc,ls in [('AAP with PCT','AAP con PCT',BL,'-'),('AAP with CRP','AAP con PCR',GR,'-'),('PECARN','PECARN',GY,'--')]:
    ax.plot(g,c[col]*100,color=cc,lw=3,ls=ls,label=lab)
ax.axvline(0.86,color=DK,lw=1.3,ls=':'); ax.text(1.1,30,'Umbral de Colombia\n(0,86 PIB): 85 % con PCT',fontsize=16,va='bottom')
ax.set_xlim(0,3); ax.set_ylim(0,100); ax.set_xlabel('Disposición a pagar (veces el PIB per cápita)'); ax.set_ylabel('Probabilidad de ser\ncosto-efectiva (%)'); ax.legend(frameon=False,fontsize=16,loc='upper right'); ax.set_xticks([0,1,2,3]); ax.set_xticklabels(['0','1','2','3']); ax.set_title('Curva de aceptabilidad',loc='left',fontsize=18)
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
# ---------- MS4
d=pd.read_csv(BIA+'bia_TratarATodos_menos_alternativa.csv'); d['h']=d.horizonte_anios.astype(str)
base=d[(d.h=='3')&(d.adopcion=='media')&(d.escenario_mortalidad.str.startswith('MS2'))]
rec=d[(d.h=='3')&(d.adopcion=='media')&(d.escenario_mortalidad.str.startswith('recal'))&(d.especificidad.str.startswith('combinadas'))].set_index('alternativa')
cc=base[(base.especificidad.str.startswith('combinadas'))&(base.rol=='CENTRAL')].set_index('alternativa')
order=['AAP+PCT','AAP+PCR','PECARN','Step-by-Step','Rochester']; lab={'AAP+PCT':'AAP con PCT','AAP+PCR':'AAP con PCR','PECARN':'PECARN','Step-by-Step':'Step-by-Step','Rochester':'Rochester'}
yy=np.arange(5)[::-1]
fig,axs=plt.subplots(1,4,figsize=(12.3,4.0),sharey=True)
pc='costo_cop_TratarATodos_menos_alternativa'; 
specs=[('Gasto menor\n(millones de COP)',lambda a:cc.loc[a,pc]/1e6,lambda a:cc.loc[a,pc+'_IC95_PSA_p2_5']/1e6,lambda a:cc.loc[a,pc+'_IC95_PSA_p97_5']/1e6,BL,0,(0,3300),[0,1000,2000]),
 ('Hospitalizaciones\nevitadas',lambda a:cc.loc[a,'hospitalizaciones_TratarATodos_menos_alternativa'],None,None,BL,0,(0,900),[0,400,800]),
 ('IBI no detectadas\nadicionales',lambda a:-cc.loc[a,'falsos_negativos_TratarATodos_menos_alternativa'],lambda a:-cc.loc[a,'falsos_negativos_TratarATodos_menos_alternativa_IC95_PSA_p97_5'],lambda a:-cc.loc[a,'falsos_negativos_TratarATodos_menos_alternativa_IC95_PSA_p2_5'],OR,1,(0,12),[0,5,10]),
 ('Muertes (mediana);\nrombo: recalibrada',lambda a:-cc.loc[a,'muertes_tardio_TratarATodos_menos_alternativa_PSA_mediana'],lambda a:-cc.loc[a,'muertes_tardio_TratarATodos_menos_alternativa_IC95_PSA_p97_5'],lambda a:-cc.loc[a,'muertes_tardio_TratarATodos_menos_alternativa_IC95_PSA_p2_5'],OR,2,(0,0.9),[0,0.4,0.8])]
for ax,(tl,f,lo,hi,col,dec,xl,tk) in zip(axs,specs):
    for y,a in zip(yy,order):
        ax.barh(y,f(a),color=col,height=0.6,alpha=0.9)
        if lo: ax.plot([lo(a),hi(a)],[y,y],color=DK,lw=1.8)
        xt=(hi(a) if hi else f(a))+0.03*xl[1]; ax.text(xt,y,es(f(a),dec),va='center',fontsize=18)
    ax.set_xlim(*xl); ax.set_xticks(tk if dec!=0 or xl[1]<1000 else [0,2000]); ax.set_xticklabels([es(v,1 if dec==2 else 0) for v in (tk if dec!=0 or xl[1]<1000 else [0,2000])]); ax.set_title(tl,loc='left',fontsize=18); ax.spines['left'].set_visible(False); ax.tick_params(axis='y',length=0)
axs[3].scatter([-rec.loc[a,'muertes_tardio_TratarATodos_menos_alternativa_PSA_mediana'] for a in order],yy,marker='D',s=60,color='white',edgecolor=DK,linewidths=2,zorder=4)
axs[0].set_yticks(yy); axs[0].set_yticklabels([lab[a] for a in order])
plt.tight_layout(w_pad=0.8); plt.savefig(OUT+'M4_F1_consecuencias_3anios.png',dpi=200); plt.close()
# F2 exactitud, barras horizontales
sets=[('combinadas (MS2)','Cohortes combinadas\n(caso base)'),('REVISE II 29-60 d','REVISE II\n(mismos lactantes)'),('cohortes individuales (Velasco / Montreal)','Cohortes individuales\n(escenario)†')]
def gv(sp,al,col): return base[(base.especificidad==sp)&(base.alternativa==al)][col].iloc[0]
fig,axs=plt.subplots(1,3,figsize=(12.3,4.4),sharey=True); yv=np.array([2.0,1.0,0.0]); h=0.34
mets=[('Gasto menor\n(millones de COP)','costo_cop_TratarATodos_menos_alternativa',1e6,1,0,(0,2000)),('Hospitalizaciones\nevitadas','hospitalizaciones_TratarATodos_menos_alternativa',1,1,0,(0,900)),('IBI no detectadas\nadicionales','falsos_negativos_TratarATodos_menos_alternativa',1,-1,1,(0,4.6))]
for ax,(tl,col,dv,sg,dec,xl) in zip(axs,mets):
    for off,al,cl in [(h/2+0.02,'AAP+PCT',BL),(-h/2-0.02,'AAP+PCR',GR)]:
        vals=[sg*gv(s_,al,col)/dv for s_,_ in sets]
        ax.barh(yv+off,vals,height=h,color=cl,label='AAP con PCT' if al=='AAP+PCT' else 'AAP con PCR')
        for yi,v in zip(yv+off,vals): ax.text(v+0.02*xl[1],yi,es(v,dec),va='center',fontsize=18)
    ax.set_xlim(*xl); ax.set_title(tl,loc='left',fontsize=18); ax.set_xticks([]); ax.spines['bottom'].set_visible(False); ax.spines['left'].set_visible(False); ax.tick_params(axis='y',length=0)
axs[0].set_yticks(yv); axs[0].set_yticklabels([n for _,n in sets],fontsize=17)
h_,l_=axs[0].get_legend_handles_labels(); fig.legend(h_,l_,frameon=False,fontsize=18,ncol=2,loc='lower center')
plt.tight_layout(w_pad=1.0,rect=(0,0.08,1,1)); plt.savefig(OUT+'M4_F2_sensibilidad_exactitud.png',dpi=200); plt.close()
# F3 frontera (un panel)
f=pd.read_csv(BIA+'umbral_frontera_costo_muertes.csv'); f=f[(f.especificidad=='combinadas (MS2)')&(f.escenario_mortalidad.str.startswith('MS2'))].copy(); f['x']=f.costo_por_1000/1e6
nm2={'Step-by-Step':'Step-by-Step','PECARN':'PECARN','AAP+PCT':'AAP con PCT','AAP+PCR':'AAP con PCR','Rochester':'Rochester','Tratar a todos':'Tratar a todos'}
off={'AAP+PCT':(-4,16,'left'),'PECARN':(14,6,'left'),'AAP+PCR':(10,-28,'left'),'Tratar a todos':(-8,20,'right'),'Step-by-Step':(14,6,'left'),'Rochester':(14,-4,'left')}
fig,ax=plt.subplots(figsize=(8.0,4.5)); fr=f[f.en_frontera].sort_values('x'); ax.plot(fr.x,fr.muertes_tardio_por_1000,color=BL,lw=2)
for _,rw in f.iterrows():
    on=rw.en_frontera; ax.scatter(rw.x,rw.muertes_tardio_por_1000,s=120,color=BL if on else GY,marker='o' if on else 'X',zorder=3)
    dx,dy,ha=off[rw.estrategia]; ax.annotate(nm2[rw.estrategia],(rw.x,rw.muertes_tardio_por_1000),xytext=(dx,dy),textcoords='offset points',ha=ha,fontsize=18)
ax.set_xlabel('Costo por 1.000 lactantes (millones de COP)'); ax.set_ylabel('Muertes por tratamiento tardío\npor 1.000 (cota inferior, bdd = 0)',fontsize=17)
ax.xaxis.set_major_formatter(FuncFormatter(lambda x,p:es(x))); ax.yaxis.set_major_formatter(FuncFormatter(lambda x,p:es(x,2))); ax.set_ylim(-0.004,0.075); ax.set_xlim(1700,3150)
plt.tight_layout(); plt.savefig(OUT+'M4_F3_frontera_costo_muertes.png',dpi=200); plt.close()
print('ok')
