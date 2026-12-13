const pptxgen = require('pptxgenjs');
const fs = require('fs');
const SK = '/root/.claude/skills/synced/b648eff6-6d0c-469d-b7a0-52de37364a1a_60da5538-5330-41ed-baf9-eac0b766ad3a/pptx';
const { applyTheme } = require(SK + '/scripts/apply_theme.js');
const FIG = '/home/claude/pct-program/deck/figuras/';
const md = fs.readFileSync('/home/claude/pct-program/deck/guion/guion_charla.md', 'utf8');
const parts = md.split(/^### Diapositiva /m).slice(1);
const G = {};
for (const p of parts) {
  const key = p.match(/^(\w+)/)[1];
  const g = (re) => { const m = p.match(re); return m ? m[1].trim() : ''; };
  G[key] = {
    title: g(/Título-mensaje: "(.+)"/).replace(/\.$/, ''),
    note: g(/Nota del orador: ([\s\S]*?)\n(?:Fuentes:|Figuras:)/),
    src: g(/\nFuentes: ([\s\S]*?)\n(?:Figuras:|$)/),
  };
}
const THEME = { name: 'PCT Charla', headFontFace: 'Cambria', bodyFontFace: 'Calibri',
  colors: { dk1: '1B2A3A', lt1: 'FFFFFF', dk2: '1F5A8A', lt2: 'EEF3F7', accent1: '1F5A8A', accent2: '3A8047',
    accent3: 'B5532A', accent4: '6B7B8C', accent5: '9BB5CB', accent6: 'A7C4AA', hlink: '1F5A8A', folHlink: '6B7B8C' } };
const pres = new pptxgen();
pres.layout = 'LAYOUT_WIDE';
pres.theme = { headFontFace: 'Cambria', bodyFontFace: 'Calibri' };
pres.title = 'Procalcitonina en fiebre sin foco en niños';
pres.author = 'Jefferson Buendía';
const C = pres.SchemeColor;
pres.defineSlideMaster({ title: 'CONTENIDO', background: { color: C.background1 },
  slideNumber: { x: 12.3, y: 7.0, w: 0.6, h: 0.3, fontSize: 11, color: C.accent4, align: 'right' },
  objects: [{ placeholder: { options: { name: 'title', type: 'title', x: 0.5, y: 0.3, w: 12.33, h: 1.15, fontFace: 'Cambria', fontSize: 26, bold: true, color: C.text1, valign: 'middle', margin: 0 }, text: '' } }] });
pres.defineSlideMaster({ title: 'PORTADA', background: { color: C.text1 },
  objects: [{ placeholder: { options: { name: 'title', type: 'title', x: 0.9, y: 1.7, w: 11.5, h: 2.2, fontFace: 'Cambria', fontSize: 40, bold: true, color: C.background1, valign: 'top', margin: 0 }, text: '' } }] });

function bullets(items) {
  return items.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < items.length - 1, paraSpaceAfter: 8 } }));
}
function figSlide(key, fig, pts, opts = {}) {
  const s = pres.addSlide({ masterName: 'CONTENIDO' });
  s.addText(opts.title || G[key].title, { placeholder: 'title' });
  const h = 4.95, w = h * 16 / 9;
  s.addImage({ path: FIG + fig, x: 0.5, y: 1.6, w, h, objectName: 'Figura ' + key, altText: 'Figura de la diapositiva ' + key });
  if (pts.length) s.addText(bullets(pts), { x: 9.55, y: 1.7, w: 3.3, h: 4.8, fontFace: 'Calibri', fontSize: 15, color: C.text1, valign: 'top', isTextBox: true, margin: 0, objectName: 'Puntos clave' });
  if (opts.foot) s.addText(opts.foot, { x: 0.5, y: 6.7, w: 11.5, h: 0.4, fontFace: 'Calibri', fontSize: 11, color: C.accent4, isTextBox: true, margin: 0, objectName: 'Nota al pie' });
  s.addNotes([G[key] && G[key].note, G[key] && G[key].src ? 'FUENTES Y VERIFICACIONES: ' + G[key].src : ''].filter(Boolean).join('\n\n'));
  return s;
}

// 1 Portada
{
  const s = pres.addSlide({ masterName: 'PORTADA' });
  s.addText('Procalcitonina en fiebre sin foco en niños: qué dice la evidencia, qué hacemos en Colombia y cuánto cuesta', { placeholder: 'title' });
  s.addText([{ text: 'Jefferson Buendía, MD, PhD', options: { bold: true, breakLine: true } },
    { text: 'Universidad de Antioquia · IETS', options: { breakLine: true } }, { text: '17 de diciembre de 2026' }],
    { x: 0.9, y: 4.6, w: 11, h: 1.5, fontFace: 'Calibri', fontSize: 20, color: C.accent5, isTextBox: true, margin: 0, valign: 'top', objectName: 'Autor' });
  s.addNotes(G['1'].note + '\n\nVERIFICAR: qué afiliaciones se muestran en una charla patrocinada.');
}
// 2 Conflictos
{
  const s = pres.addSlide({ masterName: 'CONTENIDO' });
  s.addText(G['2'].title, { placeholder: 'title' });
  s.addText(bullets([
    'Patrocinio: esta charla es patrocinada por Thermo Fisher Scientific.',
    'Sin vínculos laborales actuales con la industria.',
    'Vínculo previo: modelador de economía de la salud para AbbVie (equipo global de HTA, contratista independiente, mar 2024 a mar 2025). No relacionado con procalcitonina.',
    'Los análisis presentados (manuscritos 1, 2 y 3) no recibieron financiación de Thermo Fisher ni de otra entidad; se hicieron desde la Universidad de Antioquia.',
    'Rol institucional: profesor titular de la Universidad de Antioquia; asesor metodológico sénior del IETS.']),
    { x: 0.9, y: 1.8, w: 11.5, h: 4.6, fontFace: 'Calibri', fontSize: 20, color: C.text1, valign: 'top', isTextBox: true, margin: 0, objectName: 'Declaración' });
  s.addNotes(G['2'].note + '\n\nFUENTES Y VERIFICACIONES: ' + G['2'].src);
}
figSlide('3', 'F1_hoja_de_ruta.png', ['Lactante febril sin foco: 0 a 90 días en el manuscrito 1; 29 a 60 días en el manuscrito 2.', 'Entre 1% y 2% de los de 29 a 60 días tiene infección bacteriana invasiva.']);
figSlide('4', 'F2_rionegro_cifras_or.png', ['Cohorte hospitalaria, n = 137, 0 a 36 meses.', 'No midió PCT.'], { foot: 'Turk Arch Pediatr 2022.' });
figSlide('5', 'F3_rionegro_bacteriemias.png', ['La cohorte no midió PCT: esto es una hipótesis, no un hallazgo.'], { foot: 'Trop Doct 2022.' });
figSlide('6', 'F4_prisma_es.png', ['Sesgo alto en selección en 11 de 15 estudios nuevos.', 'Ningún estudio de Latinoamérica.', 'Embase no buscado; sin protocolo registrado.', 'Manuscrito 1: en revisión (preprint).'], { title: 'Actualizamos la revisión de Norman-Bruce: 29 estudios, 15 nuevos, ninguno de Latinoamérica' });
// 6B animación
{
  const s = pres.addSlide({ masterName: 'CONTENIDO' });
  s.addText(G['6B'].title, { placeholder: 'title' });
  const h = 4.95, w = h * 16 / 9;
  s.addImage({ path: FIG + 'F5A_animacion.gif', x: 0.5, y: 1.6, w, h, objectName: 'Animación 1000 lactantes', altText: 'Animación con 1000 lactantes y la regla PECARN' });
  s.addText(bullets(['1000 lactantes, prevalencia de los estudios incluidos (cohorte hipotética).', 'Sensibilidad: de los enfermos, cuántos detecto.', 'Especificidad: de los sanos, cuántos descarto.']), { x: 9.55, y: 1.7, w: 3.3, h: 4.8, fontFace: 'Calibri', fontSize: 15, color: C.text1, valign: 'top', isTextBox: true, margin: 0, objectName: 'Puntos clave' });
  s.addNotes(G['6B'].note + '\n\nLa animación se reproduce en modo presentación; si no, usar F5A_1 a F5A_5 (PNG) en la carpeta de figuras.\n\nFUENTES: ' + G['6B'].src);
}
// 6C
{
  const s = figSlide('6B', 'F5B_pct_vs_pecarn.png', ['PCT sola: específica, pero deja escapar a la mitad (80 de 157 detectados).', 'Regla PECARN: detecta casi todos (196 de 198) con muchos falsos positivos.', 'Ambas sobre infección bacteriana grave (SBI).'], { title: 'PCT sola frente a una regla: una es específica y deja escapar enfermos; la otra detecta casi todos y marca a muchos sanos' });
  s.addNotes('Diapositiva de apoyo a la 6B. Compara PCT sola y PECARN sobre infección bacteriana grave (SBI), no sobre infección invasiva (IBI). Alternativa sobre IBI: F5B_alt_pecarn_ibi.png. Cifras de las notas de la 6B (IBI: Se 95,2% y Sp 41,6%) difieren de las de esta figura (SBI: PECARN Se 98,8% y Sp 54,4%); decidir cuál mostrar. Cohorte hipotética por 1000.');
}
figSlide('7', 'F5_forest_reglas_ibi.png', ['Sensibilidad 92 a 95% para infección invasiva.', 'Especificidad cercana a 50%: la mitad de los no infectados queda en alto riesgo.', 'Intervalos amplios; heterogeneidad grande.']);
figSlide('8', 'F6_pct_sola_metarregresion.png', ['PCT sola para SBI: sensibilidad 50,8%, especificidad 93,5%.', 'La metarregresión no era prespecificada: léase como descripción.']);
figSlide('9', 'F7_por_edad.png', ['Pocas cohortes por estrato.', 'En menores de 28 días, 4 de 66 infecciones invasivas fueron clasificadas como bajo riesgo.', 'Faltan datos de Latinoamérica.']);
figSlide('10', 'F8_serie_anual_pct.png', ['Datos administrativos nacionales (RIPS/SISPRO), personas con una PCT registrada, 0 a 17 años.', '2025 puede reflejar cambios de reporte.'], { foot: 'Manuscrito 3: no publicado.' });
figSlide('11', 'F9_tasas_por_pertinencia.png', ['Alta pertinencia: 5,48 a 14,91 a 26,29 por 1000.', 'Bronquiolitis: 0,44 a 2,45 a 4,37.', 'La pandemia no explica el cambio.', 'Quiebre de 2022 no probado formalmente.'], { foot: 'Tasas por 1000 atendidos, escala logarítmica. Manuscrito 3: no publicado.' });
figSlide('12', 'F10_uso_por_diagnostico.png', ['Entre 14% y 32% de las PCT se asocia a bronquiolitis o IRA baja.', 'Por niño atendido, 2024: unas 6 veces más en diagnósticos de alta plausibilidad.', 'Uso potencialmente de bajo valor, no necesariamente inapropiado.'], { foot: 'Se excluyó R50 (fiebre inespecífica). Manuscrito 3: no publicado.' });
// 13 dos columnas
{
  const s = pres.addSlide({ masterName: 'CONTENIDO' });
  s.addText(G['13'].title, { placeholder: 'title' });
  const col = (x, head, color, items, name) => {
    s.addShape(pres.ShapeType.roundRect, { x, y: 1.7, w: 5.95, h: 4.9, fill: { color: C.background2 }, rectRadius: 0.1, line: { type: 'none' }, objectName: 'Tarjeta ' + name });
    s.addText(head, { x: x + 0.3, y: 1.85, w: 5.3, h: 0.5, fontFace: 'Cambria', fontSize: 22, bold: true, color, isTextBox: true, margin: 0 });
    s.addText(bullets(items), { x: x + 0.3, y: 2.5, w: 5.35, h: 3.95, fontFace: 'Calibri', fontSize: 16, color: C.text1, valign: 'top', isTextBox: true, margin: 0, objectName: name });
  };
  col(0.5, 'Lo que muestran los datos', C.accent1, ['Aumento sostenido 2015 a 2024.', 'Escalón en 2022 en todos los grupos: tasas ×5,6 a ×5,9 en respiratorios y ×2,7 en alta plausibilidad.', 'Razón de tasas de 0,05 (2015 a 2021) a 0,16 a 0,18 (desde 2022).', '2025 coincide con denominadores que casi se duplican.'], 'Datos');
  col(6.88, 'Hipótesis no comprobadas', C.accent3, ['Disponibilidad del test (99,1% de ensayos automatizados).', 'Guías (AAP 2021, Step-by-Step): en fiebre sin foco el salto fue solo ×2,7, lo que pesa en contra.', 'Cambios de reporte o facturación; la facturación electrónica explicaría 2025, no 2022.', 'Práctica defensiva.'], 'Hipótesis');
  s.addNotes(G['13'].note + '\n\nFUENTES Y VERIFICACIONES: ' + G['13'].src);
}
figSlide('14', 'F12_did_ilustrativo.png', ['Pregunta: ¿cambió el uso de PCT en lactantes de 8 a 60 días tras la guía AAP 2021?', 'Control negativo: bronquiolitis, excluida por la guía.', 'Requiere datos mensuales con edad fina.', 'Sin datos ni resultados todavía.'], { title: 'Estudio en proyecto: un experimento natural alrededor de la guía AAP 2021, todavía sin resultados', foot: 'Esquema ilustrativo, sin datos. Presenta la pregunta y el diseño; no hay resultados.' });
// 15 tabla
{
  const s = pres.addSlide({ masterName: 'CONTENIDO' });
  s.addText(G['15'].title, { placeholder: 'title' });
  const H = (t) => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.accent1 }, fontSize: 16, fontFace: 'Calibri' } });
  const T = (t) => ({ text: t, options: { fontSize: 15, fontFace: 'Calibri', color: C.text1, valign: 'top' } });
  s.addTable([[H('Modelo'), H('Diseño'), H('Resultado principal')],
    [T('Biomédica 2016'), T('Árbol de decisión, 10 000 niños hipotéticos, 4 estrategias'), T('Rochester + PCR más costo-efectiva: USD 784 por caso correctamente diagnosticado (Rochester + PCT 839; observación 1116; Rochester 1193). Con probabilidad de IBG ≤14%, la preferida fue la observación.')],
    [T('BMC Pediatrics 2022'), T('Monte Carlo, 10 000 pacientes, tercer pagador'), T('Detección correcta: PCT 79%, PCR 75%, Rochester 68%. Costo por paciente: PCT USD 645, PCR 653, Rochester 804; la PCT domina.')]],
    { x: 0.5, y: 1.8, w: 12.33, colW: [2.3, 3.4, 6.63], border: { type: 'solid', pt: 0.75, color: 'C8D3DD' }, fill: { color: 'FFFFFF' }, margin: 0.1, objectName: 'Modelos previos' });
  s.addNotes(G['15'].note + '\n\nFUENTES Y VERIFICACIONES: ' + G['15'].src);
}
// 16 tabla caso base
{
  const s = pres.addSlide({ masterName: 'CONTENIDO' });
  s.addText(G['16'].title, { placeholder: 'title' });
  const H = (t, al) => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.accent1 }, fontSize: 16, align: al || 'left' } });
  const rows = [['AAP con PCT', '554', '2,37', '459', 'referencia'], ['Step-by-Step', '582', '2,07', '468', 'dominada'], ['Rochester', '584', '4,60', '562', 'dominada'], ['PECARN', '590', '1,38', '512', '91 951'], ['AAP con PCR', '609', '0,95', '574', '118 700'], ['Tratar a todos', '889', '0,00', '1000', '828 891']];
  const body = rows.map((r, i) => r.map((t, j) => ({ text: t, options: { fontSize: 16, align: j ? 'right' : 'left', bold: i === 0, fill: { color: i === 0 ? 'DCEBDD' : 'FFFFFF' }, color: C.text1 } })));
  s.addTable([[H('Estrategia'), H('Costo (USD)', 'right'), H('Perdidas por 1000', 'right'), H('Ingresos por 1000', 'right'), H('ICER (USD/AVAC)', 'right')], ...body],
    { x: 0.5, y: 1.7, w: 8.3, colW: [2.5, 1.2, 1.5, 1.5, 1.6], border: { type: 'solid', pt: 0.75, color: 'C8D3DD' }, margin: 0.08, objectName: 'Caso base' });
  s.addText(bullets(['Umbral: USD 8654 por AVAC.', 'Menos de 1% de diferencia en AVAC entre estrategias.', 'Perdidas = infecciones invasivas no detectadas por 1000.', 'La ventaja viene de menos ingresos, no de detectar más.']), { x: 9.2, y: 1.7, w: 3.6, h: 4.5, fontFace: 'Calibri', fontSize: 15, color: C.text1, valign: 'top', isTextBox: true, margin: 0, objectName: 'Puntos clave' });
  s.addText('Manuscrito 2: en revisión (preprint). Costos en USD por lactante.', { x: 0.5, y: 6.7, w: 11.5, h: 0.4, fontFace: 'Calibri', fontSize: 11, color: C.accent4, isTextBox: true, margin: 0 });
  s.addNotes(G['16'].note + '\n\nFUENTES Y VERIFICACIONES: ' + G['16'].src);
}
figSlide('17', 'F15_especificidad_y_ceac.png', ['Óptima en 32 de 36 escenarios y en 85,2% de 3000 simulaciones.', 'Preferida hasta USD 97,03 por PCT (2,1 veces el precio actual).', 'No decir "la PCT es costo-efectiva" en general: solo dentro de la ruta AAP y en este modelo.'], { title: 'AAP con PCT es la óptima en 32 de 36 escenarios y 85,2% de simulaciones, pero depende de la especificidad' });
// 18 cierre
{
  const s = pres.addSlide({ masterName: 'CONTENIDO' });
  s.addText(G['18'].title, { placeholder: 'title' });
  const col = (x, head, color, items, name) => {
    s.addShape(pres.ShapeType.roundRect, { x, y: 1.6, w: 5.95, h: 4.2, fill: { color: C.background2 }, rectRadius: 0.1, line: { type: 'none' }, objectName: 'Tarjeta ' + name });
    s.addText(head, { x: x + 0.3, y: 1.75, w: 5.3, h: 0.5, fontFace: 'Cambria', fontSize: 22, bold: true, color, isTextBox: true, margin: 0 });
    s.addText(bullets(items), { x: x + 0.3, y: 2.35, w: 5.35, h: 3.35, fontFace: 'Calibri', fontSize: 15, color: C.text1, valign: 'top', isTextBox: true, margin: 0, objectName: name });
  };
  col(0.5, 'Se puede decir', C.accent2, ['Las reglas con PCT detectan más de 92% de las infecciones invasivas, con especificidad cercana a 50%; la PCT sola no descarta infección bacteriana grave.', 'El uso de PCT crece rápido en Colombia; por niño atendido se pide más en infecciones graves.', 'En un modelo, la guía AAP con PCT es la menos costosa, pero depende de un supuesto de especificidad.'], 'Se puede decir');
  col(6.88, 'No se puede decir', C.accent3, ['Que la PCT habría detectado las bacteriemias de Rionegro.', 'Que la guía AAP 2021 causó el aumento.', 'Que el aumento de 2025 sea real.', 'Que el uso en bronquiolitis sea inapropiado en cada caso.', 'Que la PCT sea costo-efectiva fuera de la ruta AAP.'], 'No se puede decir');
  s.addText('Siguiente paso: estudio comparativo directo de ambas rutas AAP (prospectivo, en Latinoamérica) y el estudio sobre la guía AAP 2021.', { x: 0.5, y: 6.1, w: 12.33, h: 0.6, fontFace: 'Calibri', fontSize: 16, italic: true, color: C.text1, isTextBox: true, margin: 0, objectName: 'Siguiente paso' });
  s.addNotes(G['18'].note + '\n\nFUENTES: ' + G['18'].src);
}
(async () => {
  await pres.writeFile({ fileName: 'Charla_PCT_v1.pptx' });
  await applyTheme('Charla_PCT_v1.pptx', THEME);
  console.log('ok');
})();
