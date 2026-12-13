from fbstyle import *
import pandas as pd, numpy as np
from matplotlib.colors import ListedColormap
d=pd.read_csv('/home/claude/ms/code/ms2_outputs/fig2_two_way_optimal_index.csv',index_col=0)
c=pd.read_csv('/home/claude/ms/code/ms2_outputs/fig3_ceac.csv',index_col=0)
f=fig()
ax=f.add_axes([0.075,0.2,0.4,0.62])
cm={0:GREEN,2:BLUE,3:ORANGE}; code=d.values
rgb=np.array([[matplotlib.colors.to_rgb(cm[v]) for v in r] for r in code])
sx=d.columns.astype(float); sy=d.index.astype(float)
ax.imshow(rgb,origin='lower',aspect='auto',extent=[sx.min()*100-.625,sx.max()*100+.625,sy.min()*100-.7,sy.max()*100+.7])
ax.set_xlabel('Especificidad AAP con PCT (%)'); ax.set_ylabel('Especificidad AAP con PCR (%)')
ax.text(65,33,'AAP con PCT\nes la óptima',color='white',fontsize=18,fontweight='bold',ha='center')
ax.text(45,58,'AAP con PCR\nes la óptima',color='white',fontsize=18,fontweight='bold',ha='center')
ax.text(43,36.5,'Step-by-Step',color='white',fontsize=18,fontweight='bold',ha='center')
f.text(0.075,0.9,'Mapa bidireccional',fontsize=20,fontweight='bold'); 
ax2=f.add_axes([0.58,0.2,0.4,0.62])
w=c.index.values; gdp=34.9e6/3468.37
ax2.plot(w/gdp,c['AAP with PCT']*100,color=BLUE,lw=3.5); ax2.plot(w/gdp,c['AAP with CRP']*100,color=ORANGE,lw=3); ax2.plot(w/gdp,c['PECARN']*100,color=GREY,lw=3)
ax2.text(2.0,76,'AAP con PCT',color=BLUE,fontsize=18,fontweight='bold'); ax2.text(1.9,9,'AAP con PCR',color=ORANGE,fontsize=18,fontweight='bold'); ax2.text(2.0,31,'PECARN',color=GREY,fontsize=18,fontweight='bold')
for x,v in [(1,81),(3,39)]:
    ax2.plot([x],[v],'o',color=BLUE,ms=10); ax2.annotate(f'{v}%',(x,v),xytext=(14,-8) if x==3 else (8,8),textcoords='offset points',fontsize=18,color=BLUE,fontweight='bold')
ax2.set_xlabel('Disposición a pagar (x PIB per cápita)'); ax2.set_ylabel('Probabilidad de ser\ncosto-efectiva (%)'); ax2.set_ylim(0,100); ax2.set_xlim(0,3.5); ax2.set_xticks([0,0.5,1,1.5,2,2.5,3]); ax2.xaxis.set_major_formatter(esf(1))
f.text(0.58,0.9,'Curva de aceptabilidad',fontsize=20,fontweight='bold')
f.text(0.5,0.04,'La conclusión depende de la especificidad',ha='center',fontsize=22,fontweight='bold',color=ORANGE)
f.text(0.5,0.005,'',fontsize=18)
f.savefig(OUT+'F15_especificidad_y_ceac.png')
