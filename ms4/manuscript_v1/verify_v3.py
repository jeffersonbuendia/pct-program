# Verificacion automatica de MS4_BIA_PCT_v3.docx: orden de citas, orden de tablas y figuras, y consistencia con check_tablas.py
import os, re, sys, subprocess
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
H = os.path.dirname(os.path.abspath(__file__)); doc = Document(os.path.join(H, 'MS4_BIA_PCT_v3.docx'))
items = []
for el in doc.element.body.iterchildren():
    if el.tag.endswith('}p'): items.append(Paragraph(el, doc).text)
    elif el.tag.endswith('}tbl'): items.append('\n'.join(c.text for r in Table(el, doc).rows for c in r.cells))
ri = next(i for i, t in enumerate(items) if t.strip() == 'References')
si = next(i for i, t in enumerate(items) if t.strip() == 'Supplementary material')
main = items[:ri]; refs = [t for t in items[ri + 1:si] if re.match(r'\d+\. ', t)]
# (1) citas
first = []; bad = []
def expand(g):
    out = []
    for part in g.split(','):
        part = part.strip()
        if not part: continue
        if '-' in part: a, b = map(int, part.split('-')); out += list(range(a, b + 1))
        else: out.append(int(part))
    return out
start = next(i for i, t in enumerate(main) if t.strip() == 'Introduction')
for t in main[start:]:
    for m in re.finditer(r'\((\d+(?:[,\-]\d+)*)\)', t):
        for n in expand(m.group(1)):
            if n > len(refs): continue
            if n not in first: first.append(n)
print('citas: primera aparicion ascendente 1..N sin saltos:', first == list(range(1, len(first) + 1)), '| citadas', len(first), '| referencias', len(refs), '| sin citar:', sorted(set(range(1, len(refs) + 1)) - set(first)))
print('referencias numeradas consecutivas:', [int(r.split('.')[0]) for r in refs] == list(range(1, len(refs) + 1)))
# (2) tablas y figuras: orden de primera mencion en el texto vs orden de aparicion de las leyendas
txt_items = [t for t in main[start:]]
mention = []
for t in txt_items:
    if re.match(r'(Table|Figure) (S?\d+)\. ', t.strip()): continue
    for m in re.finditer(r'(Table|Figure) (S?\d+)(?![\w])', t):
        k = m.group(1) + ' ' + m.group(2)
        if k not in mention: mention.append(k)
caps = []
for t in items:
    m = re.match(r'(Table|Figure) (S?\d+)\. ', t.strip())
    if m and (m.group(1) + ' ' + m.group(2)) not in caps: caps.append(m.group(1) + ' ' + m.group(2))
main_m = [k for k in mention if 'S' not in k.split()[1]]; sup_m = [k for k in mention if 'S' in k.split()[1]]
print('menciones principales:', main_m); print('menciones suplementarias:', sup_m)
tabs = lambda L, p: [k for k in L if k.startswith(p)]
print('Tablas principales en orden:', tabs(main_m, 'Table') == ['Table 1', 'Table 2', 'Table 3'], '| Figuras principales en orden:', tabs(main_m, 'Figure') == ['Figure 1', 'Figure 2', 'Figure 3'])
print('Suplemento: tablas citadas en orden ascendente:', [k for k in sup_m if k.startswith('Table')] == ['Table S%d' % i for i in range(1, 14)], '| figuras suplementarias en orden:', [k for k in sup_m if k.startswith('Figure')] == ['Figure S1', 'Figure S2'])
print('Leyendas en el documento (orden):', caps)
mc = [c for c in caps if 'S' not in c.split()[1]]
print('Leyendas principales siguen el orden de primera mencion:', mc == [k for k in main_m if k in mc])
# colocacion: cada tabla/figura principal aparece despues del parrafo que la cita primero y antes de la siguiente
pos = {}
for i, t in enumerate(items[:ri]):
    m = re.match(r'(Table|Figure) (\d+)\. ', t.strip())
    if m: pos[m.group(1) + ' ' + m.group(2)] = i
print('posiciones de leyendas principales ascendentes:', sorted(pos, key=pos.get))
# (3) estilo
full = '\n'.join(items)
print('guiones largos:', len(re.findall('[—–]', full.replace('−', ''))), '| viñetas en texto:', sum(1 for p in doc.paragraphs if p.text.strip().startswith(('•', '- ', '* '))), '| "PCR":', len(re.findall(r'AAP\+PCR', full)), '| "MS2":', full.count('MS2'), '| [REF:', full.count('[REF'))
print('marcadores AUTHOR TO:', len(re.findall(r'\[AUTHOR TO', full)))
print('--- check_tablas.py ---'); print(subprocess.run([sys.executable, '-I', os.path.join(H, 'check_tablas.py')], capture_output=True, text=True).stdout[-400:])

low = full.lower()
print('menciones de "not a saving"/"structural"/"not savings":', len(re.findall(r'not a saving|structural|not savings', low)))
brit = [w for w in ['paediatric', 'bacteraemia', 'favours', 'centre', 'colour', 'organis', 'analys' + 'ed', 'behaviour'] if w in low]
print('ortografia britanica residual:', brit)
print('"the author has reported":', low.count('author has reported'), '| "AAP+PCR":', full.count('AAP+PCR'), '| "specificity set":', low.count('specificity set'))
print('--- recalculo independiente (5 alternativas) ---'); print(subprocess.run([sys.executable, '-I', os.path.join(H, 'recalc_independent.py')], capture_output=True, text=True).stdout)
