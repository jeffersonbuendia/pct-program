import sys,re; sys.path.insert(0,'/home/claude/pct-program/deck/v7/code')
from lib7 import *
import pandas as pd
from pptx.chart.data import CategoryChartData, XyChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION, XL_TICK_LABEL_POSITION, XL_MARKER_STYLE, XL_TICK_MARK
D='/home/claude/pct-program/'
NTOT=26
prs=Presentation(); prs.slide_width=Inches(13.333); prs.slide_height=Inches(7.5)
# ---------- master / layouts
L_COVER=prs.slide_layouts[0]; L_TITLE=prs.slide_layouts[5]
for lay in (L_COVER,L_TITLE):
    for ph in list(lay.placeholders):
        if ph.placeholder_format.type is not None and ph.placeholder_format.idx in (10,11,12): ph._element.getparent().remove(ph._element)
m=prs.slide_master
for ph in list(m.placeholders):
    if ph.placeholder_format.idx in (10,11,12): ph._element.getparent().remove(ph._element)
ts=m._element.find('.//'+qn('p:titleStyle')); l1=ts.find(qn('a:lvl1pPr')); l1.set('algn','l')
d=l1.find(qn('a:defRPr')); d.set('sz','2600'); d.set('b','1')
for ch in list(d): d.remove(ch)
sf=etree.SubElement(d,qn('a:solidFill')); c=etree.SubElement(sf,qn('a:srgbClr')); c.set('val','FFFFFF'); la=etree.SubElement(d,qn('a:latin')); la.set('typeface',FONT)
# decor built on temp slide then moved to layout
tmp=prs.slides.add_slide(L_TITLE)
bar=rect(tmp,0,0,13.333,1.0,fill=BLUE)
fb=rect(tmp,0,7.1,13.333,0.4,fill=FOOT)
c1=rect(tmp,0,7.1,4.2,0.4,fill='1B1B5A'); c2=rect(tmp,4.2,7.1,5.0,0.4,fill=FOOT); c3=rect(tmp,9.2,7.1,4.133,0.4,fill='2E2E8C')
t1=tb(tmp,0.2,7.1,3.9,0.4,'Buendía (UdeA)',13,color='FFFFFF',align='c')
t2=tb(tmp,4.3,7.1,4.8,0.4,'PCT en el lactante febril',13,color='FFFFFF',align='c')
t3=tb(tmp,9.3,7.1,2.9,0.4,'17 de diciembre de 2026',13,color='FFFFFF',align='c')
t4=tb(tmp,12.2,7.1,1.0,0.4,'',13,color='FFFFFF',align='r')
p=t4.text_frame.paragraphs[0]
fld=etree.SubElement(p._p,qn('a:fld')); fld.set('id','{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}'); fld.set('type','slidenum')
rp=etree.SubElement(fld,qn('a:rPr')); rp.set('lang','es-ES'); rp.set('sz','1300'); sfx=etree.SubElement(rp,qn('a:solidFill')); cx=etree.SubElement(sfx,qn('a:srgbClr')); cx.set('val','FFFFFF')
lt=etree.SubElement(rp,qn('a:latin')); lt.set('typeface',FONT)
tt=etree.SubElement(fld,qn('a:t')); tt.text='‹#›'
r=p.add_run(); r.text=f' / {NTOT}'; r.font.size=Pt(13); r.font.name=FONT; r.font.color.rgb=rgb('FFFFFF')
sp=L_TITLE.shapes._spTree
els=[bar,fb,c1,c2,c3,t1,t2,t3,t4]
for i,e in enumerate(els): sp.insert(2+i,e._element)
# remove temp slide
sid=prs.slides._sldIdLst[0]; prs.part.drop_rel(sid.rId); prs.slides._sldIdLst.remove(sid)
# layout title placeholder geometry
lt_=L_TITLE.placeholders[0]; lt_.left,lt_.top,lt_.width,lt_.height=Inches(0.35),Inches(0),Inches(12.65),Inches(1.0)
lt_.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
# cover layout
ct=L_COVER.placeholders[0]; ct.left,ct.top,ct.width,ct.height=Inches(1.9),Inches(1.3),Inches(9.5),Inches(2.2)
cs=L_COVER.placeholders[1]; cs.left,cs.top,cs.width,cs.height=Inches(1.9),Inches(4.0),Inches(9.5),Inches(2.0)

def new(title):
    s=prs.slides.add_slide(L_TITLE); set_title(s,title); return s
# ---------- notes
raw=open(D+'deck/v6/notas_oradora_v6.md',encoding='utf-8').read()
N={int(k):v.strip() for k,v in re.findall(r'^## (\d+)\n(.*?)(?=^## \d+\n|\Z)',raw,flags=re.S|re.M)}
OLD2NEW={1:1,2:2,3:3,4:4,5:5,6:6,7:8,8:9,9:10,10:11,11:12,12:14,13:16,14:17,15:19,16:26,17:21,18:23}
def renum(t):
    def f(mo):
        return mo.group(1)+str(OLD2NEW.get(int(mo.group(2)),mo.group(2)))
    return re.sub(r'(diapositivas? )(\d+)',f,t)
slides_notes={}
def note(sl,txt): sl.notes_slide.notes_text_frame.text=txt
def vnote(k): return renum(N[k])
CONT='Continuación de la diapositiva anterior. '

# ================= 1 portada
s=prs.slides.add_slide(L_COVER)
t=s.shapes.title; t.fill.solid(); t.fill.fore_color.rgb=rgb(BLUE); t.text_frame.text=''
p=t.text_frame.paragraphs[0]; p.alignment=PP_ALIGN.CENTER; r=p.add_run(); r.text='Procalcitonina en el lactante febril sin foco: de la efectividad a la implementación'
r.font.size=Pt(34); r.font.bold=True; r.font.name=FONT; r.font.color.rgb=rgb('FFFFFF'); t.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
st=s.placeholders[1]; tf=st.text_frame; tf.text=''
for i,(tx,sz,b) in enumerate([('Jefferson Buendía, MD, MSc, PhD',22,True),('Universidad de Antioquia',20,False),('Charla, 17 de diciembre de 2026',20,False)]):
    pp=tf.paragraphs[0] if i==0 else tf.add_paragraph(); pp.alignment=PP_ALIGN.CENTER; pp.space_before=Pt(8)
    rr=pp.add_run(); rr.text=tx; rr.font.size=Pt(sz); rr.font.bold=b; rr.font.name=FONT; rr.font.color.rgb=rgb(DARK)
note(s,vnote(1))
# ================= 2 hilo
s=new('El hilo de la charla: de la efectividad a la implementación')
bullets(s,[('**A. Efectividad**',['Desempeño diagnóstico de las reglas con PCT y carga local de infección bacteriana grave']),
 ('**B. Práctica en Colombia**',['Cómo se usa hoy la PCT en niños — sin guía nacional ni uso rutinario']),
 ('**C. Adopción: costos y consecuencias**',['Costo-utilidad e impacto presupuestal de la ruta AAP con PCT, con sus consecuencias clínicas']),
 ('**D. Implementación: lo que falta medir**',['Condiciones para que funcione y qué no se puede afirmar'])],y=1.45,gap=24)
n2=vnote(2).replace('La 3 a la 6 son el bloque A, la 7 a la 9 el B, de la 10 a la 15 el C, y la 17 el D. La 18 son las conclusiones.','Las diapositivas 3 a 7 son el bloque A, la 8 a la 10 el B, de la 11 a la 20 el C, y la 21 y la 22 el D. De la 23 a la 25, las conclusiones.')
note(s,n2)
# ---------- figure helpers
class Ax:
    def __init__(s,x0,x1,lo,hi,log=False):
        import math
        s.x0,s.x1,s.lo,s.hi,s.log=x0,x1,lo,hi,log
        s.f=(lambda v: x0+(math.log10(v)-math.log10(lo))/(math.log10(hi)-math.log10(lo))*(x1-x0)) if log else (lambda v: x0+(v-lo)/(hi-lo)*(x1-x0))
def draw_axis(sl,a,y,ticks,labels,title=None,fs=14,ref=None,ytop=None):
    line(sl,a.x0,y,a.x1,y,DARK,1.25)
    for v,l in zip(ticks,labels):
        x=a.f(v); line(sl,x,y,x,y+0.08,DARK,1.25); tb(sl,x-0.4,y+0.1,0.8,0.28,l,fs,align='c')
    if title: tb(sl,a.x0,y+0.42,a.x1-a.x0,0.3,title,fs,align='c')
    if ref is not None and ytop is not None: line(sl,a.f(ref),ytop,a.f(ref),y,GY,1,dash=True)
def fpoint(sl,a,y,v,lo,hi,color,label=None,lw=3,d=0.2,lab_dy=-0.42,lab_w=2.4,fs=14,clamp=None):
    line(sl,a.f(lo),y,a.f(hi),y,color,lw); dot(sl,a.f(v),y,d,color)
    if label:
        cx=a.f(v)
        if clamp: cx=min(max(cx,clamp[0]+lab_w/2),clamp[1]-lab_w/2)
        tb(sl,cx-lab_w/2,y+lab_dy,lab_w,0.3,label,fs,align='c',fill='FFFFFF')
# ================= 3 PCT sola
s=new('La PCT sola no descarta infección bacteriana grave')
tb(s,0.7,1.3,5.6,0.4,'**PCT sola, infección bacteriana grave**',18)
tb(s,7.2,1.3,5.6,0.4,'**Regla con PCT frente a PCT sola**',18)
a=Ax(0.9,6.0,0,100); b=Ax(7.4,12.5,0.03,120,True)
draw_axis(s,a,4.7,[0,20,40,60,80,100],['0','20','40','60','80','100'],'%')
draw_axis(s,b,4.7,[0.1,1,10],['0,1','1','10'],'OR (escala logarítmica)',ref=1,ytop=2.1)
rows=[(2.55,50.82,31.81,69.60,OR,'Sensibilidad: 50,8 % (31,8-69,6)','Sensibilidad: OR 8,4 (2,7-26,2)',8.36,2.66,26.22),
      (3.75,93.50,86.52,96.99,BL:=BLUE,'Especificidad: 93,5 % (86,5-97,0)','Especificidad: OR 0,11 (0,06-0,20)',0.11,0.06,0.20)]
for y,v,lo,hi,col,l1,l2,ov,olo,ohi in rows:
    fpoint(s,a,y,v,lo,hi,col,l1,lab_dy=-0.45,lab_w=4.0,fs=16,clamp=(0.7,6.3))
    fpoint(s,b,y,ov,olo,ohi,col,l2,lab_dy=-0.45,lab_w=4.3,fs=16,clamp=(7.1,12.9))
caption(s,'**Conclusión: la PCT es un componente de una regla, no una regla.**',y=5.7,size=22)
source(s,'Manuscrito 1, Tablas 2 y 3. PCT ≥0,5 ng/mL; 2 estudios, 904 niños, 142 casos. OR: metarregresión entre estudios, no prespecificada.')
note(s,vnote(3))
# ================= 4 flowchart
s=new('Tres reglas que incluyen PCT: cómo se decide en cada una')
H=dict(size=16)
tb(s,0.5,1.12,3.8,0.4,'**PECARN · ≤60 días**',18); tb(s,4.6,1.12,4.0,0.4,'**Step-by-Step · ≤90 días**',18); tb(s,9.0,1.12,3.9,0.4,'**AAP 2021 · 8-60 días**',18)
Q=dict(size=14,fill='EEF0FA',outline=BLUE,color=DARK)
ys=[1.6,2.7,3.8]; qs=['¿Urianálisis\nnegativo?','¿Neutrófilos\n≤4.000/mm³?','¿PCT\n≤0,5 ng/mL?']
for y,q in zip(ys,qs): box(s,0.5,y,2.0,0.8,q,**Q)
for y in ys[:2]: line(s,1.5,y+0.8,1.5,y+1.1,DARK,1.5,arrow=True); tb(s,1.58,y+0.82,0.4,0.26,'**Sí**',14,color=DARK)
line(s,1.5,4.6,1.5,5.2,DARK,1.5,arrow=True); tb(s,1.58,4.7,0.4,0.3,'**Sí**',14)
box(s,0.5,5.2,2.0,0.6,'BAJO RIESGO',14,fill=GR,color='FFFFFF',bold=True)
box(s,2.85,2.25,1.45,1.15,'Si falla uno: no es bajo riesgo',14,outline=OR,color=OR)
ys2=[1.6,2.55,3.5]; qs2=['¿Aspecto enfermo\no ≤21 días?','¿Leucocituria?','¿PCT ≥0,5 ng/mL?']
for y,q in zip(ys2,qs2):
    box(s,4.6,y,2.3,0.7,q,**Q); line(s,6.9,y+0.35,7.35,y+0.35,DARK,1.5,arrow=True); tb(s,6.93,y+0.04,0.4,0.26,'**Sí**',14); box(s,7.35,y+0.1,1.2,0.5,'ALTO',14,fill=OR,color='FFFFFF',bold=True)
for y in ys2[:2]+[3.5]: line(s,5.75,y+0.7,5.75,y+0.95,DARK,1.5,arrow=True); tb(s,5.83,y+0.7,0.4,0.25,'**No**',14)
box(s,4.6,4.45,2.3,0.9,'¿PCR >20 mg/L o\nneutrófilos >10.000?',**Q); line(s,6.9,4.9,7.35,4.9,DARK,1.5,arrow=True); tb(s,6.93,4.6,0.4,0.26,'**Sí**',14); box(s,7.35,4.65,1.4,0.5,'INTERMEDIO',14,fill=YEL,color=DARK,bold=True)
line(s,5.75,5.35,5.75,5.6,DARK,1.5,arrow=True); tb(s,5.83,5.35,0.4,0.25,'**No**',14); box(s,4.6,5.6,2.3,0.5,'BAJO',14,fill=GR,color='FFFFFF',bold=True)
box(s,9.0,1.6,3.85,0.8,'Lactante de aspecto sano:\n¿qué edad tiene?',**Q)
line(s,9.55,2.4,9.55,5.15,BLUE,2)
for y,age,txt,h in [(2.7,'8-21 d','Evaluación completa',0.7),(3.65,'22-28 d','Los marcadores deciden la punción lumbar',0.85),(4.7,'29-60 d','Urianálisis y marcadores normales (PCT ≤0,5; neutrófilos ≤4.000): evitan punción y antibiótico',1.4)]:
    box(s,9.0,y+h/2-0.25,1.0,0.5,age,14,fill=BLUE,color='FFFFFF',bold=True); box(s,10.15,y,2.7,h,txt,**Q)
caption(s,'**En las tres, la PCT es un componente más; ninguna regla se basa solo en PCT.**',y=6.12,size=20)
source(s,'Umbrales de PECARN actualizados (PCT ≤0,5 ng/mL; neutrófilos ≤4.000/mm³), los usados en los modelos. Manuscritos 1, 2 y 4.')
note(s,vnote(4))
# ================= 5 forest reglas
t1=pd.read_csv('/home/claude/ms/code/ms1_outputs/table2_pooled_accuracy.csv').set_index('analysis')
s=new('Reglas con PCT: sensibilidad de 92 a 95 % para infección invasiva y especificidad de 39 a 53 %')
rules=[('PECARN','PECARN (validation), IBI'),('Step-by-Step','Step-by-Step, IBI'),('AAP con PCT','AAP with PCT, IBI')]
tb(s,3.9,1.15,4.3,0.4,'**Sensibilidad (%)**',18,align='c'); tb(s,8.8,1.15,4.2,0.4,'**Especificidad (%)**',18,align='c')
aS=Ax(4.0,8.1,70,100); aP=Ax(8.9,12.9,0,100)
for i,(nm,k) in enumerate(rules):
    x=t1.loc[k]; y=2.6+i*1.2
    tb(s,0.4,y-0.4,3.3,0.8,f"**{nm}**\n{int(x.k)} est., n = {es(x.n)}, {int(x.cases)} casos",16,align='l')
    fpoint(s,aS,y,x.Se,x.Se_lo,x.Se_hi,BLUE,f"{es(x.Se,1)} ({es(x.Se_lo,1)}-{es(x.Se_hi,1)})",lab_dy=-0.5,lab_w=2.4,fs=15,clamp=(3.7,8.6))
    fpoint(s,aP,y,x.Sp,x.Sp_lo,x.Sp_hi,BLUE,f"{es(x.Sp,1)} ({es(x.Sp_lo,1)}-{es(x.Sp_hi,1)})",lab_dy=-0.5,lab_w=2.4,fs=15,clamp=(8.7,13.2))
draw_axis(s,aS,5.7,[70,80,90,100],['70','80','90','100'],None); draw_axis(s,aP,5.7,[0,20,40,60,80,100],['0','20','40','60','80','100'],None)
source(s,'Manuscrito 1, Tabla 2. IBI = infección bacteriana invasiva. est. = estimaciones incluidas en el metaanálisis.')
note(s,vnote(5))
# ================= 6/7 Rionegro
s=new('Qué ocurría antes de estas reglas clínicas: ejemplo Colombia 2015')
rows=[['Edad (meses)','Fiebre (h)','PCR (mg/L)','Germen'],['36','18','111','S. aureus'],['15','48','142','S. epidermidis*'],['11','18','73,7','S. pneumoniae'],['36','20','3,99','S. pneumoniae'],['16','19','4,89','S. pneumoniae'],['10','48','9,2','P. oryzihabitans*']]
table(s,2.2,1.5,8.9,[1.4,1.2,1.3,2.4],rows,size=20,rowh=0.62)
tb(s,2.2,5.95,8.9,0.4,'Seis hemocultivos positivos de 137 niños. *Posibles contaminantes (2 de 6).',16,color=GRAYT)
source(s,'Buendía Rodríguez JA et al. Turk Arch Pediatr 2022 (PMID 36148668); Buendía JA et al. Trop Doct 2022 (PMID 35775135), Tabla 2.')
note(s,vnote(6))
s=new('Qué ocurría antes de estas reglas clínicas: ejemplo Colombia 2015')
bullets(s,[('**137 niños** de 0 a 36 meses (2015-2017): infección bacteriana grave en **29,9 %**',['**6 de 137** (4,4 %) con hemocultivo positivo; 2 de 6, posibles contaminantes']),
 ('Asociados con IBG: **PCR mayor de 80 mg/L** (OR 2,79; 1,14 a 6,86) y **días de fiebre** (OR 2,56; 1,81 a 3,62)',['Fiebre de 18 a 48 h en los seis; PCR menor de 10 mg/L en 3 de 6; sin muertes']),
 ('Midió **PCR, no PCT** ⇒ en los registros nacionales la PCT casi no aparecía',['9, 60 y 63 recuentos en 2015-2017'])],y=1.4,gap=26)
source(s,'Buendía Rodríguez JA et al. Turk Arch Pediatr 2022 (PMID 36148668); Buendía JA et al. Trop Doct 2022 (PMID 35775135). Recuentos nacionales: manuscrito 3, no publicado.')
note(s,CONT+'Es una cohorte de un solo centro de referencia de 137 niños: no se extrapola la prevalencia. La lección no es que la PCT habría ayudado (eso es solo una hipótesis), sino que con un marcador solo una parte de las bacteriemias pasaba desapercibida y que el desenlace medido era infección bacteriana grave, no IBI. "Casi no aparecía la PCT" se apoya en recuentos administrativos nacionales (MS3), no en la disponibilidad en mi centro.')
# ================= 8 serie anual (line chart)
M3=D+'ms3/outputs_v4/'
ser=pd.read_csv(M3+'S3_share_by_year.csv'); ser=ser[ser.year<=2024]
s=new('El uso de PCT en niños creció de 9 recuentos en 2015 a 2.018 en 2024')
cd=CategoryChartData(); cd.categories=[str(int(y)) for y in ser.year]; cd.add_series('Recuentos de PCT',[float(v) for v in ser.n_total_classified_plus_covid])
gf=s.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS,Inches(0.6),Inches(1.2),Inches(12.1),Inches(4.6),cd); ch=gf.chart
ch.has_legend=False; ch.has_title=False; ch.font.size=Pt(14); ch.font.name=FONT
pl=ch.plots[0]; sr=pl.series[0]; sr.format.line.color.rgb=rgb(BLUE); sr.format.line.width=Pt(3); sr.smooth=False
sr.marker.style=XL_MARKER_STYLE.CIRCLE; sr.marker.size=10; sr.marker.format.fill.solid(); sr.marker.format.fill.fore_color.rgb=rgb(BLUE); sr.marker.format.line.color.rgb=rgb(BLUE)
for i,y in enumerate(ser.year):
    if int(y) in (2015,2019,2022,2024):
        dl=sr.points[i].data_label; dl.position=XL_LABEL_POSITION.ABOVE if int(y)!=2024 else XL_LABEL_POSITION.LEFT
        tf=dl.text_frame; tf.text=es(float(ser.n_total_classified_plus_covid.iloc[i])); tf.paragraphs[0].runs[0].font.size=Pt(16); tf.paragraphs[0].runs[0].font.bold=True
va=ch.value_axis; va.maximum_scale=2500; va.minimum_scale=0; va.major_unit=500; va.has_major_gridlines=True; va.major_gridlines.format.line.color.rgb=rgb('E3E5EE'); va.tick_labels.number_format='#,##0'; va.tick_labels.number_format_is_linked=False
va.has_title=True; va.axis_title.text_frame.text='Recuentos de PCT (no depurados por persona)'; va.axis_title.text_frame.paragraphs[0].runs[0].font.size=Pt(14); va.axis_title.text_frame.paragraphs[0].runs[0].font.bold=False
ch.category_axis.tick_labels.font.size=Pt(14)
caption(s,'Datos nacionales RIPS/SISPRO, 0 a 17 años. Escalón en 2022 en todos los grupos; 2025, provisional, no se muestra.',y=5.9,size=18)
source(s,'Manuscrito 3, no publicado. Recuentos por celda del cubo, no depurados por persona.')
note(s,vnote(7))
# ================= 9 difusion
s=new('La PCT se difunde de forma desigual entre las patologías infecciosas')
dis=['Sepsis','Meningitis','Osteomielitis','Neumonía','Infección urinaria']; rate=[164,88,19,8.6,1.6]; gr=[34.1,55.6,69.3,65.4,87.5]
def hbar(sl,x,y,w,h,cats,vals,labels,color,title,xmax,fs=14,gap=60,tickfmt='0'):
    cd=CategoryChartData(); cd.categories=cats[::-1]; cd.add_series('v',vals[::-1])
    gf=sl.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED,Inches(x),Inches(y),Inches(w),Inches(h),cd); ch=gf.chart
    ch.has_legend=False; ch.font.size=Pt(fs); ch.font.name=FONT; ch.has_title=True; ch.chart_title.text_frame.text=title
    rr=ch.chart_title.text_frame.paragraphs[0].runs[0]; rr.font.size=Pt(16); rr.font.bold=True
    ch.chart_title.include_in_layout=False
    pl=ch.plots[0]; pl.gap_width=gap; sr=pl.series[0]; sr.format.fill.solid(); sr.format.fill.fore_color.rgb=rgb(color)
    for i,l in enumerate(labels[::-1]):
        dl=sr.points[i].data_label; dl.position=XL_LABEL_POSITION.OUTSIDE_END; dl.text_frame.text=l; dl.text_frame.paragraphs[0].runs[0].font.size=Pt(fs+1); dl.text_frame.paragraphs[0].runs[0].font.bold=True
    va=ch.value_axis; va.maximum_scale=xmax; va.minimum_scale=0; va.has_major_gridlines=False; va.tick_labels.font.size=Pt(fs)
    ch.category_axis.tick_labels.font.size=Pt(fs+1); ch.category_axis.format.line.color.rgb=rgb(DARK)
    return ch
hbar(s,0.4,1.25,6.3,3.9,dis,rate,[es(v,1 if v<10 else 0) for v in rate],BLUE,'Pruebas por 1.000 atendidos, 2024',200)
hbar(s,6.8,1.25,6.2,3.9,dis,gr,[es(v,1)+' %' for v in gr],OR,'Crecimiento anual ajustado (%)',115)
caption(s,'Mayor uso por niño atendido en sepsis y meningitis; mayor crecimiento anual en infección urinaria (88 %) y osteomielitis.',y=5.3,size=19)
caption(s,'Análisis RIPS 2015-2024: 5.763 pruebas, 85,1 % en neumonía e infección urinaria.',y=5.95,size=19)
source(s,'Manuscrito en preparación, no publicado. Hipótesis del autor: la tecnología se expande desde enfermedades graves hacia nuevas indicaciones; no es un resultado. No incluye fiebre sin foco.')
note(s,vnote(8))
# ================= 10 razon
s=new('Casi un tercio de los recuentos de PCT se asocia a bronquiolitis')
tt=pd.read_csv(M3+'S16_table1_by_group_plausibility.csv'); tt=tt[tt.group!='COVID-19']
nm={'Pneumonia':'Neumonía','Bronchiolitis/lower ARI':'Bronquiolitis / IRA baja','UTI':'Infección urinaria','Sepsis':'Sepsis','Meningitis/CNS':'Meningitis / SNC','Osteomyelitis':'Osteomielitis','Septic arthritis':'Artritis séptica'}
cats=[nm[g] for g in tt.group]; vals=[float(v) for v in tt.pct_total]
ch=hbar(s,0.4,1.25,7.6,5.2,cats,vals,[es(v,1)+' %' for v in vals],BLUE,'Distribución por diagnóstico, % de los recuentos 2015-2025',55,gap=45)
pt=ch.plots[0].series[0].points[len(cats)-1-1]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb=rgb(OR)
cd=CategoryChartData(); cd.categories=['2015-2021\n(199 / 210)','2022-2024\n(1.691 / 469)']; cd.add_series('r',[199/210,1691/469])
gf=s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED,Inches(8.3),Inches(1.25),Inches(4.7),Inches(5.2),cd); c2=gf.chart
c2.has_legend=False; c2.font.size=Pt(14); c2.font.name=FONT; c2.has_title=True; c2.chart_title.text_frame.text='Razón de recuentos'; c2.chart_title.text_frame.paragraphs[0].runs[0].font.size=Pt(16); c2.chart_title.text_frame.paragraphs[0].runs[0].font.bold=True; c2.chart_title.include_in_layout=False
sr=c2.plots[0].series[0]; c2.plots[0].gap_width=60
for i,(l,col) in enumerate([('0,9',LG),('3,6',OR)]):
    pt=sr.points[i]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb=rgb(col); dl=pt.data_label; dl.position=XL_LABEL_POSITION.OUTSIDE_END; dl.text_frame.text=l; dl.text_frame.paragraphs[0].runs[0].font.size=Pt(20); dl.text_frame.paragraphs[0].runs[0].font.bold=True
va=c2.value_axis; va.maximum_scale=4.5; va.minimum_scale=0; va.major_unit=1; va.has_major_gridlines=False; va.has_title=True; va.axis_title.text_frame.text='Bronquiolitis/IRA baja por cada recuento en graves'; va.axis_title.text_frame.paragraphs[0].runs[0].font.size=Pt(14); va.axis_title.text_frame.paragraphs[0].runs[0].font.bold=False
source(s,'Manuscrito 3, no publicado. Recuentos RIPS/SISPRO, 0 a 17 años, sin fiebre inespecífica, no depurados por persona. Barras: 2015-2025 (2025 provisional: bronquiolitis 33,5 % en 2015-2025 y 36 % solo en 2025). Razón: J20-J22.')
note(s,vnote(9))
# ================= 11 modelos previos
s=new('Antecedentes propios: dos modelos económicos previos llegaron a conclusiones distintas')
rows=[['Estudio','Diseño','Resultado principal'],
['Biomédica 2016\n(PMID 27869388)','Árbol de decisión, 10.000 niños hipotéticos, 4 estrategias; Argentina','Rochester más PCR fue la más costo-efectiva (USD 784 por caso correctamente diagnosticado; Rochester más PCT, 839). **Con probabilidad de infección bacteriana grave de 14 % o menos, la mejor fue la observación.**'],
['BMC Pediatr 2022\n(PMID 35473509)','Monte Carlo, 10.000 pacientes de 1 a 3 meses, tercer pagador; Colombia','Casos correctamente diagnosticados: PCT 79 %, PCR 75 %, Rochester 68 %. Costo por paciente: PCT USD 645, PCR 653, Rochester 804; **la PCT dominó.**']]
table(s,0.5,1.5,12.3,[2.3,3.4,6.6],rows,size=18,rowh=1.35)
source(s,'Según PubMed, resúmenes de los artículos. Los dos son del autor.')
note(s,vnote(10))
# ================= 12 scatter MS2
s=new('La ruta AAP con PCT es la opción costo-efectiva en el caso base')
S={'AAP con PCT':(2.4,554),'Step-by-Step':(2.1,582),'Rochester':(4.6,584),'PECARN':(1.4,590),'AAP con PCR':(1.0,609)}
cd=XyChartData()
fs_=cd.add_series('Frontera'); [fs_.add_data_point(*S[k]) for k in ['AAP con PCT','PECARN','AAP con PCR']]
for k,(x_,y_) in S.items(): cd.add_series(k).add_data_point(x_,y_)
gf=s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER,Inches(0.8),Inches(1.2),Inches(9.2),Inches(5.3),cd); ch=gf.chart
ch.has_legend=False; ch.font.size=Pt(14); ch.font.name=FONT
cols={'AAP con PCT':GR,'Step-by-Step':GY,'Rochester':GY,'PECARN':BLUE,'AAP con PCR':BLUE}
pos={'AAP con PCT':XL_LABEL_POSITION.RIGHT,'Step-by-Step':XL_LABEL_POSITION.RIGHT,'Rochester':XL_LABEL_POSITION.ABOVE,'PECARN':XL_LABEL_POSITION.LEFT,'AAP con PCR':XL_LABEL_POSITION.RIGHT}
for sr in ch.plots[0].series:
    nme=sr.name
    if nme=='Frontera':
        sr.format.line.color.rgb=rgb(BLUE); sr.format.line.width=Pt(2); sr.format.line.dash_style=MSO_LINE.DASH; sr.marker.style=XL_MARKER_STYLE.NONE; sr.smooth=False
    else:
        sr.format.line.fill.background(); sr.marker.style=XL_MARKER_STYLE.CIRCLE if nme in('AAP con PCT','PECARN','AAP con PCR') else XL_MARKER_STYLE.X
        sr.marker.size=16 if nme=='AAP con PCT' else 12; sr.marker.format.fill.solid(); sr.marker.format.fill.fore_color.rgb=rgb(cols[nme]); sr.marker.format.line.color.rgb=rgb(cols[nme])
        dl=sr.points[0].data_label; dl.position=pos[nme]; dl.text_frame.text=nme; r_=dl.text_frame.paragraphs[0].runs[0]; r_.font.size=Pt(16); r_.font.bold=(nme=='AAP con PCT'); r_.font.color.rgb=rgb(GR if nme=='AAP con PCT' else DARK)
va=ch.value_axis; va.minimum_scale=540; va.maximum_scale=630; va.major_unit=20; va.has_major_gridlines=False; va.has_title=True; va.axis_title.text_frame.text='Costo por lactante (USD)'
ca=ch.category_axis; ca.minimum_scale=0; ca.maximum_scale=5.5; ca.major_unit=1; ca.has_major_gridlines=False; ca.has_title=True; ca.axis_title.text_frame.text='IBI sin detectar por 1.000 lactantes'
for ax in (va,ca): ax.axis_title.text_frame.paragraphs[0].runs[0].font.size=Pt(15); ax.axis_title.text_frame.paragraphs[0].runs[0].font.bold=False
ca.tick_labels.number_format='0'; ca.tick_labels.number_format_is_linked=False
tb(s,10.2,1.8,2.7,1.3,'**Tratar a todos:**\nUSD 889, 0 IBI sin detectar (fuera del eje)',16,anchor='t')
source(s,'Manuscrito 2, Tabla 2 (en revisión). Cohortes combinadas; 29-60 d. La línea discontinua une AAP con PCT, PECARN y AAP con PCR; Step-by-Step y Rochester (X) quedan por encima de ella (dominadas).')
note(s,vnote(11))
# ================= 13 tabla MS2
s=new('La ruta AAP con PCT es la opción costo-efectiva en el caso base')
rows=[['Estrategia','USD','Falsos negativos\n/1.000','Muertes\n/1.000','ICER, veces\nel umbral'],['AAP con PCT','554','2,4','0,39','menor costo'],['Step-by-Step','582','2,1','0,39','dominada por extensión'],['Rochester','584','4,6','0,43','dominada'],['PECARN','590','1,4','0,38','10,6'],['AAP con PCR','609','1,0','0,37','13,7'],['Tratar a todos','889','0','0,36','95,8']]
table(s,0.9,1.4,11.5,[2.8,1.3,2.2,1.7,3.2],rows,size=20,rowh=0.66,aligns=['l','c','c','c','c'],hl_rows=(1,))
source(s,'Manuscrito 2, Tabla 2 (en revisión). Cohortes combinadas; 29-60 d. Dominancia y múltiplos del umbral: por AVAC; el gráfico usa IBI.')
note(s,CONT+'Cifras de la tabla: costos 554 / 582 / 584 / 590 / 609 / 889; IBI no detectada por 1.000: 2,4 / 2,1 / 4,6 / 1,4 / 1,0 / 0; ICER en múltiplos del umbral de USD 8.654 por AVAC: 10,6; 13,7; 95,8. La ruta gana por mejor especificidad y menos ingresos, no por detectar más. "Costo-efectiva" vale para el caso base, con exactitudes combinadas y un solo umbral. Las muertes esperadas son valores modelados, no cuentas.')
# ================= 14/15 conjuntos
s=new('Tres conjuntos de exactitud diagnóstica para las dos rutas AAP: de dónde sale cada uno')
rows=[['Conjunto','Qué es','AAP con PCT','AAP con PCR'],
['Cohortes combinadas\n(caso base)','Cada ruta combina varias cohortes de 8 a 60 días (PCT: Velasco y REVISE II; PCR: Montreal y REVISE II).','90,5 / 55,2','96,2 / 43,6'],
['REVISE II','Un solo estudio que evaluó las dos rutas en los mismos lactantes de 29 a 60 días.','92,4 / 63,4','95,8 / 36,7'],
['Cohortes individuales\n(escenario)†','Una cohorte por ruta: Velasco para PCT y Montreal para PCR.','87,7 / 46,7','98,7 / 50,7']]
table(s,0.5,1.45,12.3,[2.8,5.6,1.9,1.9],rows,size=18,rowh=1.0,aligns=['l','l','c','c'])
source(s,'Manuscrito 4, Tablas S5 y S5A. Cada celda: sensibilidad / especificidad, en %.')
note(s,vnote(12))
s=new('Tres conjuntos de exactitud diagnóstica para las dos rutas AAP: de dónde sale cada uno')
bullets(s,[('Cada celda: **sensibilidad / especificidad**, en %',['Sensibilidad: de los enfermos, cuántos detecto — especificidad: de los sanos, cuántos descarto']),
 ('**REVISE II** es la comparación **más directa**',['Mismos lactantes, mismas condiciones; es un solo estudio']),
 ('† En cohortes individuales, la sensibilidad de **98,7 %** de la ruta con PCR (77 de 78 IBI) **no tiene origen trazable**',['Montreal publica 38 de 38 — y los conteos de PCT no se reverificaron'])],y=1.4,gap=26)
source(s,'Manuscrito 4, Tablas S5 y S5A. IBI = infección bacteriana invasiva.')
note(s,CONT+'El dato incómodo, dicho abiertamente: la sensibilidad de 98,7 % de la ruta con PCR en cohortes individuales (77/78) no tiene origen trazable; Montreal publica 38 de 38. No la presento como dato publicado. Además, las exactitudes de AAP con PCT del modelo (90,5 / 55,2) difieren de las del metaanálisis (92,9 / 52,8); se reejecutarán MS2 y MS4 con los valores de MS1.')
# ================= 16 especificidad + CEAC
s=new('Resultado de la simulación de Monte Carlo')
tb(s,0.4,1.15,6.0,0.4,'**Especificidad que se asume (%)**',18)
sets=[('Combinadas (base)\nóptima: AAP con PCT',55.2,43.6),('REVISE II\nóptima: AAP con PCT',63.4,36.7),('Individuales\nóptima: AAP con PCR',46.7,50.7)]
a=Ax(3.3,6.3,30,70)
for i,(n_,p1,p2) in enumerate(sets):
    y=2.45+i*1.15; tb(s,0.4,y-0.4,2.8,0.8,n_,15,align='l')
    line(s,a.f(p1),y,a.f(p2),y,LG,4); dot(s,a.f(p1),y,0.24,BLUE); dot(s,a.f(p2),y,0.24,GR)
    hi,lo=(p1,p2) if p1>p2 else (p2,p1); chi,clo=(BLUE,GR) if p1>p2 else (GR,BLUE)
    tb(s,a.f(hi)-0.3,y-0.5,0.8,0.3,es(hi,1),15,bold=True,color=chi,align='c'); tb(s,a.f(lo)-0.5,y-0.5,0.8,0.3,es(lo,1),15,bold=True,color=clo,align='c')
draw_axis(s,a,5.25,[30,40,50,60,70],['30','40','50','60','70'],'Especificidad (%)')
dot(s,0.75,1.75,0.2,BLUE); tb(s,0.95,1.6,1.6,0.3,'AAP con PCT',15); dot(s,2.7,1.75,0.2,GR); tb(s,2.9,1.6,1.6,0.3,'AAP con PCR',15)
tb(s,6.9,1.15,6.0,0.4,'**Con el caso base: probabilidad de ser costo-efectiva**',18)
cc=pd.read_csv('/home/claude/ms/code/ms2_outputs/fig3_ceac.csv'); g=cc.iloc[:,0]/10063.0
cd=XyChartData()
for col,lab in [('AAP with PCT','AAP con PCT'),('AAP with CRP','AAP con PCR'),('PECARN','PECARN')]:
    se=cd.add_series(lab)
    for xx,yy in zip(g,cc[col]*100): se.add_data_point(round(float(xx),4),round(float(yy),2))
se=cd.add_series('Umbral'); se.add_data_point(0.86,0); se.add_data_point(0.86,100)
gf=s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,Inches(6.8),Inches(1.6),Inches(6.2),Inches(4.4),cd); ch=gf.chart
ch.has_legend=False; ch.font.size=Pt(14); ch.font.name=FONT
for sr,(col,w,dash,idx,pos_,txt) in zip(ch.plots[0].series,[(BLUE,3,False,8,XL_LABEL_POSITION.ABOVE,'AAP con PCT'),(GR,3,False,55,XL_LABEL_POSITION.BELOW,'AAP con PCR'),(GY,3,True,45,XL_LABEL_POSITION.ABOVE,'PECARN'),(DARK,1.5,True,1,XL_LABEL_POSITION.RIGHT,'Umbral: 85 % con PCT')]):
    sr.format.line.color.rgb=rgb(col); sr.format.line.width=Pt(w); sr.smooth=False; sr.marker.style=XL_MARKER_STYLE.NONE
    if dash: sr.format.line.dash_style=MSO_LINE.DASH
    dl=sr.points[idx].data_label; dl.position=pos_; dl.text_frame.text=txt; r_=dl.text_frame.paragraphs[0].runs[0]; r_.font.size=Pt(14); r_.font.bold=True; r_.font.color.rgb=rgb(col)
va=ch.value_axis; va.minimum_scale=0; va.maximum_scale=100; va.major_unit=25; va.has_major_gridlines=False; va.has_title=True; va.axis_title.text_frame.text='Probabilidad (%)'
ca=ch.category_axis; ca.minimum_scale=0; ca.maximum_scale=3; ca.major_unit=1; ca.has_major_gridlines=False; ca.has_title=True; ca.axis_title.text_frame.text='Disposición a pagar (veces el PIB)'
for ax in (va,ca): ax.axis_title.text_frame.paragraphs[0].runs[0].font.size=Pt(14); ax.axis_title.text_frame.paragraphs[0].runs[0].font.bold=False
ca.tick_labels.number_format='0'; ca.tick_labels.number_format_is_linked=False
caption(s,'Con el caso base, AAP con PCT es la óptima en 85 % de 3.000 simulaciones y en 32 de 36 escenarios.',y=6.12,size=19)
source(s,'Manuscrito 2, Resultados y Tabla S2; manuscrito 4, Tabla S5A. Escenarios: 8 de 36 varían el precio de la PCT.')
note(s,vnote(13))
# ================= BIA panels
def bpanel(sl,x,w,ytop,rowh,title,vals,los,his,xlim,ticks,color,dec,labw=0.95,tfs=15):
    sc0,sc1=x,x+w-labw
    f=lambda v: sc0+(v-xlim[0])/(xlim[1]-xlim[0])*(sc1-sc0)
    tb(sl,x,ytop-0.95,w,0.75,title,tfs,bold=True,anchor='b')
    for i,(v,lo,hi) in enumerate(zip(vals,los,his)):
        yc=ytop+i*rowh+rowh/2
        x1,x2=sorted([f(0),f(v)]); rect(sl,x1,yc-rowh*0.3,max(x2-x1,0.012),rowh*0.6,fill=color)
        line(sl,f(lo),yc,f(hi),yc,DARK,1.75)
        tb(sl,x+w-labw,yc-0.2,labw,0.4,es(v,dec),16,bold=True,align='r')
    yb=ytop+len(vals)*rowh
    line(sl,f(0),ytop-0.05,f(0),yb,DARK,1.25); line(sl,sc0,yb,sc1,yb,DARK,1.0)
    for t in ticks:
        line(sl,f(t),yb,f(t),yb+0.07,DARK,1.0); tb(sl,f(t)-0.45,yb+0.09,0.9,0.28,es(t),14,align='c')
LAB={'AAP+PCT':'AAP con PCT','AAP+PCR':'AAP con PCR','PECARN':'PECARN','Step-by-Step':'Step-by-Step','Rochester':'Rochester'}
def bia_slide(csv,order,specs,title,src,nt,rowh,ytop):
    d=pd.read_csv(csv); s=new(title)
    for j,(pname,xlim,ticks,color,dec,x) in enumerate(specs):
        sub=d[d.panel==pname].set_index('alt').loc[order]
        bpanel(s,x,3.15,ytop,rowh,pname.replace(' (','\n(') if False else pname,list(sub.valor),list(sub.p2_5),list(sub.p97_5),xlim,ticks,color,dec)
    for i,a_ in enumerate(order): tb(s,0.35,ytop+i*rowh,2.2,rowh,LAB[a_],17,align='r')
    source(s,src); return s
order5=['AAP+PCT','AAP+PCR','PECARN','Step-by-Step','Rochester']
s=bia_slide(D+'deck/v6/code/datos_ms4_vs_tratar_a_todos.csv',order5,[('Gasto menor (millones de COP)',(0,3600),[0,1000,2000],BLUE,0,2.7),('Hospitalizaciones evitadas',(0,880),[0,400,800],BLUE,0,6.0),('Falsos negativos adicionales',(0,12.5),[0,5,10],OR,1,9.3)],
 'Frente a tratar a todos, la ruta AAP con PCT gasta menos y hospitaliza menos, a cambio de falsos negativos adicionales','Pagador, COP de 2026; 3.000 lactantes de 29 a 60 días en 3 años, adopción media. Líneas negras: intervalo de incertidumbre 95 %. Tratar a todos es un comparador extremo, no la práctica actual.',0,0.7,2.45)
note(s,vnote(14))
s=new('Frente a tratar a todos, la ruta AAP con PCT gasta menos y hospitaliza menos, a cambio de falsos negativos adicionales')
bullets(s,[('AAP con PCT: **COP 1.284 millones menos**, **595 hospitalizaciones menos** y **2,6 falsos negativos más**',['Por 1.000 manejados con la ruta: 541 hospitalizaciones menos y 2,4 falsos negativos más']),
 ('Las alternativas se parecen en el gasto (**COP 1.070 a 1.284 millones**) y se diferencian en los **falsos negativos**',['AAP con PCR, 1,0 adicional; PECARN, 1,5; Step-by-Step, 2,3; Rochester, 5,1'])],y=1.5,gap=28)
source(s,'Manuscrito 4. Pagador, COP de 2026; 3.000 lactantes de 29 a 60 días en 3 años, adopción media. Falsos negativos = IBI clasificadas como bajo riesgo.')
note(s,CONT+'Las muertes esperadas no van en la figura, pero no las escondo: el modelo estima 0,038 más en tres años con AAP con PCT (cota inferior determinística), con mediana de 0,131 y rango de 0,023 a 0,349, bajo un supuesto de mortalidad sin fuente directa. Tratar a todos es un comparador extremo y no considera el daño por sobretratamiento; "ahorro" solo con falsos negativos al lado.')
order4=['AAP+PCT','AAP+PCR','PECARN','Step-by-Step']
s=bia_slide(D+'deck/v6/code/datos_ms4_vs_Rochester.csv',order4,[('Gasto menor, millones COP (negativo = gasta más)',(-260,780),[-200,0,300],BLUE,0,2.7),('Hospitalizaciones evitadas (negativo = más)',(-60,260),[0,100,200],BLUE,0,6.0),('Falsos negativos evitados (menos que Rochester)',(-1,11.5),[0,5,10],OR,1,9.3)],
 'Frente a Rochester como práctica actual: gasto menor pequeño e incierto; los falsos negativos dependen de la sensibilidad asumida para Rochester','Pagador, COP de 2026; 3.000 lactantes de 29 a 60 días en 3 años, adopción media. Líneas negras: intervalo de incertidumbre 95 %. Rochester: práctica supuesta (juicio del autor), no medida.',0,0.85,2.55)
note(s,vnote(15))
s=new('Frente a Rochester como práctica actual: gasto menor pequeño e incierto; los falsos negativos dependen de la sensibilidad asumida para Rochester')
bullets(s,[('AAP con PCT: gasto menor de **COP 110 millones** (de 54 millones más a 344 menos; P = 0,87)',['**112 hospitalizaciones menos** y **2,4 falsos negativos menos**']),
 ('AAP con PCR: gasta **103 millones más** y tiene **4,0 falsos negativos menos**',['La ventaja en falsos negativos depende de la sensibilidad asumida para Rochester (0,816, de una sola cohorte)'])],y=1.5,gap=28)
source(s,'Manuscrito 4, Tabla S6. Pagador, COP de 2026; 3.000 lactantes de 29 a 60 días en 3 años, adopción media.')
note(s,CONT+'La ventaja en falsos negativos depende de un solo supuesto: la sensibilidad de Rochester de 0,816, de una sola cohorte. Con 0,91 la ventaja se invierte; con 0,927 (Aronson 2019), AAP con PCT tendría 0,55 falsos negativos más que Rochester. No afirmo superioridad de ninguna alternativa. Ninguna alternativa domina: AAP con PCR evita más falsos negativos, a mayor costo.')
# ================= 21/22 condiciones
s=new('Condiciones para implementar la ruta con PCT: lo que hace falta')
bullets(s,[('**Protocolo escrito** de la ruta',['Edad, criterios clínicos, urianálisis, PCT y decisión']),
 ('Acceso a PCT con **resultado en horas**',['No al día siguiente']),
 ('**Seguimiento ambulatorio** asegurado',['De los lactantes que no se hospitalizan']),
 ('**Tarifa de referencia** para la PCT',['No tiene tarifa SOAT; precio de mercado USD 46,71'])],y=1.35,gap=20)
source(s,'Condiciones propuestas por el autor a partir de los manuscritos 1 a 4; no son un resultado medido.')
note(s,vnote(17))
s=new('Condiciones para implementar la ruta con PCT: lo que hay que vigilar')
bullets(s,[('**Falsos negativos**',['Registrar toda IBI clasificada como bajo riesgo']),
 ('**Tiempo de fiebre**',['La PCT sola detectó menos de 40 % de IBI con fiebre de menos de 2 horas y 60 % después de 12']),
 ('**Uso fuera de la ruta**',['Bronquiolitis y neumonía sin indicación']),
 ('**Auditar el uso** antes de pagar más pruebas',[])],y=1.35,gap=20)
source(s,'Condiciones propuestas por el autor a partir de los manuscritos 1 a 4; no son un resultado medido. Cifra de fiebre: estudio de Velasco, citado en el manuscrito 1.')
note(s,CONT+'Esta diapositiva cierra el bloque D: nada de esto se ha medido en Colombia. Implementación se mediría con tiempo hasta el resultado de la PCT, proporción de lactantes que cumplen la ruta, proporción con seguimiento a 48-72 horas, falsos negativos registrados y uso de PCT fuera de la ruta (propuesta mía, no un resultado). No digo que la PCT sea superior a la PCR.')
# ================= conclusiones
s=new('Conclusiones')
bullets(s,[('**Efectividad:** las reglas con PCT detectan de **92 a 95 %** de las IBI con especificidad de **39 a 53 %**',['La PCT sola no descarta y debe usarse dentro de una regla']),
 ('**Práctica:** el uso de PCT en niños crece rápido',['Desde 2022 hay **3,6 recuentos** en bronquiolitis/IRA baja por cada uno en infecciones graves']),
 ('**Adopción:** frente a tratar a todos, la ruta AAP con PCT reduce gasto y hospitalizaciones **a cambio de falsos negativos adicionales**',['Frente a la ruta con PCR, depende de la exactitud asumida; frente a una práctica tipo Rochester, el gasto menor es pequeño e incierto (P = 0,87) y los falsos negativos dependen de la sensibilidad de Rochester']),
 ('**Implementación:** la seguridad depende de protocolo, resultado en horas, seguimiento y vigilancia de falsos negativos',['Nada de esto está medido en Colombia'])],y=1.2,s1=24,s2=19,gap=14)
note(s,vnote(18))
s=new('Conclusiones: lo que no se puede decir y los límites')
bullets(s,[('**No se puede decir** que la PCT sea mejor que la PCR',['Ni que haya ahorro sin falsos negativos, ni que el gasto menor frente a tratar a todos sea el de la práctica real']),
 ('**Límites:** comparador extremo, sin daño por sobretratamiento, intervalos sin heterogeneidad entre estudios',['El modelo estima **0,038 muertes esperadas más** en 3 años con AAP con PCT frente a tratar a todos (0,023 a 0,349), con un supuesto sin fuente directa'])],y=1.5,gap=30)
note(s,CONT+'Lo que no se puede decir: que la PCT sea mejor que la PCR, que haya ahorro sin falsos negativos, ni que el gasto menor frente a tratar a todos sea el de la práctica real. Límites: comparador extremo, sin daño por sobretratamiento, intervalos sin heterogeneidad entre estudios y un supuesto de mortalidad sin fuente directa. Repito brevemente la declaración de conflictos: charla patrocinada por Thermo Fisher Scientific, sin honorarios ni participación en el contenido; las opiniones son mías y no representan al IETS.')
s=new('Siguiente paso')
bullets(s,[('Estudio **comparativo directo** de las dos rutas AAP en los **mismos lactantes**, en **Latinoamérica**',['Con seguimiento de falsos negativos y medición de la implementación'])],y=2.3,s1=30,s2=24,gap=10)
note(s,CONT+'El siguiente paso es un estudio comparativo directo de las dos rutas AAP en los mismos lactantes, en Latinoamérica, con seguimiento de falsos negativos y medición de la implementación. La evidencia directa hoy es un solo estudio (REVISE II); la comparación definitiva es lo que falta.')
# ================= respaldo
s=new('Respaldo: por edad la sensibilidad es similar; en 8 a 21 días la especificidad de la ruta AAP con PCT cae a 40 %')
rowsA=[('PECARN\n≤28 d','PECARN, <=28 days, IBI'),('AAP con PCT\n8-21 d','AAP with PCT, 8-21 d, IBI'),('AAP con PCT\n22-28 d','AAP with PCT, 22-28 d, IBI'),('AAP con PCT\n29-60 d','AAP with PCT, 29-60 d, IBI')]
cd=CategoryChartData(); cd.categories=[n for n,_ in rowsA]
V=[t1.loc[k] for _,k in rowsA]
cd.add_series('Sensibilidad',[float(v.Se) for v in V]); cd.add_series('Especificidad',[float(v.Sp) for v in V])
gf=s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED,Inches(0.6),Inches(1.15),Inches(12.1),Inches(4.6),cd); ch=gf.chart
ch.font.size=Pt(15); ch.font.name=FONT; ch.has_legend=True; ch.legend.position=XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout=False; ch.legend.font.size=Pt(16)
pl=ch.plots[0]; pl.gap_width=70; pl.overlap=0
for sr,col,lab_col,vals,lo,hi in [(pl.series[0],BLUE,'FFFFFF',[v.Se for v in V],[v.Se_lo for v in V],[v.Se_hi for v in V]),(pl.series[1],LG,DARK,[v.Sp for v in V],[v.Sp_lo for v in V],[v.Sp_hi for v in V])]:
    sr.format.fill.solid(); sr.format.fill.fore_color.rgb=rgb(col)
    for i,v in enumerate(vals):
        dl=sr.points[i].data_label; dl.position=XL_LABEL_POSITION.INSIDE_END; dl.text_frame.text=es(float(v),1); r_=dl.text_frame.paragraphs[0].runs[0]; r_.font.size=Pt(16); r_.font.bold=True; r_.font.color.rgb=rgb(lab_col)
    def lit(tag,arr):
        e=etree.Element(qn('c:'+tag)); nl=etree.SubElement(e,qn('c:numLit')); fc=etree.SubElement(nl,qn('c:formatCode')); fc.text='General'; pc=etree.SubElement(nl,qn('c:ptCount')); pc.set('val',str(len(arr)))
        for i,v in enumerate(arr): pt=etree.SubElement(nl,qn('c:pt')); pt.set('idx',str(i)); vv=etree.SubElement(pt,qn('c:v')); vv.text=f'{float(v):.3f}'
        return e
    eb=etree.Element(qn('c:errBars')); etree.SubElement(eb,qn('c:errBarType')).set('val','both'); etree.SubElement(eb,qn('c:errValType')).set('val','cust'); etree.SubElement(eb,qn('c:noEndCap')).set('val','0')
    eb.append(lit('plus',[h-v for h,v in zip(hi,vals)])); eb.append(lit('minus',[v-l for v,l in zip(vals,lo)]))
    spPr=etree.SubElement(eb,qn('c:spPr')); ln=etree.SubElement(spPr,qn('a:ln')); ln.set('w','19050'); sf_=etree.SubElement(ln,qn('a:solidFill')); etree.SubElement(sf_,qn('a:srgbClr')).set('val',DARK)
    sr._element.find(qn('c:cat')).addprevious(eb)
va=ch.value_axis; va.minimum_scale=0; va.maximum_scale=100; va.major_unit=25; va.has_major_gridlines=False; va.has_title=True; va.axis_title.text_frame.text='%'; va.axis_title.text_frame.paragraphs[0].runs[0].font.size=Pt(14); va.axis_title.text_frame.paragraphs[0].runs[0].font.bold=False
ch.category_axis.tick_labels.font.size=Pt(16)
caption(s,'Pocas cohortes por estrato; en varios, una sola. En menores de 28 días, 4 de 66 IBI quedaron clasificadas como bajo riesgo.',y=5.85,size=18)
source(s,'Manuscrito 1, Tabla 2. Barras: estimación; líneas negras: IC 95 %.')
note(s,vnote(16))
out=D+'deck/v7/Charla_PCT_v7_estilo.pptx'; prs.save(out); print('slides',len(prs.slides._sldIdLst))
