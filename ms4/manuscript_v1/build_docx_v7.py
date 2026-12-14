# Ensambla MS4_BIA_PCT_v7.docx desde ms4_texto_v7.md, tablas_csv/specs.json y figuras/. Ejecutar: python3 build_docx_v2.py
import os, re, json
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
H = os.path.dirname(os.path.abspath(__file__))
md = open(os.path.join(H, 'ms4_texto_v7.md'), encoding='utf-8').read()
SP = json.load(open(os.path.join(H, 'tablas_csv', 'specs.json'), encoding='utf-8'))
import glob
FIG = {'Figure 1': 'Figure1_consequences_3y.png', 'Figure 2': 'Figure2_annual.png', 'Figure 3': 'Figure3_tornado_price.png'}
for _n in (1, 2): FIG['Figure S%d' % _n] = os.path.basename(glob.glob(os.path.join(H, 'figuras', 'FigureS%d_*.png' % _n))[0])
doc = Document(); sec = doc.sections[0]
for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'): setattr(sec, m, Inches(1))
st = doc.styles['Normal']; st.font.name = 'Times New Roman'; st.font.size = Pt(12); st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
st.paragraph_format.line_spacing = 1.5; st.paragraph_format.space_after = Pt(6)
for hn, sz in (('Heading 1', 14), ('Heading 2', 13), ('Heading 3', 12)):
    h = doc.styles[hn]; h.font.name = 'Times New Roman'; h.font.size = Pt(sz); h.font.bold = True; h.font.italic = hn == 'Heading 3'; h.font.color.rgb = None
    h.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman'); h.element.rPr.rFonts.set(qn('w:ascii'), 'Times New Roman'); h.element.rPr.rFonts.set(qn('w:hAnsi'), 'Times New Roman')
    for at in ('asciiTheme', 'hAnsiTheme', 'eastAsiaTheme', 'cstheme'):
        k = qn('w:' + at)
        if k in h.element.rPr.rFonts.attrib: del h.element.rPr.rFonts.attrib[k]
    h.paragraph_format.space_before = Pt(12); h.paragraph_format.space_after = Pt(6)
def runs(p, text, size=None):
    for i, part in enumerate(re.split(r'\*\*(.+?)\*\*', text)):
        if not part: continue
        r = p.add_run(part); r.bold = (i % 2 == 1)
        if size: r.font.size = Pt(size)
def P(text, size=None, align=None, after=None, hang=False, single=False):
    p = doc.add_paragraph(); runs(p, text, size)
    if align: p.alignment = align
    if after is not None: p.paragraph_format.space_after = Pt(after)
    if hang: p.paragraph_format.left_indent = Inches(0.35); p.paragraph_format.first_line_indent = Inches(-0.35)
    if single: p.paragraph_format.line_spacing = 1.0
    return p
def border(cell, **kw):
    tcPr = cell._tc.get_or_add_tcPr(); b = OxmlElement('w:tcBorders')
    for e, v in kw.items():
        x = OxmlElement('w:' + e); x.set(qn('w:val'), 'single'); x.set(qn('w:sz'), str(v)); x.set(qn('w:color'), '000000'); b.append(x)
    tcPr.append(b)
def new_section(landscape):
    s = doc.add_section(WD_SECTION.NEW_PAGE)
    if landscape: s.orientation = WD_ORIENT.LANDSCAPE; s.page_width, s.page_height = Inches(11), Inches(8.5)
    else: s.orientation = WD_ORIENT.PORTRAIT; s.page_width, s.page_height = Inches(8.5), Inches(11)
    for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'): setattr(s, m, Inches(0.7 if landscape else 1))
def render(t):
    if t.get('panel'): P('**' + t['panel'] + '**', 9, after=3, single=True)
    nc = len(t['header']); tb = doc.add_table(rows=0, cols=nc); tb.autofit = False; W = 9.6
    def addrow(vals, bold=False):
        cells = tb.add_row().cells
        for i, v in enumerate(vals):
            cells[i].width = Inches(W * t['widths'][i]); c = cells[i].paragraphs[0]; c.paragraph_format.space_after = Pt(0); c.paragraph_format.line_spacing = 1.0
            r = c.add_run(v); r.font.size = Pt(8); r.bold = bold
        return cells
    if t.get('group'):
        g = t['group']; cells = tb.add_row().cells
        m = cells[1].merge(cells[nc - 1]) if nc > 2 else cells[1]
        rr_ = m.paragraphs[0].add_run(g[1]); rr_.bold = True; rr_.font.size = Pt(8); m.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER; m.paragraphs[0].paragraph_format.line_spacing = 1.0
        for c in cells[1:]: border(c, bottom=4)
        for c in cells: border(c, top=12)
    hc = addrow(t['header'], True)
    for c in hc: border(c, bottom=6, **({} if t.get('group') else {'top': 12}))
    for r in t['rows']: addrow(r)
    for c in tb.rows[-1].cells: border(c, bottom=12)
    for i, col in enumerate(tb.columns): col.width = Inches(W * t['widths'][i])
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tb._tbl.tblPr.append(lay)
    P(t['note'], 8, after=8, single=True)
# ---- partes del markdown
lines = md.split('\n\n')
legend = {}
for blk in lines:
    m = re.match(r'\*\*((?:Table|Figure) (?:S?\d))\.\*\* (.*)', blk.strip(), re.S)
    if m: legend[m.group(1)] = m.group(2)
# portada
title = lines[0].lstrip('# ').strip()
P('**' + title + '**', 14, WD_ALIGN_PARAGRAPH.CENTER, 12)
for blk in lines[1:7]: P(blk.strip(), None, None, 4, single=True)
placed = set()
def put(item):
    placed.add(item)
    if item.startswith('Table'):
        new_section(True); P('**' + item + '.** ' + legend[item], 10, after=4, single=True)
        for t in SP:
            if t['id'] == item: render(t)
        new_section(False)
    else:
        doc.add_picture(os.path.join(H, 'figuras', FIG[item]), width=Inches(6.2)); doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        P('**' + item + '.** ' + legend[item], 10, after=8, single=True)
body_start = next(i for i, b in enumerate(lines) if b.startswith('## Abstract')); refs_i = next(i for i, b in enumerate(lines) if b.startswith('## References'))
section = ''
for blk in lines[body_start:refs_i]:
    blk = blk.strip()
    if not blk: continue
    if blk.startswith('## Supplementary Table') or blk.startswith('## Tables and figures'): break
    if blk.startswith('## '): section = blk[3:]; doc.add_heading(section, 1); continue
    if blk.startswith('### '): doc.add_heading(blk[4:], 2); continue
    if blk.startswith('|') or re.match(r'\*\*((Table|Figure) S?\d)\.\*\*', blk): continue
    if blk.startswith('**Supplementary material.**'): continue
    P(blk)
    if section in ('Methods', 'Results', 'Discussion'):
        for item in dict.fromkeys(re.findall(r'(?<![\w])(Table \d|Figure \d)(?![\d\w])', blk)):
            if item not in placed: put(item)
for item in ('Table 1', 'Table 2', 'Table 3', 'Figure 1', 'Figure 2', 'Figure 3'): assert item in placed, item
# referencias
doc.add_page_break(); doc.add_heading('References', 1)
for blk in lines[refs_i + 1:]:
    for ln in blk.split('\n'):
        if re.match(r'\d+\. ', ln): P(ln, 10, after=3, hang=True, single=True)
# suplemento
new_section(True); doc.add_heading('Supplementary material', 1)
P('Supplementary Tables S1 to S13 and Figures S1 and S2.', 10, single=True)
first = True
for n in range(1, 14):
    ts = [t for t in SP if t['id'] == 'Table S%d' % n]
    if not first: doc.add_page_break()
    first = False
    P('**Table S%d.** ' % n + ts[0]['title'], 10, after=4, single=True)
    for t in ts: render(t)
for _n in (1, 2):
    from PIL import Image as _I
    _im = _I.open(os.path.join(H, 'figuras', FIG['Figure S%d' % _n])); _w = min(6.2, 5.5 * _im.size[0] / _im.size[1])
    doc.add_picture(os.path.join(H, 'figuras', FIG['Figure S%d' % _n]), width=Inches(_w)); doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER; doc.paragraphs[-1].paragraph_format.page_break_before = True
    P('**Figure S%d.** ' % _n + legend['Figure S%d' % _n], 10, after=6, single=True)
doc.save(os.path.join(H, 'MS4_BIA_PCT_v7.docx')); print('ok')
