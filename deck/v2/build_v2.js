const pptxgen = require('pptxgenjs');
const fs = require('fs');
const SK = '/root/.claude/skills/synced/b648eff6-6d0c-469d-b7a0-52de37364a1a_60da5538-5330-41ed-baf9-eac0b766ad3a/pptx';
const { applyTheme } = require(SK + '/scripts/apply_theme.js');
const F2 = '/home/claude/pct-program/deck/v2/figuras/', F1 = '/home/claude/pct-program/deck/figuras/';
const THEME = { name: 'PCT Charla v2', headFontFace: 'Cambria', bodyFontFace: 'Calibri',
  colors: { dk1: '1B2A3A', lt1: 'FFFFFF', dk2: '1F5A8A', lt2: 'EEF3F7', accent1: '1F5A8A', accent2: '3A8047', accent3: 'B5532A', accent4: '6B7B8C', accent5: '9BB5CB', accent6: 'A7C4AA', hlink: '1F5A8A', folHlink: '6B7B8C' } };
const pres = new pptxgen(); pres.layout = 'LAYOUT_WIDE';
pres.theme = { headFontFace: 'Cambria', bodyFontFace: 'Calibri' };
pres.title = 'Procalcitonina en el lactante febril sin foco: de la efectividad a la implementación'; pres.author = 'Jefferson Buendía';
const C = pres.SchemeColor;
pres.defineSlideMaster({ title: 'CONTENIDO', background: { color: C.background1 },
  slideNumber: { x: 12.3, y: 7.05, w: 0.6, h: 0.3, fontSize: 12, color: C.accent4, align: 'right' },
  objects: [{ placeholder: { options: { name: 'title', type: 'title', x: 0.5, y: 0.25, w: 12.33, h: 1.2, fontFace: 'Cambria', fontSize: 26, bold: true, color: C.text1, valign: 'middle', margin: 0 }, text: '' } }] });
pres.defineSlideMaster({ title: 'PORTADA', background: { color: C.text1 },
  objects: [{ placeholder: { options: { name: 'title', type: 'title', x: 0.9, y: 1.5, w: 11.5, h: 2.4, fontFace: 'Cambria', fontSize: 40, bold: true, color: C.background1, valign: 'top', margin: 0 }, text: '' } }] });
const bl = (items, sz) => items.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < items.length - 1, paraSpaceAfter: 8, fontSize: sz } }));
const GUION = [];   // para guion_charla_v2.md
function rec(n, time, block, title, note, src) { GUION.push({ n, time, block, title, note, src }); }
function mk(title) { const s = pres.addSlide({ masterName: 'CONTENIDO' }); s.addText(title, { placeholder: 'title' }); return s; }
function foot(s, t, yy) { s.addText(t, { x: 0.5, y: yy || 6.62, w: 11.7, h: 0.5, fontFace: 'Calibri', fontSize: 14, color: C.accent4, isTextBox: true, margin: 0, valign: 'top', objectName: 'Nota al pie' }); }
function notes(s, note, src) { s.addNotes(note + '\n\nFUENTES: ' + src); }
function cards(s, cols, y = 1.65, h = 4.8, sz = 19) {
  const w = (12.33 - 0.4 * (cols.length - 1)) / cols.length;
  cols.forEach((c, i) => { const x = 0.5 + i * (w + 0.4);
    s.addShape(pres.ShapeType.roundRect, { x, y, w, h, fill: { color: C.background2 }, rectRadius: 0.1, line: { type: 'none' }, objectName: 'Tarjeta ' + c.head });
    s.addText(c.head, { x: x + 0.25, y: y + 0.12, w: w - 0.5, h: 0.6, fontFace: 'Cambria', fontSize: 22, bold: true, color: c.color || C.accent1, isTextBox: true, margin: 0, valign: 'top' });
    s.addText(bl(c.items, sz), { x: x + 0.25, y: y + 0.8, w: w - 0.5, h: h - 0.95, fontFace: 'Calibri', color: C.text1, valign: 'top', isTextBox: true, margin: 0, objectName: c.head + ' texto' }); });
}
function figFull(s, file, ar, y = 1.4) { const w = 10.6, h = w / ar; s.addImage({ path: F2 + file, x: 1.35, y, w, h, altText: file }); return y + h; }
let n = 0;
// 1 Portada
{ const s = pres.addSlide({ masterName: 'PORTADA' }); n++;
  s.addText('Procalcitonina en el lactante febril sin foco: de la efectividad a la implementación', { placeholder: 'title' });
  s.addText([{ text: 'Jefferson Buendía, MD, MSc, PhD', options: { bold: true, breakLine: true } }, { text: 'Universidad de Antioquia · IETS', options: { breakLine: true } }, { text: '17 de diciembre de 2026' }], { x: 0.9, y: 4.6, w: 11, h: 1.5, fontFace: 'Calibri', fontSize: 20, color: C.accent5, isTextBox: true, margin: 0, valign: 'top' });
  const note = 'Recorrido de cuatro pasos: qué sabemos de la exactitud de las reglas con PCT (efectividad), qué ocurre en la práctica colombiana, qué dicen los modelos económicos y de impacto presupuestal sobre adoptarlas, y qué condiciones hacen falta para implementarlas. Gran parte son análisis propios; diré el estado de cada manuscrito.';
  const src = 'PROJECT.md (fecha, duración, idioma). Afiliaciones: decisión del autor (ver lista).';
  notes(s, note, src); rec(n, '0:30', 'Apertura', 'Procalcitonina en el lactante febril sin foco: de la efectividad a la implementación', note, src); }
// 2 Conflictos
{ const s = mk('Esta charla está patrocinada por Thermo Fisher Scientific; el contenido y las conclusiones son del autor'); n++;
  s.addText(bl(['Patrocinio: esta charla es patrocinada por Thermo Fisher Scientific, empresa que fabrica pruebas de procalcitonina.', 'Sin vínculos laborales actuales con la industria.', 'Vínculo previo: modelador de economía de la salud para AbbVie (equipo global de HTA, contratista independiente, mar 2024 a mar 2025). No relacionado con procalcitonina.', 'Los análisis presentados no recibieron financiación de Thermo Fisher ni de otra entidad; se hicieron desde la Universidad de Antioquia.', 'Rol institucional: profesor titular de la Universidad de Antioquia; asesor metodológico sénior del IETS.'], 20), { x: 0.9, y: 1.7, w: 11.5, h: 4.8, fontFace: 'Calibri', color: C.text1, valign: 'top', isTextBox: true, margin: 0 });
  const note = 'Declaro primero el patrocinio. Por eso mostraré también lo que la prueba no hace y los resultados que dependen de supuestos.';
  const src = 'Decisión previa del autor (13/12/2026) de mantener la diapositiva; texto como en v1. Pendiente de confirmar por el autor: alcance exacto del acuerdo y salvedad sobre el IETS.';
  notes(s, note, src); rec(n, '1:00', 'Apertura', 'Declaración de conflictos de interés', note, src); }
// 3 Hilo
{ const s = mk('El hilo de la charla: de la efectividad a la implementación'); n++;
  const steps = [['A. Efectividad', 'Qué tan bien clasifican las reglas con PCT. Carga local de infección bacteriana grave.', C.accent1], ['B. Práctica en Colombia', 'Cómo se usa la PCT hoy en niños. Sin guía nacional; no es prueba de rutina.', C.accent4], ['C. Implementación', 'Costo-utilidad e impacto presupuestal de adoptar la ruta AAP con PCT, con sus consecuencias clínicas.', C.accent2], ['D. Condiciones', 'Qué se necesita para que funcione y qué no se puede afirmar.', C.accent3]];
  steps.forEach((t, i) => { const x = 0.5 + i * 3.14;
    s.addShape(pres.ShapeType.roundRect, { x, y: 1.7, w: 2.95, h: 3.6, fill: { color: C.background2 }, line: { color: t[2], width: 2.5 }, rectRadius: 0.08 });
    s.addText(t[0], { x: x + 0.15, y: 1.8, w: 2.65, h: 0.8, fontFace: 'Cambria', fontSize: 22, bold: true, color: t[2], isTextBox: true, margin: 0, valign: 'top' });
    s.addText(t[1], { x: x + 0.15, y: 2.65, w: 2.65, h: 2.5, fontFace: 'Calibri', fontSize: 19, color: C.text1, isTextBox: true, margin: 0, valign: 'top' }); });
  s.addText('Lactante febril sin foco: 0 a 90 días en el manuscrito 1; 29 a 60 días en los manuscritos 2 y 4. Entre 1% y 2% de los de 29 a 60 días tiene infección bacteriana invasiva (IBI).', { x: 0.5, y: 5.55, w: 12.3, h: 0.7, fontFace: 'Calibri', fontSize: 19, color: C.text1, isTextBox: true, margin: 0 });
  foot(s, 'Estado: manuscrito 1, preprint en Research Square y enviado a revista; manuscrito 2, en revisión (con preprint); manuscritos 3 y 4, no publicados.');
  const note = 'Efectividad no es implementación. Una regla puede detectar la mayoría de las infecciones invasivas y aun así no ser adoptable si cuesta ingresos, si el resultado no llega a tiempo o si el seguimiento no está asegurado. La pregunta de hoy es dónde cabe la PCT y qué se paga por ello.';
  const src = 'MS2 introducción (1% a 2% de IBI a 29-60 d; bacteriemia 1,1% y meningitis 0,2% en PECARN). Estados: indicación del coordinador (MS1 preprint doi 10.21203/rs.3.rs-12076628/v1, enviado; MS2 enviado/en revisión con preprint; MS3, MS4 no publicados).';
  notes(s, note, src); rec(n, '1:00', 'Apertura', 'El hilo de la charla', note, src); }
// 4 Rionegro carga
{ const s = mk('En una cohorte de Rionegro, casi 3 de cada 10 niños febriles sin foco tenían infección bacteriana grave, sobre todo urinaria'); n++;
  const big = [['137', 'niños de 0 a 36 meses con fiebre sin foco, 2015 a 2017'], ['29,9 %', 'infección bacteriana grave (41 niños; IC 95 % 22 a 38)'], ['78 %', 'de esos 41 casos fueron infección urinaria']];
  big.forEach((b, i) => { const x = 0.5 + i * 4.15;
    s.addShape(pres.ShapeType.roundRect, { x, y: 1.65, w: 3.95, h: 2.2, fill: { color: C.background2 }, line: { type: 'none' }, rectRadius: 0.1 });
    s.addText(b[0], { x: x + 0.2, y: 1.7, w: 3.55, h: 1.0, fontFace: 'Cambria', fontSize: 44, bold: true, color: C.accent1, isTextBox: true, margin: 0 });
    s.addText(b[1], { x: x + 0.2, y: 2.7, w: 3.55, h: 1.1, fontFace: 'Calibri', fontSize: 18, color: C.text1, isTextBox: true, margin: 0, valign: 'top' }); });
  s.addText(bl(['Asociados con infección bacteriana grave: PCR mayor de 80 mg/L (OR 2,79; IC 95 % 1,14 a 6,86) y días de fiebre (OR 2,56; 1,81 a 3,62).', 'Cohorte hospitalaria pequeña, de un solo ámbito. Midió PCR; no midió PCT.', 'Sus autores piden validar los resultados en otros países tropicales.'], 20), { x: 0.5, y: 4.15, w: 12.3, h: 2.3, fontFace: 'Calibri', color: C.text1, isTextBox: true, margin: 0, valign: 'top' });
  foot(s, 'Buendía Rodríguez JA, Bedoya M, Benjumea D. Turk Arch Pediatr 2022;57(6):616-620. PMID 36148668.');
  const note = 'Cohorte local de referencia, por eso la prevalencia es alta y la definición es de infección bacteriana grave, no solo invasiva. La mayoría fueron infecciones urinarias. La PCR y los días de fiebre se asociaron con el desenlace. No se midió PCT. El OR de días de fiebre es por cada día adicional: [verificar unidad en el texto completo, PMC9682842].';
  const src = 'PubMed PMID 36148668 (abstract, consultado 16/12/2026): n=137, 0-36 m, 2015-2017, 41 pacientes (29,9 %; IC 95 % 22-38), ITU 78 %, PCR >80 OR 2,79 [1,14-6,86], días de fiebre OR 2,56 [1,81-3,62]. Verificado por A2 contra PubMed.';
  notes(s, note, src); rec(n, '1:30', 'A. Efectividad', 'Rionegro: carga local', note, src); }
// 5 Bacteriemias
{ const s = mk('Seis bacteriemias ocultas entre 137 niños, incluso en vacunados; la PCR no las descartó siempre'); n++;
  const H = (t) => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.accent1 }, fontSize: 18, align: 'center' } });
  const T = (t, a) => ({ text: t, options: { fontSize: 18, align: a || 'center', color: C.text1 } });
  const rows = [['36', '18', '111', 'S. aureus'], ['15', '48', '142', 'S. epidermidis*'], ['11', '18', '73,7', 'S. pneumoniae'], ['36', '20', '3,99', 'S. pneumoniae'], ['16', '19', '4,89', 'S. pneumoniae'], ['10', '48', '9,2', 'P. oryzihabitans*']];
  s.addTable([[H('Edad (meses)'), H('Fiebre (horas)'), H('PCR (mg/L)'), H('Germen')], ...rows.map(r => r.map((t, j) => T(t, j === 3 ? 'left' : 'center')))], { x: 0.5, y: 1.65, w: 7.6, colW: [1.7, 1.8, 1.7, 2.4], border: { type: 'solid', pt: 0.75, color: 'C8D3DD' }, margin: 0.07, rowH: 0.5, objectName: 'Seis bacteriemias' });
  s.addText(bl(['6 de 137 niños; 4,4 % (cálculo propio, 6/137).', 'Fiebre de 18 a 48 horas en los seis; PCR menor de 10 mg/L en tres.', '*Dos de los seis aislamientos podrían ser contaminantes u oportunistas.', 'Sin muertes; uno requirió cuidados intensivos.'], 19), { x: 8.4, y: 1.65, w: 4.4, h: 3.8, fontFace: 'Calibri', color: C.text1, isTextBox: true, margin: 0, valign: 'top' });
  s.addShape(pres.ShapeType.roundRect, { x: 0.5, y: 5.45, w: 12.3, h: 0.95, fill: { color: 'FBEDE5' }, line: { color: C.accent3, width: 1.5 }, rectRadius: 0.06 });
  s.addText('La cohorte no midió PCT. Que un marcador más precoz habría ayudado es una hipótesis, no un hallazgo.', { x: 0.7, y: 5.5, w: 11.9, h: 0.85, fontFace: 'Calibri', fontSize: 20, bold: true, color: C.accent3, isTextBox: true, margin: 0, valign: 'middle' });
  foot(s, 'Buendía JA, Bedoya M, Benjumea-Bedoya D. Trop Doct 2022;52(4):543-546. PMID 35775135. Tabla 2 del artículo.');
  const note = 'Seis de 137 niños tuvieron bacteriemia oculta (4,4 %, cálculo mío), también niños con vacunación antineumocócica. Tres de seis tenían PCR menor de 10 mg/L. Dos de los seis aislamientos, S. epidermidis y Pseudomonas oryzihabitans, podrían ser contaminantes, así que el número verdaderamente patógeno puede ser menor. Esto no dice que la PCT las habría detectado; además la literatura muestra que la PCT detecta menos IBI con fiebre de pocas horas.';
  const src = 'PDF Trop Doct 2022 (af2bedea), Tabla 2 y Discusión: edades 36/15/11/36/16/10 m; fiebre 18/48/18/20/19/48 h; PCR 111/142/73,7/3,99/4,89/9,2; gérmenes; sin muertes, 1 UCI. 4,4 % = 6/137, cálculo de A2. Verificado por A2 contra el PDF.';
  notes(s, note, src); rec(n, '1:30', 'A. Efectividad', 'Rionegro: bacteriemias ocultas', note, src); }
// 6 Se/Sp
{ const s = mk('Sensibilidad: de los enfermos, cuántos detecto. Especificidad: de los sanos, cuántos descarto'); n++;
  s.addImage({ path: F1 + 'F5A_5.png', x: 0.5, y: 1.5, w: 8.9, h: 5.0, altText: 'Mil lactantes hipotéticos con la regla PECARN' });
  s.addText(bl(['Regla PECARN: detecta 24 de 25 infecciones invasivas.', 'A cambio, 569 de 975 lactantes sin IBI quedan en alto riesgo.', 'La PCT sola hace lo contrario: pocos falsos positivos, pero deja escapar a la mitad de las infecciones bacterianas graves.'], 19), { x: 9.6, y: 1.7, w: 3.3, h: 4.6, fontFace: 'Calibri', color: C.text1, isTextBox: true, margin: 0, valign: 'top' });
  foot(s, 'Cohorte hipotética de 1000 con la prevalencia observada en los estudios de la regla PECARN (5 estudios, 3838 lactantes, 95 casos). Cifras del manuscrito 1.');
  const note = 'Antes de los resultados, que todos lean igual estas dos palabras. En una cohorte hipotética de 1000, la regla detecta casi a todos los enfermos, pero marca como alto riesgo a más de la mitad de los sanos. La PCT sola es lo contrario.';
  const src = 'Figura F5A_5 (v1) a partir de table2_pooled_accuracy.csv de MS1 (PECARN validación IBI: Se 95,2 %, Sp 41,6 %); coincide con Tabla 2 del docx MS1 (verificado por A2). Conteos por 1000 calculados con la prevalencia de la fila.';
  notes(s, note, src); rec(n, '1:30', 'A. Efectividad', 'Cómo leer sensibilidad y especificidad', note, src); }
// 7 forest
{ const s = mk('PECARN, Step-by-Step y AAP con PCT: sensibilidad de 92 a 95 % para infección invasiva, con especificidad cercana a 50 %'); n++;
  s.addImage({ path: F1 + 'F5_forest_reglas_ibi.png', x: 0.5, y: 1.55, w: 8.8, h: 4.95, altText: 'Forest plot de las tres reglas' });
  s.addText(bl(['La mitad de los lactantes sin IBI queda en alto riesgo.', 'Intervalos amplios: el límite inferior de AAP con PCT es 80,8 %.', 'Heterogeneidad grande, sobre todo en especificidad.', '"Más de 92 %" es una estimación puntual, no una garantía.'], 19), { x: 9.5, y: 1.7, w: 3.4, h: 4.7, fontFace: 'Calibri', color: C.text1, isTextBox: true, margin: 0, valign: 'top' });
  foot(s, 'IBI = infección bacteriana invasiva. Manuscrito 1, Tabla 2.');
  const note = 'Las tres reglas detectan entre 92 y 95 % de las infecciones invasivas. El costo es la especificidad. La heterogeneidad se explica en parte por el espectro de pacientes; en los estudios FIDO la mayoría tenía aspecto tóxico o foco. Ningún estudio incluido es latinoamericano.';
  const src = 'MS1 docx Tabla 2 (verificado por A2): PECARN k=5, n=3838, 95 casos, Se 95,2 (87,7-98,2), Sp 41,6 (31,6-52,3); Step-by-Step k=3, n=3298, 107, Se 92,3 (85,4-96,1), Sp 39,0 (18,7-64,0); AAP con PCT k=2, n=11 857, 319, Se 92,9 (80,8-97,6), Sp 52,8 (41,1-64,2). Calidad: sesgo alto de selección en 11 de 15; ninguno de Latinoamérica.';
  notes(s, note, src); rec(n, '2:00', 'A. Efectividad', 'Reglas con PCT: sensibilidad y especificidad', note, src); }
// 8 PCT sola
{ const s = mk('La PCT sola no descarta infección bacteriana grave: sensibilidad de 51 %; dentro de una regla la sensibilidad sube y la especificidad baja'); n++;
  s.addImage({ path: F1 + 'F6_pct_sola_metarregresion.png', x: 0.5, y: 1.55, w: 8.8, h: 4.95, altText: 'PCT sola y metarregresión' });
  s.addText(bl(['PCT de 0,5 ng/mL o más para infección bacteriana grave: Se 50,8 %, Sp 93,5 %.', 'Dentro de una regla: OR de sensibilidad 8,4 y de especificidad 0,11.', 'Metarregresión no prespecificada: descripción, no efecto causal.'], 19), { x: 9.5, y: 1.7, w: 3.4, h: 4.7, fontFace: 'Calibri', color: C.text1, isTextBox: true, margin: 0, valign: 'top' });
  foot(s, 'Manuscrito 1, Tablas 2 y 3.');
  const note = 'La PCT sola es específica pero poco sensible, en parte porque la infección urinaria eleva menos la PCT que la bacteriemia. Dentro de una regla la sensibilidad sube y la especificidad cae en proporción similar. Esto no dice que la PCT sea superior a la PCR dentro de la ruta.';
  const src = 'MS1 docx Tabla 2 (PCT >=0,5 SBI k=2, n=904, 142 casos, Se 50,8 [31,8-69,6], Sp 93,5 [86,5-97,0]) y Tabla 3 (OR 8,36 [2,66-26,22]; 0,11 [0,06-0,20]). Verificado por A2.';
  notes(s, note, src); rec(n, '1:00', 'A. Efectividad', 'La PCT sola no descarta', note, src); }
// 9 edad
{ const s = mk('Por edad la sensibilidad es similar; en 8 a 21 días la especificidad de la ruta AAP con PCT cae a 40 %'); n++;
  s.addImage({ path: F1 + 'F7_por_edad.png', x: 0.5, y: 1.55, w: 8.8, h: 4.95, altText: 'Sensibilidad y especificidad por edad' });
  s.addText(bl(['Pocas cohortes por estrato; en varios, una sola.', 'En menores de 28 días, 4 de 66 IBI quedaron clasificadas como bajo riesgo.', 'Faltan datos de Latinoamérica.'], 19), { x: 9.5, y: 1.7, w: 3.4, h: 4.7, fontFace: 'Calibri', color: C.text1, isTextBox: true, margin: 0, valign: 'top' });
  foot(s, 'IBI = infección bacteriana invasiva. Manuscrito 1, Tabla 2.');
  const note = 'En menores de 28 días, 4 de 66 infecciones invasivas fueron clasificadas como bajo riesgo: es un punto a discutir con la familia. En 8 a 21 días la guía ya recomienda evaluación completa.';
  const src = 'MS1 docx Tabla 2 y Discusión (verificado por A2): PECARN <=28 d k=3, n=1443, 66 IBI, Se 92,9, Sp 42,7; AAP con PCT 8-21 d Se 97,1 Sp 40,1; 22-28 d Se 99,1 Sp 62,3; 29-60 d Se 92,4 Sp 63,4.';
  notes(s, note, src); rec(n, '1:00', 'A. Efectividad', 'Efecto de la edad', note, src); }
// 10 serie
{ const s = mk('El uso de PCT en niños colombianos creció de 9 recuentos en 2015 a 2018 en 2024'); n++;
  s.addImage({ path: F2 + 'M3_F1_serie_anual.png', x: 0.5, y: 1.6, w: 8.6, h: 3.73, altText: 'Recuentos anuales de niños con PCT' });
  s.addText(bl(['Datos administrativos nacionales (RIPS/SISPRO), 0 a 17 años, sin fiebre inespecífica.', 'Escalón en 2022 en todos los grupos de diagnóstico.', '2025 es provisional y puede reflejar cambios de reporte.', 'No hay una guía nacional que recomiende la PCT de rutina en el lactante febril.'], 18), { x: 9.3, y: 1.6, w: 3.6, h: 4.9, fontFace: 'Calibri', color: C.text1, isTextBox: true, margin: 0, valign: 'top' });
  foot(s, 'Manuscrito 3, no publicado. Recuentos por celda del cubo, no depurados por persona. Total 2015 a 2025: 13 156.');
  const note = 'Son recuentos administrativos, no personas únicas. 2025 es provisional y coincidió con aumento de denominadores, por eso los análisis de tendencia llegan a 2024. Los datos excluyen fiebre inespecífica (R50): no muestran el uso en lactantes febriles sin foco. La causa del escalón de 2022 no se conoce.';
  const src = 'ms3/outputs_v4/S3_share_by_year.csv (n_total por año: 9, 229, 1373, 2018, 6998; verificado por A2) y MS3_v5.docx (13 156 recuentos 2015-2025; "individual-cell counts, not de-duplicated"). La frase sobre guía nacional viene del encargo del coordinador; no encontré fuente en los archivos [verificar].';
  notes(s, note, src); rec(n, '1:30', 'B. Práctica', 'Serie anual de uso de PCT', note, src); }
// 11 dx
{ const s = mk('Entre 14 y 32 % de las PCT se asocia a bronquiolitis o infección respiratoria baja; por niño atendido, la prueba se pide más en infecciones graves'); n++;
  s.addImage({ path: F2 + 'M3_F2_uso_por_diagnostico.png', x: 0.5, y: 1.6, w: 8.6, h: 3.73, altText: 'Distribución de recuentos de PCT por diagnóstico' });
  s.addText(bl(['Bronquiolitis o IRA baja: 30,7 % de los recuentos 2015 a 2024 (14 a 32 % según especificación).', 'Tasa 2024 por 1000 atendidos: 26,3 en diagnósticos de alta plausibilidad; 2,4 en intermedios; 4,4 en bronquiolitis.', 'Uso potencialmente de bajo valor, no necesariamente inapropiado: el diagnóstico puede registrarse después de pedir la prueba.'], 18), { x: 9.3, y: 1.6, w: 3.6, h: 4.9, fontFace: 'Calibri', color: C.text1, isTextBox: true, margin: 0, valign: 'top' });
  foot(s, 'Manuscrito 3, no publicado. Barras: 2015 a 2025 (S16). Porcentaje y tasas: 2015 a 2024.');
  const note = 'Mucha PCT cae en bronquiolitis porque muchísimos niños se atienden con ese diagnóstico, no porque se pida más en cada uno. Por niño atendido, en 2024 se pidió unas 6 veces más en diagnósticos de alta plausibilidad. La guía de bronquiolitis no aconseja análisis de sangre de rutina. Es lo que ocurre sin protocolo: la implementación ya está pasando, sin evaluación.';
  const src = 'ms3/outputs_v4/S16_table1_by_group_plausibility.csv (porcentajes de barras), S11_headline_2015_2024.csv (30,69 %; rango 14,08-32,49 %), S13_rate_step_by_level.csv (tasas 2024: 26,289; 2,413; 4,37). Verificado por A2. "unas 6 veces" = 26,3/4,4 = 6,0 (cálculo de A2).';
  notes(s, note, src); rec(n, '1:30', 'B. Práctica', 'Uso por diagnóstico', note, src); }
// 12 MS2 caso base
{ const s = mk('Costo-utilidad (29 a 60 días): la ruta AAP con PCT fue la estrategia menos costosa, USD 554 por lactante'); n++;
  const H = (t, al) => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.accent1 }, fontSize: 18, align: al || 'left' } });
  const rows = [['AAP con PCT', '554', '2,4', '459', 'referencia'], ['Step-by-Step', '582', '2,1', '468', 'dominada'], ['Rochester', '584', '4,6', '562', 'dominada'], ['PECARN', '590', '1,4', '512', '91.951'], ['AAP con PCR', '609', '1,0', '574', '118.700'], ['Tratar a todos', '889', '0', '1000', '828.891']];
  s.addTable([[H('Estrategia'), H('Costo (USD)', 'right'), H('IBI no detectadas por 1000', 'right'), H('Ingresos por 1000', 'right'), H('ICER (USD/AVAC)', 'right')], ...rows.map((r, i) => r.map((t, j) => ({ text: t, options: { fontSize: 18, align: j ? 'right' : 'left', bold: i === 0, fill: { color: i === 0 ? 'DCEBDD' : 'FFFFFF' }, color: C.text1 } })))], { x: 0.5, y: 1.65, w: 8.6, colW: [2.3, 1.3, 1.9, 1.5, 1.6], border: { type: 'solid', pt: 0.75, color: 'C8D3DD' }, margin: 0.07, objectName: 'Caso base' });
  s.addText(bl(['Umbral: USD 8654 por AVAC.', 'La ventaja viene de menos ingresos, no de detectar más: AAP con PCT deja pasar más IBI que PECARN o AAP con PCR.', 'PECARN y AAP con PCR cuestan más de 10 veces el umbral por AVAC ganado.'], 18), { x: 9.3, y: 1.65, w: 3.6, h: 4.8, fontFace: 'Calibri', color: C.text1, isTextBox: true, margin: 0, valign: 'top' });
  foot(s, 'Manuscrito 2: en revisión (con preprint). Modelo; costos en USD 2026 por lactante. Cifras del Tabla 2 del manuscrito.');
  const note = 'El modelo favorece la ruta AAP con PCT por mejor especificidad y menos ingresos, no por detectar más: pierde 2,4 por 1000 frente a 1,4 y 1,0. Las estrategias más sensibles cuestan más de diez veces el umbral. Es un modelo con exactitud de pocas cohortes. El precio de la PCT pesó menos de lo esperado: el ahorro viene de ingresos evitados.';
  const src = 'MS2 docx Tabla 2 (verificado por A2): 554/582/584/590/609/889; perdidas 2,4/2,1/4,6/1,4/1,0/0; ingresos 459/468/562/512/574/1000; ICER 91 951; 118 700; 828 891. Umbral USD 8654 = 0,86 x PIB per cápita. 91 951/8654 = 10,6; 118 700/8654 = 13,7 (cálculo de A2). v1 decía 0,95 para AAP con PCR; el docx dice 1,0 (se usa 1,0).';
  notes(s, note, src); rec(n, '2:00', 'C. Implementación', 'MS2 caso base', note, src); }
// 13 MS2 especificidad
{ const s = mk('En el modelo de costo-utilidad, la conclusión depende de la especificidad de las dos rutas AAP'); n++;
  s.addImage({ path: F1 + 'F15_especificidad_y_ceac.png', x: 0.5, y: 1.55, w: 8.8, h: 4.95, altText: 'Mapa bidireccional y curva de aceptabilidad' });
  s.addText(bl(['AAP con PCT fue óptima en 32 de 36 escenarios y en 85,2 % de 3000 simulaciones.', 'Cambia si la especificidad de la ruta con PCT no supera a la de la ruta con PCR en 4 a 5 puntos; con cohortes únicas, gana la PCR.', 'Precio de PCT: preferida hasta USD 97,03 (2,1 veces el actual).'], 18), { x: 9.5, y: 1.7, w: 3.4, h: 4.7, fontFace: 'Calibri', color: C.text1, isTextBox: true, margin: 0, valign: 'top' });
  foot(s, 'Manuscrito 2: en revisión (con preprint). No equivale a decir que la PCT es costo-efectiva en general.');
  const note = 'La ventaja depende de una diferencia de especificidad que viene de un único estudio que comparó ambas rutas en los mismos lactantes (REVISE II: 63,4 % frente a 36,7 %); en la cohorte de Montreal la ruta con PCR tuvo 50,7 %. Con otros insumos gana la PCR. El valor esperado de información perfecta es bajo (USD 1,54 por lactante). No debe decirse "la PCT es costo-efectiva" en general.';
  const src = 'MS2 docx Resultados y Tabla S2 (verificado por A2): 32/36, 85,2 % (PECARN 5,1; PCR 4,7; SbS 2,9; Rochester 2,0), USD 97,03, EVPI USD 1,54, 81 % a 1 PIB y 39 % a 3 PIB. Conteo de 36 escenarios en Tabla S2: [verificar].';
  notes(s, note, src); rec(n, '2:00', 'C. Implementación', 'MS2 sensibilidad a especificidad', note, src); }
// 14 MS4 diseño
{ const s = mk('Manuscrito 4: ¿qué pasa con el gasto y con los desenlaces clínicos si se adopta la ruta AAP con PCT?'); n++;
  cards(s, [{ head: 'Qué se hizo', items: ['Análisis de impacto presupuestal desde la perspectiva del pagador (COP de 2026).', 'Cohortes anuales de 1000 lactantes de 29 a 60 días; horizontes de 1, 3 (principal) y 5 años.', 'Adopción gradual: 20, 40, 50, 55 y 60 % en cinco años.', 'Construido sobre el modelo del manuscrito 2.'] }, { head: 'Cómo leerlo', color: C.accent3, items: ['Comparador: tratar a todos (todos hospitalizados con antibiótico). Es una cota superior de uso de recursos, no la práctica actual, que no se ha medido en Colombia.', 'El gasto menor se lee siempre junto con IBI no detectadas y muertes esperadas.', 'Las muertes son valores esperados del modelo, no casos contables.'] }], 1.65, 4.8, 20);
  foot(s, 'Manuscrito 4: borrador en preparación, no publicado.');
  const note = 'El diseño responde a la pregunta del pagador, pero el comparador de tratar a todos es un extremo. Si la práctica real es menos agresiva, los números de gasto son menores. Un gasto menor nunca es un ahorro neto por sí solo: se compra con falsos negativos y con muertes esperadas.';
  const src = 'MS4_BIA_PCT_v7.docx (Resumen, Métodos) y ms4/outputs/bia/README.md; verificado por A2. Borrador con marcadores [AUTHOR TO COMPLETE] pendientes (ver decisiones del autor).';
  notes(s, note, src); rec(n, '1:00', 'C. Implementación', 'MS4: diseño y cómo leerlo', note, src); }
// 15 MS4 fig1
{ const s = mk('Frente a tratar a todos, la ruta AAP con PCT gasta menos y hospitaliza menos, y deja pasar más infecciones invasivas'); n++;
  const yb = figFull(s, 'M4_F1_consecuencias_3anios.png', 2.5, 1.45);
  s.addText('AAP con PCT, 3 años: gasto menor de COP 1.284 millones (IC 95 % 563 a 2.319), con 2,6 IBI no detectadas adicionales (1,3 a 4,4), 595 hospitalizaciones evitadas y 0,13 muertes esperadas adicionales (mediana; 0,02 a 0,35); 0,03 con mortalidad recalibrada.', { x: 0.5, y: yb + 0.05, w: 12.3, h: 0.85, fontFace: 'Calibri', fontSize: 18, color: C.text1, isTextBox: true, margin: 0, valign: 'top', bold: true });
  foot(s, 'Cohortes anuales de 1000 (3000 lactantes en 3 años), adopción media. Barras de error: IC 95 % de incertidumbre de parámetros. Manuscrito 4, borrador no publicado.', 6.72);
  const note = 'Cada fila es una alternativa frente a tratar a todos. Azul: lo que se gana en gasto y hospitalizaciones; naranja: lo que se paga en infecciones no detectadas y en muertes esperadas. En números: el gasto trienal pasa de COP 9.081 millones a 7.798 millones, unos USD 370.000 menos. Las muertes esperadas son 0,13 en la mediana, pero tres cuartas partes de esa cifra dependen de un supuesto de mortalidad por bacteriemia tardía que no tiene fuente.';
  const src = 'ms4/outputs/bia/bia_TratarATodos_menos_alternativa.csv (combinadas, CENTRAL, adopción media, 3 años; gasto 1283,6; FN -2,6125; hosp 594,6; muertes mediana PSA -0,1309 [IC -0,349; -0,023]); MS4 docx Resumen/Resultados; figura redibujada por A2 (code/fig_ms4.py, datos en figuras/M4_F1_datos.csv). 9.081,1 y 7.797,5 M COP y USD ~370 000: docx.';
  notes(s, note, src); rec(n, '2:00', 'C. Implementación', 'MS4: consecuencias a 3 años', note, src); }
// 16 MS4 fig2
{ const s = mk('Entre la ruta con PCT y la ruta con PCR, el resultado cambia según la exactitud diagnóstica que se asuma'); n++;
  const yb = figFull(s, 'M4_F2_sensibilidad_exactitud.png', 3200 / 1240, 1.45);
  s.addText('Con cohortes combinadas o REVISE II, AAP con PCT gasta menos que AAP con PCR pero deja pasar más IBI. Con cohortes individuales, AAP con PCR gasta menos y deja pasar menos IBI (0,4 frente a 3,4). Estos resultados no muestran que la PCT sea preferible a la PCR.', { x: 0.5, y: yb + 0.05, w: 12.3, h: 0.855, fontFace: 'Calibri', fontSize: 18, bold: true, color: C.text1, isTextBox: true, margin: 0, valign: 'top' });
  foot(s, 'Frente a tratar a todos, 3 años, adopción media. *Muertes: punto con supuesto mínimo de retraso (bdd = 0), extremo inferior del rango. Manuscrito 4, borrador no publicado.', 6.72);
  const note = 'Aquí está la lección de implementación: el modelo no decide entre PCT y PCR; lo decide la especificidad que se le dé. Con las tres fuentes de exactitud el orden se invierte. Por eso hace falta un estudio comparativo directo en los mismos lactantes. Y las muertes de las cohortes individuales son puntos con el supuesto mínimo, no medianas.';
  const src = 'bia_TratarATodos_menos_alternativa.csv, filas AAP+PCT y AAP+PCR, 3 años, media, MS2 original: combinadas 1283,6/1070,3 M; FN 2,61/1,05; hosp 595/468; REVISE II 1502,1/887,8; FN 2,10/1,17; hosp 682/395; individuales 1056,9/1262,6; FN 3,38/0,35; hosp 504/545; muertes punto 0,038/0,015; 0,030/0,017; 0,049/0,005. MS4 docx: "los resultados no muestran que PCT sea preferible a PCR". Verificado por A2.';
  notes(s, note, src); rec(n, '2:00', 'C. Implementación', 'MS4: sensibilidad a exactitud diagnóstica', note, src); }
// 17 MS4 frontera
{ const s = mk('Costo y muertes esperadas, juntos: ninguna estrategia es mejor en los dos ejes'); n++;
  const yb = figFull(s, 'M4_F3_frontera_costo_muertes.png', 3200 / 1240, 1.45);
  s.addText('AAP con PCT, PECARN, AAP con PCR y tratar a todos forman la frontera; Step-by-Step y Rochester quedan dominadas en este análisis. Moverse hacia la izquierda reduce el costo y aumenta las muertes esperadas.', { x: 0.5, y: yb + 0.05, w: 12.3, h: 0.855, fontFace: 'Calibri', fontSize: 18, bold: true, color: C.text1, isTextBox: true, margin: 0, valign: 'top' });
  foot(s, 'Costo por 1000 lactantes: año índice con adopción plena más secuelas a 5 años. Muertes: supuesto mínimo de retraso (bdd = 0); el rango del modelo es mayor. Manuscrito 4, borrador no publicado.', 6.72);
  const note = 'Leer costo y muertes en un solo plano evita decir "ahorro" sin consecuencias. Cada paso a la izquierda compra costo menor con más muertes esperadas. Qué precio por muerte esperada es aceptable no es una pregunta técnica; es del sistema de salud.';
  const src = 'ms4/outputs/bia/umbral_frontera_costo_muertes.csv (combinadas; original: AAP+PCT 1873,1 M y 0,0341; PECARN 1998,9 y 0,0198; AAP+PCR 2066,4 y 0,0136; tratar a todos 3039,0 y 0; recalibrada 4 %). Verificado por A2.';
  notes(s, note, src); rec(n, '2:00', 'C. Implementación', 'MS4: frontera costo-muertes', note, src); }
// 18 Rochester y limitaciones
{ s = null; }
{ const s = mk('Si la práctica actual se parece a Rochester, el gasto menor es pequeño e incierto; y el análisis tiene límites importantes'); n++;
  cards(s, [{ head: 'Rochester como escenario', items: ['AAP con PCT frente a Rochester: gasto menor de COP 110,2 millones en 3 años; el intervalo va de un aumento de 54,5 a una reducción de 343,7.', 'Probabilidad de 0,87 de costar menos.', 'Deja pasar 2,45 IBI menos que Rochester (0,09 a 5,61) y hospitaliza 112 lactantes menos; la ventaja en IBI desaparece si la sensibilidad de Rochester es 0,905 o más.'] }, { head: 'Límites', color: C.accent3, items: ['Tratar a todos es cota superior; la práctica real no está medida.', 'No incluye daño por sobretratamiento.', 'Muertes: dependen de supuestos sin fuente directa.', 'Los intervalos no recogen la heterogeneidad entre estudios.', 'Exactitud basada en pocas cohortes; la extrapolación nacional es ilustrativa.'] }], 1.65, 4.85, 19);
  foot(s, 'Manuscrito 4, borrador no publicado. Rochester: una sola cohorte de sensibilidad.');
  const note = 'Si la práctica real se parece a Rochester, el gasto menor cae a 110 millones y el signo es incierto. Los resultados absolutos de gasto no deben extrapolarse como estimación nacional; las cifras nacionales del manuscrito son ilustrativas y no las presento. Lo transferible es la lógica: quién gana y quién pierde al mover la práctica.';
  const src = 'MS4 docx Resultados (Rochester, Tabla S6) y Limitaciones; verificado por A2: 110,2 M (-54,5 a 343,7), p=0,87, 2,45 IBI menos (0,09-5,61), 112 menos ingresos, umbral Se Rochester 0,905.';
  notes(s, note, src); rec(n, '1:30', 'C. Implementación', 'MS4: Rochester y limitaciones', note, src); }
// 19 condiciones
{ const s = mk('Condiciones para implementar la ruta con PCT sin perder seguridad'); n++;
  cards(s, [{ head: 'Lo que hace falta', color: C.accent2, items: ['Un protocolo escrito de la ruta (edad, criterios clínicos, urianálisis, PCT, decisión).', 'Acceso a PCT con resultado en horas, no al día siguiente.', 'Seguimiento ambulatorio asegurado de los lactantes que no se hospitalizan.', 'Una tarifa de referencia: la PCT no tiene tarifa SOAT (precio de mercado USD 46,71).'] }, { head: 'Lo que hay que vigilar', color: C.accent3, items: ['Falsos negativos: registrar toda IBI clasificada como bajo riesgo.', 'Tiempo de fiebre: la PCT sola detecta menos IBI en las primeras horas.', 'Uso fuera de la ruta: bronquiolitis y neumonía sin indicación.', 'Auditar el uso antes de pagar más pruebas.'] }], 1.65, 4.85, 20);
  foot(s, 'Condiciones propuestas por el autor a partir de los manuscritos 1 a 4; no son un resultado medido.');
  const note = 'No digo que la PCT sea superior a la PCR: los datos no lo muestran. Digo que si un servicio adopta la ruta AAP con PCT, la seguridad depende de estas condiciones. En el manuscrito 1 el autor ya lo escribe: la reducción de punciones lumbares e ingresos exige que el resultado de PCT esté pronto y el seguimiento ambulatorio asegurado.';
  const src = 'MS1 docx Discusión, párrafo 1 (frase de implementación); MS2 (PCT sin tarifa SOAT; USD 46,71, dic 2026; "funding PCT with a reference tariff..."); MS1 (Velasco: PCT sola <40 % de IBI con fiebre <2 h). Condiciones: síntesis del autor.';
  notes(s, note, src); rec(n, '1:30', 'D. Condiciones', 'Condiciones de implementación', note, src); }
// 20 mensajes
{ const s = mk('Mensajes para la práctica: qué se puede decir hoy y qué no'); n++;
  cards(s, [{ head: 'Se puede decir', color: C.accent2, items: ['Las reglas con PCT detectan 92 a 95 % de las IBI, con especificidad cercana a 50 %; la PCT sola no descarta.', 'El uso de PCT en niños crece rápido en Colombia, también en indicaciones de poco valor.', 'Frente a tratar a todos, la ruta AAP con PCT reduce gasto y hospitalizaciones a cambio de más IBI no detectadas y muertes esperadas.'] }, { head: 'No se puede decir', color: C.accent3, items: ['Que la PCT sea mejor que la PCR.', 'Que la PCT habría detectado las bacteriemias de Rionegro.', 'Que haya un ahorro sin contar falsos negativos y muertes esperadas.', 'Que el gasto menor valga para la práctica real: el comparador es un extremo.'] }], 1.6, 4.3, 19);
  s.addText('Siguiente paso: estudio comparativo directo de las dos rutas AAP en los mismos lactantes, en Latinoamérica, con seguimiento de falsos negativos.', { x: 0.5, y: 6.05, w: 12.3, h: 0.6, fontFace: 'Calibri', fontSize: 18, italic: true, color: C.text1, isTextBox: true, margin: 0 });
  const note = 'Cierro con lo que cambia en la consulta: usar la PCT como parte de una ruta validada, con resultado rápido y seguimiento asegurado, y no como prueba aislada. Declaro de nuevo que esta fue una charla patrocinada. Quedan 2 minutos para preguntas.';
  const src = 'Síntesis de diapositivas 6 a 19.';
  notes(s, note, src); rec(n, '1:00 + 2:00 preguntas', 'D. Condiciones', 'Mensajes finales', note, src); }
// 21 Anexo
{ const s = mk('Anexo de respaldo (no publicado): la difusión de la PCT entre enfermedades infecciosas pediátricas'); n++;
  s.addText(bl(['Análisis RIPS 2015 a 2024 en cinco enfermedades: 5763 pruebas de PCT; neumonía e infección urinaria suman 85,1 %.', 'El uso crece en todas; el crecimiento anual ajustado va de 34 % (sepsis) a 88 % (infección urinaria).', 'Escalón de 2021 a 2023: 264, 1156 y 2053 pruebas.', 'Hipótesis del autor: la tecnología se expande desde enfermedades graves hacia nuevas indicaciones. No es un resultado.', 'No incluye fiebre sin foco.'], 19), { x: 0.9, y: 1.7, w: 11.5, h: 4.4, fontFace: 'Calibri', color: C.text1, isTextBox: true, margin: 0, valign: 'top' });
  foot(s, 'Manuscrito en preparación, no publicado. Unidad: pruebas; no comparable con los recuentos del manuscrito 3.');
  const note = 'Diapositiva de respaldo, fuera del flujo principal; solo si hay preguntas sobre difusión del uso. Es un análisis exploratorio, no atribuir a COVID ni a guías.';
  const src = 'ultimo_manuscrito_en_preparacion.docx (encabezado y secciones 1; verificado por A1; A2 revisó extracción). Neumonía (3705 procedimientos; razón de tasas viral/bacteriana 2,07) queda solo en notas, sin diapositiva.';
  notes(s, note, src); rec(n, 'respaldo', 'Anexo', 'Respaldo: difusión de la PCT (no publicado)', note, src); }
(async () => { await pres.writeFile({ fileName: '/home/claude/pct-program/deck/v2/Charla_PCT_v2.pptx' }); await applyTheme('/home/claude/pct-program/deck/v2/Charla_PCT_v2.pptx', THEME);
  fs.writeFileSync('/tmp/v/guion_slides.json', JSON.stringify(GUION)); console.log('ok', n); })();
