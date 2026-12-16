const pptxgen = require('pptxgenjs');
const fs = require('fs');
const SK = '/root/.claude/skills/synced/b648eff6-6d0c-469d-b7a0-52de37364a1a_60da5538-5330-41ed-baf9-eac0b766ad3a/pptx';
const { applyTheme } = require(SK + '/scripts/apply_theme.js');
const F2 = '/home/claude/pct-program/deck/v6/figuras/', F1 = F2;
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
const bl = (items, sz) => items.map((t, i) => { const sub = t[0] === '>', nob = t[0] === '#'; const x = (sub || nob) ? t.slice(1) : t; return { text: x, options: { bullet: nob ? false : (sub ? { indent: 18 } : true), indentLevel: sub ? 1 : 0, breakLine: i < items.length - 1, paraSpaceAfter: 6, fontSize: sz } }; });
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
