from fbstyle import *
from matplotlib.patches import Rectangle
f=fig(); ax=f.add_axes([0,0,1,1]); ax.set_xlim(0,13.33); ax.set_ylim(0,7.5); ax.axis('off')
cols=[0.3,3.2,6.2]; 
ax.add_patch(Rectangle((0.3,5.9),12.7,0.7,color=BLUE))
for x,t in zip([0.4,3.3,7.4],['Modelo','Diseño','Resultado principal']): ax.text(x,6.25,t,color='white',fontsize=20,fontweight='bold',va='center')
rows=[('Biomédica\n2016',BLUE,'Árbol de decisión\n10 000 niños hipotéticos\n4 estrategias',
 'Más costo-efectiva: Rochester + PCR,\nUSD 784 por caso correctamente\ndiagnosticado. Rochester + PCT: 839;\nobservación: 1 116; Rochester: 1 193.\nCon IBG ≤ 14%: preferida la observación.'),
 ('BMC Pediatr\n2022',ORANGE,'Simulación Monte Carlo\n10 000 pacientes\nTercer pagador, Colombia',
 'Detección correcta: PCT 79%, PCR 75%,\nRochester 68%.\nCosto por paciente: PCT USD 645,\nPCR 653, Rochester 804.\nPCT domina.')]
y=5.8
for n,c,d,r in rows:
    ax.add_patch(Rectangle((0.3,y-2.45),0.12,2.3,color=c))
    ax.text(0.6,y-1.3,n,fontsize=20,fontweight='bold',color=c,va='center')
    ax.text(3.3,y-1.3,d,fontsize=18,va='center'); ax.text(7.4,y-1.3,r,fontsize=18,va='center')
    ax.plot([0.3,13.0],[y-2.6,y-2.6],color=LG,lw=1.5); y-=2.7
ax.text(0.3,0.25,'Datos propios publicados. Ambos usan "casos correctamente diagnosticados", no años de vida.',fontsize=18,color=GREY)
f.savefig(OUT+'F13_modelos_previos.png')
