const pptxgen = require('pptxgenjs');
const fs = require('fs');
const SK = '/root/.claude/skills/synced/b648eff6-6d0c-469d-b7a0-52de37364a1a_60da5538-5330-41ed-baf9-eac0b766ad3a/pptx';
const { applyTheme } = require(SK + '/scripts/apply_theme.js');
const F2 = '/home/claude/pct-program/deck/v4/figuras/', F1 = F2;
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
function rec(n, time, block, title, note, src, todo) { GUION.push({ n, time, block, title, note, src, todo: todo || '' }); }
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
function img(s, file, x, y, w, ar) { const h = w / ar; s.addImage({ path: F2 + file, x, y, w, h, altText: file }); return y + h; }
function txt(s, t, x, y, w, h, sz, o = {}) { s.addText(t, Object.assign({ x, y, w, h, fontFace: 'Calibri', fontSize: sz, color: C.text1, isTextBox: true, margin: 0, valign: 'top' }, o)); }
let n = 0;
const STATUS = 'Manuscrito 1: preprint en Research Square (doi 10.21203/rs.3.rs-12076628/v1). Manuscrito 2: en revisión, con preprint. Manuscritos 3 y 4: no publicados.';
// 1 Portada
{ const s = pres.addSlide({ masterName: 'PORTADA' }); n++;
  s.addText('Procalcitonina en el lactante febril sin foco: de la efectividad a la implementación', { placeholder: 'title' });
  s.addText([{ text: 'Jefferson Buendía, MD, MSc, PhD', options: { bold: true, breakLine: true } }, { text: 'Universidad de Antioquia · IETS', options: { breakLine: true } }, { text: '17 de diciembre de 2026' }], { x: 0.9, y: 4.6, w: 11, h: 1.5, fontFace: 'Calibri', fontSize: 20, color: C.accent5, isTextBox: true, margin: 0, valign: 'top' });
  const note = 'Cuatro pasos: qué sabemos del desempeño diagnóstico de las reglas con PCT, qué ocurre en la práctica colombiana, qué dicen los modelos económicos y de impacto presupuestal sobre adoptarlas y qué condiciones harían falta para implementarlas. Gran parte son análisis propios y diré el estado de cada manuscrito.';
  const src = 'PROJECT.md (fecha, duración, idioma).'; notes(s, note, src); rec(n, '0:30', 'Apertura', 'Título', note, src, 'Afiliaciones: se muestran UdeA e IETS (con la salvedad de la diapositiva 2), por decisión del coordinador.'); }
// 2 Conflictos
{ const s = mk('Declaración de conflictos de interés'); n++;
  txt(s, bl(['La charla está patrocinada por Thermo Fisher Scientific, fabricante de pruebas de procalcitonina.', 'No hubo honorarios y el patrocinador no tuvo participación en el contenido, que es del autor.', 'El autor declara no tener conflictos de interés.', 'Las opiniones son del autor y no representan al IETS.'], 20), 0.9, 1.7, 11.5, 4.8, 20);
  const note = 'Declaro primero el patrocinio. Por eso mostraré también lo que la prueba no hace y los resultados que dependen de supuestos.';
  const src = 'Decisión previa del autor (13/12/2026) de mantener la diapositiva; declaración del autor (16/12/2026): sin honorarios, sin participación del patrocinador en el contenido, sin conflictos de interés.'; notes(s, note, src);
  rec(n, '1:00', 'Apertura', 'Declaración de conflictos de interés', note, src, 'Resuelto por el autor (16/12/2026): sin honorarios, sin participación del patrocinador en el contenido y sin conflictos de interés. Decisión del autor: valorar si MS1, MS2 y MS4 deben mencionar el patrocinio de la charla (MS3 v5 ya propone declararlo).'); }
// 3 Hilo
{ const s = mk('El hilo de la charla: de la efectividad a la implementación'); n++;
  const steps = [['A. Efectividad', 'Desempeño diagnóstico de las reglas con PCT y carga local de infección bacteriana grave.', C.accent1], ['B. Práctica en Colombia', 'Cómo se usa hoy la PCT en niños. Sin guía nacional ni uso rutinario.', C.accent4], ['C. Adopción: costos y consecuencias', 'Costo-utilidad e impacto presupuestal de la ruta AAP con PCT, con sus consecuencias clínicas.', C.accent2], ['D. Implementación: lo que falta medir', 'Condiciones para que funcione y qué no se puede afirmar.', C.accent3]];
  steps.forEach((t, i) => { const x = 0.5 + i * 3.14;
    s.addShape(pres.ShapeType.roundRect, { x, y: 1.6, w: 2.95, h: 3.0, fill: { color: C.background2 }, line: { color: t[2], width: 2.5 }, rectRadius: 0.08 });
    txt(s, t[0], x + 0.15, 1.7, 2.65, 0.9, 20, { fontFace: 'Cambria', bold: true, color: t[2] });
    txt(s, t[1], x + 0.15, 2.65, 2.65, 1.9, 18); });
  txt(s, [{ text: 'Efectividad, en esta charla: desempeño diagnóstico de las reglas (lo que mide el manuscrito 1). ', options: { bold: true } }, { text: 'Adopción: costos y consecuencias. Implementación: condiciones que aún no se han medido.' }], 0.5, 4.85, 12.3, 1.0, 19);
  txt(s, 'Lactante febril sin foco: 0 a 90 días en el manuscrito 1; 29 a 60 días en los manuscritos 2 y 4. Entre 1 % y 2 % de los de 29 a 60 días tiene infección bacteriana invasiva (IBI).', 0.5, 5.9, 12.3, 0.7, 18);
  foot(s, STATUS);
  const note = 'La cadena completa sería: exactitud diagnóstica, efectividad clínica (que no tiene ensayos de desenlaces en este tema), eficiencia, implementación. Hoy cubro los dos extremos con datos propios y reconozco que la implementación medida no existe todavía. Efectividad no es implementación: una regla puede detectar la mayoría de las IBI y no ser adoptable si cuesta ingresos, si el resultado no llega a tiempo o si el seguimiento no está asegurado.';
  const src = 'MS2 introducción (1 % a 2 % de IBI a 29-60 d). Estados: indicación del coordinador. Revisión editorial R1 (M9).'; notes(s, note, src); rec(n, '1:00', 'Apertura', 'El hilo de la charla', note, src); }
// 4 Rionegro
{ const s = mk('Rionegro: carga local de infección bacteriana grave y de hemocultivos positivos en niños febriles sin foco'); n++;
  const big = [['137', 'niños de 0 a 36 meses, 2015-2017'], ['29,9 %', 'infección bacteriana grave (41; IC 95 % 22-38)'], ['6 de 137', 'hemocultivos positivos (4,4 %, cálculo)']];
  big.forEach((b, i) => { const x = 0.5 + i * 4.15;
    s.addShape(pres.ShapeType.roundRect, { x, y: 1.5, w: 3.95, h: 1.35, fill: { color: C.background2 }, line: { type: 'none' }, rectRadius: 0.1 });
    txt(s, b[0], x + 0.2, 1.52, 3.55, 0.65, 32, { fontFace: 'Cambria', bold: true, color: C.accent1 });
    txt(s, b[1], x + 0.2, 2.15, 3.55, 0.7, 18); });
  const H = (t) => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.accent1 }, fontSize: 16, align: 'center' } });
  const T = (t, a) => ({ text: t, options: { fontSize: 16, align: a || 'center', color: C.text1 } });
  const rows = [['36', '18', '111', 'S. aureus'], ['15', '48', '142', 'S. epidermidis*'], ['11', '18', '73,7', 'S. pneumoniae'], ['36', '20', '3,99', 'S. pneumoniae'], ['16', '19', '4,89', 'S. pneumoniae'], ['10', '48', '9,2', 'P. oryzihabitans*']];
  s.addTable([[H('Edad (meses)'), H('Fiebre (h)'), H('PCR (mg/L)'), H('Germen')], ...rows.map(r => r.map((t, j) => T(t, j === 3 ? 'left' : 'center')))], { x: 0.5, y: 3.0, w: 6.8, colW: [1.6, 1.4, 1.6, 2.2], border: { type: 'solid', pt: 0.75, color: 'C8D3DD' }, margin: 0.05, rowH: 0.36, objectName: 'Seis hemocultivos positivos' });
  txt(s, bl(['Asociados con IBG: PCR mayor de 80 mg/L (OR 2,79; 1,14 a 6,86) y días de fiebre (OR 2,56; 1,81 a 3,62).', 'Fiebre de 18 a 48 h en los seis; PCR menor de 10 mg/L en tres. Sin muertes.', '*Posibles contaminantes (2 de 6).'], 18), 7.6, 3.0, 5.2, 2.7, 18);
  s.addShape(pres.ShapeType.roundRect, { x: 0.5, y: 5.75, w: 12.3, h: 0.85, fill: { color: 'FBEDE5' }, line: { color: C.accent3, width: 1.5 }, rectRadius: 0.06 });
  txt(s, 'Midió PCR, no PCT: que la PCT habría ayudado es una hipótesis. Es infección bacteriana grave (IBG), no IBI, en niños de 0 a 36 meses.', 0.7, 5.8, 11.9, 0.75, 18, { bold: true, color: C.accent3, valign: 'middle' });
  foot(s, 'Buendía Rodríguez JA et al. Turk Arch Pediatr 2022 (PMID 36148668); Buendía JA et al. Trop Doct 2022 (PMID 35775135), Tabla 2.', 6.68);
  const note = 'Cohorte local de referencia: por eso la prevalencia es alta y la definición es de infección bacteriana grave, no solo invasiva; la mayoría fueron urinarias. Seis hemocultivos positivos de 137 (4,4 %, cálculo mío), también en niños con vacunación antineumocócica. Dos de los seis, S. epidermidis y P. oryzihabitans, podrían ser contaminantes, así que el número patógeno puede ser de cuatro a seis. Esto no dice que la PCT las habría detectado.';
  const src = 'PubMed 36148668 (abstract): n=137, 0-36 m, 2015-2017, 41 (29,9 %; IC 22-38), ITU 78 %, OR 2,79 [1,14-6,86] y 2,56 [1,81-3,62]. PDF Trop Doct (af2bedea) Tabla 2 y p. 546. 4,4 % = 6/137. Verificado por A2.'; notes(s, note, src);
  rec(n, '2:00', 'A. Efectividad', 'Rionegro (fusión de las diapositivas 4 y 5 de v2)', note, src, 'Unidad del OR de días de fiebre (por día) y definición de IBG: confirmar en el texto completo PMC9682842. "Cohorte local" en lugar de "hospitalaria de un solo ámbito" (no consta en el abstract).'); }
// 5 Se/Sp
{ const s = mk('Sensibilidad: de los enfermos, cuántos detecto. Especificidad: de los sanos, cuántos descarto'); n++;
  img(s, 'R1_puntos.png', 0.5, 1.3, 12.3, 12.3 / 4.9);
  txt(s, 'PCT sola: sensibilidad de 83,3 % para IBI (un estudio, 6 casos) y de 50,8 % para infección bacteriana grave: deja escapar a la mitad.', 0.5, 6.3, 12.3, 0.7, 18);
  const note = 'Antes de los resultados, que todos lean igual estas dos palabras. En una cohorte hipotética de 1000, la regla PECARN detecta casi a todos los enfermos con IBI, pero marca como alto riesgo a más de la mitad de los sanos. Cuidado con los desenlaces: PECARN se refiere a IBI; el 50,8 % de la PCT sola es para infección bacteriana grave, que incluye la urinaria.';
  const src = 'MS1 Tabla 2 (PECARN validación IBI: k=5, n=3838, 95 casos, Se 95,2, Sp 41,6; PCT sola IBI Se 83,3 [36,9-97,7], 1 estudio, 6 casos; PCT >=0,5 SBI Se 50,8). Conteos por 1000 calculados con la prevalencia (24,75/1000). Figura redibujada (code/fig_v3.py).'; notes(s, note, src); rec(n, '1:30', 'A. Efectividad', 'Cómo leer sensibilidad y especificidad', note, src); }
// 6 Reglas
{ const s = mk('Reglas con PCT: sensibilidad de 92 a 95 % para infección invasiva y especificidad de 39 a 53 %'); n++;
  img(s, 'R2_forest_reglas.png', 0.5, 1.4, 12.3, 12.3 / 3.9);
  txt(s, bl(['Límite inferior de AAP con PCT: 80,8 %. Ningún estudio es latinoamericano.', 'Ruta con PCR (fuera de este metaanálisis): Montreal, 38 de 38 IBI detectadas, especificidad 50,7 %. REVISE II (mismos lactantes de 29 a 60 días): especificidad 36,7 % con PCR y 63,4 % con PCT.'], 18), 0.5, 5.3, 12.3, 1.5, 18);
  foot(s, 'Manuscrito 1, Tabla 2. IBI = infección bacteriana invasiva.', 6.95);
  const note = 'Las reglas detectan entre 92 y 95 % de las IBI; el costo es la especificidad. "Más de 92 %" es una estimación puntual, no una garantía. Para que la comparación sea simétrica: la ruta con PCR también se ha evaluado, y el único estudio que comparó ambas rutas en los mismos lactantes, REVISE II, encontró mayor especificidad con PCT (63,4 % frente a 36,7 %); en Montreal la ruta con PCR no perdió ninguna IBI. Esta charla no afirma que la PCT sea superior a la PCR.';
  const src = 'MS1 Tabla 2 (verificado por A2) y Discusión; MS2 Discusión (Montreal 50,7 %; REVISE II 36,7 % frente a 63,4 %); MS4 Tabla S5A (Montreal 38/38).'; notes(s, note, src); rec(n, '2:00', 'A. Efectividad', 'Reglas con PCT y ruta con PCR', note, src); }
// 7 PCT sola
{ const s = mk('La PCT sola no descarta infección bacteriana grave: dentro de una regla sube la sensibilidad y baja la especificidad'); n++;
  img(s, 'R3_pct_sola.png', 0.5, 1.5, 12.3, 12.3 / 4.0);
  txt(s, bl(['PCT sola, 2 estudios, 904 niños, 142 casos. La metarregresión no era prespecificada: es descripción, no efecto causal.', 'Dentro de las reglas, la sensibilidad se multiplica por 8,4 y la especificidad se reduce a una décima.'], 18), 0.5, 5.65, 12.3, 1.2, 18);
  const note = 'La PCT sola es específica y poco sensible para infección bacteriana grave, en parte porque la infección urinaria eleva menos la PCT que la bacteriemia. Dentro de una regla, la sensibilidad sube y la especificidad cae en proporción similar.';
  const src = 'MS1 Tablas 2 y 3 (PCT >=0,5 SBI k=2, n=904, 142; Se 50,8 [31,8-69,6]; Sp 93,5 [86,5-97,0]; OR 8,36 [2,66-26,22]; 0,11 [0,06-0,20]). Verificado por A2.'; notes(s, note, src); rec(n, '1:00', 'A. Efectividad', 'La PCT sola no descarta', note, src); }
// 8 Serie
{ const s = mk('El uso de PCT en niños creció de 9 recuentos en 2015 a 2.018 en 2024'); n++;
  img(s, 'M3_F1_serie_anual.png', 0.5, 1.55, 8.4, 8.4 / 4.4);
  txt(s, bl(['Datos nacionales RIPS/SISPRO, 0 a 17 años.', 'Escalón en 2022 en todos los grupos. 2025, provisional, no se muestra.', 'Fiebre inespecífica (R50), menores de 1 año: 128 recuentos en 2024; 426 en 2015-2024.', 'Sin guía nacional ni uso rutinario: juicio del autor.'], 18), 9.1, 1.55, 3.8, 4.9, 18);
  foot(s, 'Manuscrito 3, no publicado. Recuentos por celda del cubo, no depurados por persona.');
  const note = 'Son recuentos administrativos, no personas únicas. 2025 es provisional y coincidió con un aumento de denominadores, por eso los análisis de tendencia llegan a 2024. Los datos principales excluyen fiebre inespecífica; los recuentos de R50 en menores de un año son el dato nacional más cercano al lactante febril sin foco y son pequeños comparados con el total. La causa del escalón de 2022 no se conoce. Que no haya guía nacional ni uso rutinario es mi experiencia y juicio, no un hallazgo.';
  const src = 'ms3/outputs_v4/S3_share_by_year.csv (9, 229, 1373, 2018 en 2015, 2019, 2022, 2024); S12_R50_share_infants.csv (n_R50_lt1: 128 en 2024; suma 2015-2024 = 426); MS3_v5.docx. Verificado por A2.'; notes(s, note, src); rec(n, '1:30', 'B. Práctica', 'Serie anual de uso de PCT', note, src, 'La frase "sin guía nacional ni uso rutinario" se presenta como experiencia y juicio del autor (decisión del coordinador); sin fuente.'); }
// 9 dx
{ const s = mk('Casi un tercio de los recuentos de PCT se asocia a bronquiolitis o IRA baja (30,7 %; rango de 14 a 32 %)'); n++;
  img(s, 'M3_F2_uso_por_diagnostico.png', 0.5, 1.55, 8.4, 8.4 / 4.4);
  txt(s, bl(['Tasa 2024 por 1.000 atendidos: 26,3 en alta plausibilidad, 2,4 en intermedia, 4,4 en bronquiolitis.', 'Por niño atendido se pide unas 6 veces más en infecciones graves.', 'Uso potencialmente de bajo valor, no necesariamente inapropiado.'], 18), 9.1, 1.55, 3.8, 4.9, 18);
  foot(s, 'Manuscrito 3, no publicado. Barras: 2015 a 2025 (con 2025 provisional, bronquiolitis 33,5 %); la cifra del título es de 2015 a 2024.');
  const note = 'Mucha PCT cae en bronquiolitis porque muchísimos niños se atienden con ese diagnóstico, no porque se pida más en cada uno. La guía de bronquiolitis no aconseja análisis de sangre de rutina. Es lo que ocurre sin protocolo: el uso ya se está difundiendo sin evaluación.';
  const src = 'ms3/outputs_v4/S11_headline_2015_2024.csv (30,69 %; 14,08-32,49 %), S16 (barras 2015-2025), S13_rate_step_by_level.csv (26,289; 2,413; 4,37; 26,3/4,4 = 6,0). Verificado por A2.'; notes(s, note, src); rec(n, '1:30', 'B. Práctica', 'Uso por diagnóstico', note, src); }
// 10 Antecedentes
{ const s = mk('Antecedentes propios: dos modelos económicos previos llegaron a conclusiones distintas'); n++;
  const H = (t) => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.accent1 }, fontSize: 18 } });
  const T = (t) => ({ text: t, options: { fontSize: 18, color: C.text1, valign: 'top' } });
  s.addTable([[H('Estudio'), H('Diseño'), H('Resultado principal')], [T('Biomédica 2016 (PMID 27869388)'), T('Árbol de decisión, 10.000 niños hipotéticos, 4 estrategias; Argentina'), T('Rochester más PCR fue la más costo-efectiva (USD 784 por caso correctamente diagnosticado; Rochester más PCT, 839). Con probabilidad de infección bacteriana grave de 14 % o menos, la mejor fue la observación.')], [T('BMC Pediatr 2022 (PMID 35473509)'), T('Monte Carlo, 10.000 pacientes de 1 a 3 meses, tercer pagador; Colombia'), T('Casos correctamente diagnosticados: PCT 79 %, PCR 75 %, Rochester 68 %. Costo por paciente: PCT USD 645, PCR 653, Rochester 804; la PCT dominó.')]], { x: 0.5, y: 1.7, w: 12.3, colW: [2.7, 3.6, 6.0], border: { type: 'solid', pt: 0.75, color: 'C8D3DD' }, margin: 0.1, objectName: 'Modelos previos' });
  txt(s, 'Ninguno de los dos evaluó las reglas actuales ni calculó años de vida; son antecedentes, no la respuesta.', 0.5, 5.7, 12.3, 0.8, 19, { italic: true });
  foot(s, 'Según PubMed, resúmenes de los artículos. Los dos son del autor.');
  const note = 'Estos modelos son míos y no coinciden: el de Biomédica es argentino y favorece Rochester más PCR; el colombiano de 2022 favorece la PCT. Los supuestos de precio, exactitud y comparador son distintos. Los dos usan casos correctamente diagnosticados, no años de vida ajustados por calidad. La razón de la diferencia es una inferencia mía.';
  const src = 'PubMed 27869388 y 35473509 (abstracts, consultados por A2 el 16/12/2026). Se omiten los IC 95 % del abstract de BMC Pediatr (aparecen invertidos).'; notes(s, note, src); rec(n, '1:00', 'C. Adopción', 'Antecedentes económicos propios', note, src, 'Los IC invertidos del abstract de BMC Pediatr siguen sin corregir (no se muestran). Biomédica: población del abstract "menores de 2 años" frente a conclusión "1 a 3 meses".'); }
// 11 MS2
{ const s = mk('La ruta AAP con PCT fue la menos costosa (USD 554 por lactante), con 1,0 a 1,4 IBI más sin detectar por 1.000 que PECARN o AAP con PCR'); n++;
  const H = (t, al) => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.accent1 }, fontSize: 16, align: al || 'left' } });
  const rows = [['AAP con PCT', '554', '2,4', '0,39', '459', 'menor costo'], ['Step-by-Step', '582', '2,1', '0,39', '468', 'dom. extendida'], ['Rochester', '584', '4,6', '0,43', '562', 'dominada'], ['PECARN', '590', '1,4', '0,38', '512', '91.951'], ['AAP con PCR', '609', '1,0', '0,37', '574', '118.700'], ['Tratar a todos', '889', '0', '0,36', '1.000', '828.891']];
  s.addTable([[H('Estrategia'), H('Costo (USD)', 'right'), H('IBI sin detectar /1.000', 'right'), H('Muertes /1.000', 'right'), H('Ingresos /1.000', 'right'), H('ICER (USD/AVAC)', 'right')], ...rows.map((r, i) => r.map((t, j) => ({ text: t, options: { fontSize: 17, align: j ? 'right' : 'left', bold: i === 0, fill: { color: i === 0 ? 'DCEBDD' : 'FFFFFF' }, color: C.text1 } })))], { x: 0.5, y: 1.65, w: 8.7, colW: [2.0, 1.1, 1.5, 1.2, 1.2, 1.7], border: { type: 'solid', pt: 0.75, color: 'C8D3DD' }, margin: 0.06, objectName: 'Caso base' });
  txt(s, 'ICER frente a la estrategia no dominada previa: PECARN frente a AAP con PCT; AAP con PCR frente a PECARN; tratar a todos frente a AAP con PCR.', 0.5, 5.15, 8.7, 0.95, 18);
  txt(s, bl(['Umbral: USD 8.654 por AVAC; PECARN y AAP con PCR lo superan más de 10 veces.', 'La ventaja viene de menos ingresos, no de detectar más.', 'Modelo: AAP con PCT con Se 90,5 % y Sp 55,2 %; MS1: 92,9 % y 52,8 % (otros datos).'], 18), 9.4, 1.65, 3.5, 4.9, 18);
  foot(s, 'Manuscrito 2: en revisión, con preprint. Modelo; USD de 2026 por lactante; 29 a 60 días. Tabla 2 del manuscrito.');
  const note = 'El modelo favorece la ruta AAP con PCT por mejor especificidad y menos ingresos, no por detectar más: deja pasar 2,4 por 1000 frente a 1,4 y 1,0. Las muertes por 1000 van de 0,39 a 0,36 en el modelo; la diferencia es pequeña y hay que leerla con el costo. Las estrategias más sensibles superan diez veces el umbral por AVAC. El precio de la PCT pesó menos de lo esperado: lo que decide son los ingresos evitados. Step-by-Step está en dominancia extendida, no simplemente dominada.';
  const src = 'MS2 Tabla 2 (verificado por A2): 554/582/584/590/609/889; 2,4/2,1/4,6/1,4/1,0/0; muertes 0,39/0,39/0,43/0,38/0,37/0,36; ingresos 459/468/562/512/574/1000; ICER; 91.951/8.654 = 10,6; 118.700/8.654 = 13,7. MS4 Tabla S5A (Se 0,905, Sp 0,552).'; notes(s, note, src);
  rec(n, '2:00', 'C. Adopción', 'Costo-utilidad de MS2', note, src, '[VERIFICAR: autor] razón de la diferencia entre la exactitud de AAP con PCT del modelo (Se 90,5 / Sp 55,2; combinación de Velasco y REVISE II, 162 IBI / 8.172) y la de MS1 (92,9 / 52,8; k=2, 319 IBI / 11.857): parecen conjuntos de datos y definiciones de desenlace distintos; confirmar antes de responder preguntas.'); }
// 12 MS2 especificidad
{ const s = mk('En el modelo, la conclusión depende de la especificidad de las dos rutas AAP; con una cohorte única gana la ruta con PCR'); n++;
  img(s, 'R5_especificidad_ceac.png', 0.5, 1.4, 11.5, 11.5 / 4.9);
  txt(s, 'AAP con PCT, óptima en 32 de 36 escenarios y en 85,2 % de 3.000 simulaciones. REVISE II (mismos lactantes): especificidad 63,4 % con PCT y 36,7 % con PCR. Montreal, ruta con PCR: 38 de 38 IBI, especificidad 50,7 %.', 0.5, 6.05, 12.3, 0.95, 18);
  const note = 'La ventaja depende de una diferencia de especificidad que viene de un único estudio que comparó ambas rutas en los mismos lactantes. Con otros insumos gana la PCR. El valor esperado de información perfecta es bajo (USD 1,54 por lactante). No debe decirse "la PCT es costo-efectiva" en general. De los 36 escenarios, 8 varían el precio de la PCT, así que "32 de 36" pesa menos de lo que parece. El umbral colombiano de 0,86 PIB corresponde a 85 % en la curva.';
  const src = 'MS2 Resultados y Tabla S2; ms2_outputs/fig3_ceac.csv (85,3 % a USD 8.654), fig2_two_way_optimal_index.csv; MS4 Tabla S5A (Sp individuales: PCT 0,467; PCR 0,507). Figura redibujada.'; notes(s, note, src); rec(n, '2:00', 'C. Adopción', 'MS2: dependencia de la especificidad', note, src, 'Conteo exacto de las 36 filas de la Tabla S2 (el revisor R1 lo confirmó: 36).'); }
// 13 MS4 consecuencias
{ const s = mk('Frente a tratar a todos, la ruta AAP con PCT gasta y hospitaliza menos, y deja pasar más IBI y más muertes esperadas'); n++;
  txt(s, 'Manuscrito 4, análisis en desarrollo, no publicado. Pagador, COP de 2026; 3.000 lactantes de 29 a 60 días en 3 años, adopción media; comparador: tratar a todos (cota superior, no la práctica actual).', 0.5, 1.5, 12.3, 0.7, 18, { color: C.accent4 });
  img(s, 'M4_F1_consecuencias_3anios.png', 0.5, 2.2, 12.3, 12.3 / 4.0);
  txt(s, 'AAP con PCT: COP 1.284 millones menos, 595 ingresos menos, 2,6 IBI no detectadas y 0,03 a 0,13 muertes por tratamiento tardío más. De ~1.100 manejados con la ruta: 2,4 IBI y 541 ingresos menos por 1.000.', 0.5, 6.25, 12.3, 0.75, 18, { bold: true });
  const note = 'Cada fila es una alternativa frente a tratar a todos. Azul: lo que se gana en gasto y hospitalizaciones; naranja: lo que se paga en IBI no detectadas y en muertes esperadas por tratamiento tardío. Denominador: con adopción de 20, 40 y 50 % en los tres años, unos 1.100 de los 3.000 lactantes se manejan con la ruta; por eso 2,6 equivale a 2,4 por 1.000 manejados. El gasto trienal pasa de COP 9.081 a 7.798 millones, unos USD 370.000 menos. Las muertes son valores esperados del modelo y dependen en buena parte de un supuesto de mortalidad por bacteriemia tardía sin fuente directa; nunca se leen sin las IBI no detectadas.';
  const src = 'ms4/outputs/bia/bia_TratarATodos_menos_alternativa.csv (combinadas, CENTRAL, media, 3 años): gasto 1283,6 [562,9; 2318,5]; hosp 594,6; FN -2,6125 [-4,40; -1,31]; muertes mediana PSA 0,131 [0,023; 0,349], recalibrada 0,0335. 2,6125 = 2,375 x 1,1 y 594,6 = 541 x 1,1 (R1, recalculado por A2). MS4 docx Resumen. Figura redibujada.'; notes(s, note, src);
  rec(n, '2:30', 'C. Adopción', 'MS4: diseño y consecuencias a 3 años (fusión de 14 y 15 de v2)', note, src, 'Denominador: se explican los 3.000 y los ~1.100 manejados y se da la equivalencia por 1.000 manejados. Rótulo del encabezado de la Tabla 2 de MS4 ("per 1,000 febrile infants") debe corregirse en el manuscrito (R1 menor 17).'); }
// 14 MS4 exactitud
{ const s = mk('Entre la ruta con PCT y la ruta con PCR, el resultado cambia con la exactitud diagnóstica que se asuma'); n++;
  img(s, 'M4_F2_sensibilidad_exactitud.png', 0.5, 1.4, 12.3, 12.3 / 4.4);
  txt(s, 'Combinadas o REVISE II: AAP con PCT gasta menos que AAP con PCR y deja pasar más IBI. Individuales: AAP con PCR gasta menos y deja pasar menos IBI. Las muertes siguen el orden de las IBI. Estos resultados no muestran que la PCT sea preferible a la PCR.', 0.5, 5.75, 12.3, 0.95, 18, { bold: true });
  txt(s, '† Escenario: la sensibilidad 77/78 de la ruta con PCR en este conjunto no tiene origen trazable (Montreal publica 38/38) y los conteos de PCT no se reverificaron. Frente a tratar a todos, 3 años, adopción media. Manuscrito 4, no publicado.', 0.5, 6.75, 11.7, 0.5, 12, { color: C.accent4 });
  const note = 'Aquí está la lección de implementación: el modelo no decide entre PCT y PCR; lo decide la especificidad que se le dé. Con tres fuentes de exactitud el orden se invierte. Falta un estudio comparativo directo en los mismos lactantes. No muestro el panel de muertes porque solo hay intervalos de incertidumbre para las cohortes combinadas; el orden de las muertes sigue al de las IBI no detectadas.';
  const src = 'bia_TratarATodos_menos_alternativa.csv (AAP+PCT y AAP+PCR, 3 años, media, MS2 original): combinadas 1283,6/1070,3; REVISE II 1502,1/887,8; individuales 1056,9/1262,6; FN 2,61/1,05; 2,10/1,17; 3,38/0,35; hosp 595/468; 682/395; 504/545. MS4 Tabla S5A. Revisión R1 (M4).'; notes(s, note, src); rec(n, '1:30', 'C. Adopción', 'MS4: sensibilidad a la exactitud diagnóstica', note, src, 'Se retiró el panel de muertes (decisión del coordinador). Sensibilidad 77/78 de la ruta con PCR: sin fuente trazable (Tabla S5A de MS4); resolver o dejar como escenario.'); }
// 15 frontera
{ const s = mk('Costo y muertes por tratamiento tardío, juntos: ninguna estrategia es mejor en los dos ejes'); n++;
  img(s, 'M4_F3_frontera_costo_muertes.png', 0.5, 1.5, 8.0, 8.0 / 4.5);
  txt(s, bl(['Frontera: AAP con PCT, PECARN, AAP con PCR y tratar a todos. Step-by-Step (dominancia extendida) y Rochester, dominadas.', 'Ir a la izquierda: menos costo, más muertes esperadas.', 'Muertes: cota inferior (bdd = 0); la mediana del PSA equivale a 0,03 a 0,12 por 1.000 manejados.', 'El orden lo determinan las IBI no detectadas.'], 18), 8.7, 1.5, 4.2, 5.0, 18);
  foot(s, 'Costo por 1.000 lactantes: año índice con adopción plena más secuelas a 5 años (escala distinta de la diapositiva 13). Manuscrito 4, no publicado.');
  const note = 'Leer costo y muertes en un solo plano evita decir "ahorro" sin consecuencias. Pasar de AAP con PCT a PECARN cuesta unos COP 8.760 millones por muerte esperada evitada (cota inferior de muertes, unos USD 2,5 millones). Qué precio por muerte esperada es aceptable no es una pregunta técnica sino del sistema de salud.';
  const src = 'ms4/outputs/bia/umbral_frontera_costo_muertes.csv (combinadas, original: AAP+PCT 1873,1 M y 0,0341; PECARN 1998,9 y 0,0198; AAP+PCR 2066,4 y 0,0136; tratar a todos 3039,0 y 0). 125,84/0,014366 = 8.760 (cálculo del revisor R1, verificado por A2).'; notes(s, note, src); rec(n, '1:30', 'C. Adopción', 'MS4: frontera costo-muertes', note, src); }
// 16 Rochester
{ const s = mk('Si la práctica actual se parece a Rochester, el gasto menor es pequeño e incierto; y el análisis tiene límites importantes'); n++;
  cards(s, [{ head: 'Rochester como escenario', items: ['AAP con PCT frente a Rochester: gasto menor de COP 110,2 millones en 3 años; el intervalo va de un aumento de 54,5 a una reducción de 343,7. Probabilidad de 0,87 de costar menos.', 'Deja pasar 2,45 IBI menos (0,09 a 5,61), con 112 ingresos menos y 0,114 muertes esperadas menos (0,002 a 0,412; 0,035 con bdd = 0).', 'La ventaja en IBI desaparece si la sensibilidad de Rochester es 0,905 o más, la que el modelo asigna a AAP con PCT; la de Rochester (0,816) viene de una cohorte.'] }, { head: 'Límites', color: C.accent3, items: ['Tratar a todos es cota superior; la práctica real no está medida.', 'No incluye daño por sobretratamiento.', 'Muertes: dependen de supuestos sin fuente directa.', 'Los intervalos no recogen la heterogeneidad entre estudios.', 'Exactitud basada en pocas cohortes; la extrapolación nacional es ilustrativa y no se muestra.'] }], 1.65, 4.85, 18);
  foot(s, 'Manuscrito 4, no publicado.');
  const note = 'Si la práctica real se parece a Rochester, el gasto menor cae a 110 millones y el signo es incierto; en cambio la ruta con PCT deja pasar menos IBI y tiene menos muertes esperadas que Rochester. Lo transferible es la lógica: quién gana y quién pierde al mover la práctica.';
  const src = 'MS4 docx Resultados y Tabla S6 (110,2 [-54,5; 343,7]; 0,87; 2,45 [0,09; 5,61]; 112,3; muertes 0,114 [0,002; 0,412], punto 0,0352); Tabla S5A (Rochester Se 0,816, Gomez). Verificado por A2.'; notes(s, note, src); rec(n, '1:30', 'C. Adopción', 'MS4: Rochester y límites', note, src); }
// 17 condiciones
{ const s = mk('Condiciones para implementar la ruta con PCT sin perder seguridad'); n++;
  cards(s, [{ head: 'Lo que hace falta', color: C.accent2, items: ['Protocolo escrito de la ruta (edad, criterios clínicos, urianálisis, PCT, decisión).', 'Acceso a PCT con resultado en horas, no al día siguiente.', 'Seguimiento ambulatorio asegurado de los lactantes que no se hospitalizan.', 'Tarifa de referencia: la PCT no tiene tarifa SOAT (precio de mercado USD 46,71).'] }, { head: 'Lo que hay que vigilar', color: C.accent3, items: ['Falsos negativos: registrar toda IBI clasificada como bajo riesgo.', 'Tiempo de fiebre: la PCT sola detectó menos de 40 % de IBI con fiebre de menos de 2 horas y 60 % después de 12.', 'Uso fuera de la ruta: bronquiolitis y neumonía sin indicación.', 'Auditar el uso antes de pagar más pruebas.'] }], 1.65, 4.85, 19);
  foot(s, 'Condiciones propuestas por el autor a partir de los manuscritos 1 a 4; no son un resultado medido. Cifra de fiebre: estudio de Velasco, citado en el manuscrito 1.');
  const note = 'No digo que la PCT sea superior a la PCR: los datos no lo muestran. Digo que, si un servicio adopta la ruta AAP con PCT, la seguridad depende de estas condiciones. Nada de esto se ha medido en Colombia: la implementación es la parte que falta.';
  const src = 'MS1 Discusión (frase de implementación; Velasco: PCT sola <40 % de IBI con fiebre <2 h, 60 % tras 12 h); MS2 (PCT sin tarifa SOAT; USD 46,71, dic 2026).'; notes(s, note, src); rec(n, '1:30', 'D. Implementación', 'Condiciones de implementación', note, src); }
// 18 Mensajes
{ const s = mk('Mensajes para la práctica: qué se puede decir hoy y qué no'); n++;
  cards(s, [{ head: 'Se puede decir', color: C.accent2, items: ['Reglas con PCT: sensibilidad de 92 a 95 % para IBI (límite inferior 80,8 %) y especificidad de 39 a 53 %; la PCT sola no descarta.', 'El uso de PCT en niños crece rápido, también en indicaciones potencialmente de bajo valor.', 'Frente a tratar a todos, la ruta AAP con PCT reduce gasto y hospitalizaciones a cambio de más IBI no detectadas y muertes esperadas.'] }, { head: 'No se puede decir', color: C.accent3, items: ['Que la PCT sea mejor que la PCR.', 'Que la PCT habría detectado los hemocultivos positivos de Rionegro.', 'Que haya ahorro sin falsos negativos ni muertes esperadas.', 'Que el gasto menor valga para la práctica real.', 'Que la ruta sea segura en menores de 28 días sin evaluación completa (4 de 66 IBI en bajo riesgo).'] }], 1.45, 4.65, 18);
  txt(s, 'Siguiente paso: estudio comparativo directo de las dos rutas AAP en los mismos lactantes, en Latinoamérica, con seguimiento de falsos negativos y medición de la implementación.', 0.5, 6.2, 12.3, 0.7, 18, { italic: true });
  const note = 'Cierro con lo que cambia en la consulta: usar la PCT como parte de una ruta validada, con resultado rápido y seguimiento asegurado, y no como prueba aislada. Declaro de nuevo que esta fue una charla patrocinada. Quedan 2 minutos para preguntas.';
  const src = 'Síntesis de las diapositivas 4 a 17.'; notes(s, note, src); rec(n, '1:00 + 2:00 preguntas', 'D. Implementación', 'Mensajes finales', note, src); }
// 19 Respaldo edad
{ const s = mk('Respaldo: por edad la sensibilidad es similar; en 8 a 21 días la especificidad de la ruta AAP con PCT cae a 40 %'); n++;
  img(s, 'R4_edad.png', 0.5, 1.5, 12.3, 12.3 / 4.4);
  txt(s, 'Pocas cohortes por estrato; en varios, una sola. En menores de 28 días, 4 de 66 IBI quedaron clasificadas como bajo riesgo. Faltan datos de Latinoamérica.', 0.5, 6.0, 12.3, 0.8, 18);
  foot(s, 'Manuscrito 1, Tabla 2. Barras: estimación e IC 95 %.', 6.85);
  const note = 'Diapositiva de respaldo. En menores de 28 días, 4 de 66 IBI fueron clasificadas como bajo riesgo: es un punto a discutir con la familia. En 8 a 21 días la guía ya recomienda evaluación completa.';
  const src = 'MS1 Tabla 2 y Discusión (verificado por A2).'; notes(s, note, src); rec(n, 'respaldo', 'Respaldo', 'Efecto de la edad', note, src); }
// 20 Respaldo difusión
{ const s = mk('Respaldo (no publicado): la difusión de la PCT entre enfermedades infecciosas pediátricas'); n++;
  txt(s, bl(['Análisis RIPS 2015 a 2024 en cinco enfermedades: 5.763 pruebas de PCT; neumonía e infección urinaria suman 85,1 %.', 'El uso crece en todas; el crecimiento anual ajustado va de 34 % (sepsis) a 88 % (infección urinaria).', 'Escalón de 2021 a 2023: 264, 1.156 y 2.053 pruebas.', 'Hipótesis del autor: la tecnología se expande desde enfermedades graves hacia nuevas indicaciones. No es un resultado.', 'No incluye fiebre sin foco.'], 19), 0.9, 1.7, 11.5, 4.4, 19);
  foot(s, 'Manuscrito en preparación, no publicado. Unidad: pruebas; no comparable con los recuentos del manuscrito 3.');
  const note = 'Respaldo, fuera del flujo principal; solo si hay preguntas sobre difusión del uso. Es exploratorio; no atribuir a COVID ni a guías. La neumonía (razón de tasas viral/bacteriana) queda solo en notas.';
  const src = 'ultimo_manuscrito_en_preparacion.docx; R1 (cifras coinciden con el docx).'; notes(s, note, src); rec(n, 'respaldo', 'Respaldo', 'Difusión de la PCT', note, src); }
(async () => { const f = '/home/claude/pct-program/deck/v4/Charla_PCT_v4.pptx'; await pres.writeFile({ fileName: f }); await applyTheme(f, THEME); fs.writeFileSync('/tmp/v/guion_v4.json', JSON.stringify(GUION)); console.log('ok', n); })();
