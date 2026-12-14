# Verifica: (1) DOCX == CSV de tablas; (2) cifras de las tablas vs CSV fuente de ms4/outputs/bia/ (relectura independiente).
import os, re, sys, pandas as pd, numpy as np
from docx import Document
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(H, '..', 'outputs', 'bia'); TC = os.path.join(H, 'tablas_csv')
bad = []; n = 0
def num(s): return [float(x.replace(',', '')) for x in re.findall(r'-?\d[\d,]*\.?\d*', s.replace('−', '-').replace('—', ''))]
def chk(tag, cell, expected, dec):
    global n; n += 1; got = num(cell); exp = [round(e, dec) + 0.0 for e in expected]
    if len(got) != len(exp) or any(abs(g - e) > 10 ** -dec * 0.51 for g, e in zip(got, exp)): bad.append((tag, cell, exp))
T = lambda f: pd.read_csv(os.path.join(TC, f), dtype=str, encoding='utf-8-sig').fillna('')
# (1) docx vs csv
doc = Document(os.path.join(H, 'ms4_tablas_v2.docx')); dt = [[[c.text for c in r.cells] for r in t.rows] for t in doc.tables]
csvs = [t['csv'] for t in __import__('json').load(open(os.path.join(TC, 'specs.json'), encoding='utf-8'))]
assert len(dt) == len(csvs), (len(dt), len(csvs))
for f, t in zip(csvs, dt):
    c = T(f); body = t[-len(c):]
    for i in range(len(c)):
        if list(c.iloc[i]) != body[i]: bad.append(('docx!=csv', f, i))
# (2) cifras vs fuente
D = pd.read_csv(os.path.join(B, 'bia_TratarATodos_menos_alternativa.csv'), dtype={'horizonte_anios': str})
def S(a, adop='media', hor='3', spec='combinadas (MS2)', mort='MS2 original'):
    m = D[(D.alternativa == a) & (D.especificidad == spec) & D.escenario_mortalidad.str.startswith(mort) & D.adopcion.str.startswith(adop) & (D.horizonte_anios == hor)]; assert len(m) == 1; return m.iloc[0]
sf = '_TratarATodos_menos_alternativa'; AL = {'Rochester': 'Rochester', 'Step-by-Step': 'Step-by-Step', 'PECARN': 'PECARN', 'AAP+CRP': 'AAP+PCR', 'AAP+PCT': 'AAP+PCT'}
def v(r, k, sc=1): return r['costo_cop' + sf] / 1e6 if k == 'c' else None
def trip(r, base, sc=1): return [r[base + sf] / sc, r[base + sf + '_IC95_PSA_p2_5'] / sc, r[base + sf + '_IC95_PSA_p97_5'] / sc]
t2 = T('Table2_central_3y.csv')
for _, row in t2.iterrows():
    r = S(AL[row.iloc[0]]); tag = 'T2 ' + row.iloc[0]
    chk(tag + ' cost', row.iloc[1], trip(r, 'costo_cop', 1e6), 1); chk(tag + ' FN', row.iloc[2], trip(r, 'falsos_negativos'), 2); chk(tag + ' hosp', row.iloc[3], trip(r, 'hospitalizaciones'), 1)
    chk(tag + ' death med', row.iloc[4], [r['muertes_tardio' + sf + '_PSA_mediana'], r['muertes_tardio' + sf + '_IC95_PSA_p2_5'], r['muertes_tardio' + sf + '_IC95_PSA_p97_5']], 3); chk(tag + ' death pt', row.iloc[5], [r['muertes_tardio' + sf]], 4)

# inversa recalculada desde los 3000 sorteos (codigo independiente del de build_tablas)
_dr = pd.read_csv(os.path.join(H, '..', 'data', 'psa_bia_draws.csv'))
def INV(alt):
    k = {'Rochester': 'Rochester', 'Step-by-Step': 'Step-by-Step', 'PECARN': 'PECARN', 'AAP+PCR': 'AAP con PCR', 'AAP+PCT': 'AAP con PCT'}[alt]; a = [.2, .4, .5]; c = 0; d = 0
    for t in range(3):
        for u in range(t, 3):
            j = u - t; c = c + 1000 * (_dr[f'seq_y{j}|Tratar a todos'] - _dr[f'seq_y{j}|{k}'] + ((_dr['cost_1y|Tratar a todos'] - _dr[f'cost_1y|{k}']) if j == 0 else 0)) * a[t]
        d = d + a[t] * (_dr['deaths|Tratar a todos'] - _dr[f'deaths|{k}'])
    r = (-d) / (c / 1e9); return np.median(r), np.percentile(r, 2.5), np.percentile(r, 97.5)
t3 = T('Table3A_tradeoff.csv')
for _, row in t3.iterrows():
    r = S(AL[row.iloc[0]]); tag = 'T3A ' + row.iloc[0]; g = lambda c: [r[c], r[c + '_IC95_PSA_p2_5'], r[c + '_IC95_PSA_p97_5']]
    x = g('cop_evitado_por_falso_negativo_adicional'); chk(tag + ' fn', row.iloc[1], [e / 1e6 for e in x], 1)
    x = g('cop_evitado_por_muerte_tardio_adicional'); chk(tag + ' death', row.iloc[2], [r['cop_evitado_por_muerte_tardio_adicional_PSA_mediana'] / 1e6, x[1] / 1e6, x[2] / 1e6], 1)
    x = g('muertes_tardio_adicionales_por_1000M_COP_evitados'); chk(tag + ' inv', row.iloc[3], list(INV(AL[row.iloc[0]])), 3)
t3b = T('Table3B_scenarios.csv'); tor = pd.read_csv(os.path.join(B, 'bia_tornado.csv')); pr = tor[tor.parametro.str.startswith('Precio PCT +/-40')].iloc[0]
spec = [('lenta', '3', COMB := 'combinadas (MS2)', 'MS2 original'), ('rapida', '3', COMB, 'MS2 original'), ('plena', 'anio indice', COMB, 'MS2 original'), ('media', '1', COMB, 'MS2 original'), ('media', '5', COMB, 'MS2 original'),
        ('media', '3', 'REVISE II 29-60 d', 'MS2 original'), ('media', '3', 'cohortes individuales (Velasco / Montreal)', 'MS2 original'), ('media', '3', COMB, 'recalibrada')]
cases = [('media', '3', COMB, 'MS2 original')] + spec
for i, (ad, h, sp, mo) in enumerate(cases):
    r = S('AAP+PCT', ad, h, sp, mo); row = t3b.iloc[i]; tag = f'T3B {i}'
    chk(tag + ' c', row.iloc[1], [r['costo_cop' + sf] / 1e6], 1); chk(tag + ' fn', row.iloc[2], [r['falsos_negativos' + sf]], 2); chk(tag + ' h', row.iloc[3], [r['hospitalizaciones' + sf]], 1); chk(tag + ' dp', row.iloc[4], [r['muertes_tardio' + sf]], 4)
    if sp == COMB: chk(tag + ' dm', row.iloc[5], [r['muertes_tardio' + sf + '_PSA_mediana']], 3)
    else: assert row.iloc[5].strip('—') == '', tag
chk('T3B price lo', t3b.iloc[9, 1], [pr.ref_menos_alt_dcost_bajo / 1e6], 1); chk('T3B price hi', t3b.iloc[10, 1], [pr.ref_menos_alt_dcost_alto / 1e6], 1)
# S1
s1 = T('TableS9_adoption_horizon.csv'); AD = {'Slow': 'lenta', 'Medium': 'media', 'Rapid': 'rapida', 'Full': 'plena'}
for _, row in s1.iterrows():
    r = S(AL[row.iloc[0]], AD[row.iloc[1]], 'anio indice' if row.iloc[2] == 'Index year' else row.iloc[2]); tag = 'S1 ' + '/'.join(row.iloc[:3])
    chk(tag + 'c', row.iloc[3], trip(r, 'costo_cop', 1e6), 1); chk(tag + 'f', row.iloc[4], trip(r, 'falsos_negativos'), 2); chk(tag + 'h', row.iloc[5], trip(r, 'hospitalizaciones'), 1); chk(tag + 'dp', row.iloc[6], [r['muertes_tardio' + sf]], 4)
    chk(tag + 'dm', row.iloc[7], [r['muertes_tardio' + sf + '_PSA_mediana'], r['muertes_tardio' + sf + '_IC95_PSA_p2_5'], r['muertes_tardio' + sf + '_IC95_PSA_p97_5']], 3)
# S2
for _, row in T('TableS12_specificity_mortality.csv').iterrows():
    sc_, al = row.iloc[0], row.iloc[1]
    if 'sensitivity 38/' in sc_:
        _fn = -0.025 * (1 - (1.0 if '38/38' in sc_ else 38 / 39)) * 1000 * 1.1; chk('S12 sens fn ' + sc_, row.iloc[3], [_fn], 2); continue
    if sc_.startswith('Accuracy set'): r = S(AL[al], spec='REVISE II 29-60 d' if 'REVISE' in sc_ else 'cohortes individuales (Velasco / Montreal)')
    else: r = S(AL[al], mort='recalibrada')
    tag = f'S2 {sc_}/{al}'; chk(tag + 'f', row.iloc[3], [r['falsos_negativos' + sf]], 2); chk(tag + 'h', row.iloc[4], [r['hospitalizaciones' + sf]], 1); chk(tag + 'dp', row.iloc[5], [r['muertes_tardio' + sf]], 4)
    if sc_.startswith('Accuracy'): chk(tag + 'c', row.iloc[2], [r['costo_cop' + sf] / 1e6], 1)
    else: chk(tag + 'c', row.iloc[2], trip(r, 'costo_cop', 1e6), 1); chk(tag + 'dm', row.iloc[6], [r['muertes_tardio' + sf + '_PSA_mediana'], r['muertes_tardio' + sf + '_IC95_PSA_p2_5'], r['muertes_tardio' + sf + '_IC95_PSA_p97_5']], 3)
# S3
an = pd.read_csv(os.path.join(B, 'bia_impacto_anual_TratarATodos_menos_alternativa.csv'))
for _, row in T('TableS8_annual.csv').iterrows():
    r = an[(an.alternativa == AL[row.iloc[0]]) & (an.anio == int(row.iloc[1]))].iloc[0]; tag = 'S3 ' + '/'.join(row.iloc[:2])
    chk(tag + 'c', row.iloc[2], [r['costo_cop' + sf] / 1e6], 1); chk(tag + 'f', row.iloc[3], [r['falsos_negativos' + sf]], 2); chk(tag + 'h', row.iloc[4], [r['hospitalizaciones' + sf]], 1); chk(tag + 'd', row.iloc[5], [r['muertes_tardio' + sf]], 4)
# S4
for i, row in T('TableS7_one_way.csv').iloc[:len(tor)].iterrows():
    r = tor.iloc[i]; tag = f'S4 {i}'
    chk(tag + 'c1', row.iloc[3], [r.ref_menos_alt_dcost_bajo / 1e6], 1); chk(tag + 'c2', row.iloc[4], [r.ref_menos_alt_dcost_alto / 1e6], 1); chk(tag + 'f1', row.iloc[5], [r.ref_menos_alt_d_falsos_negativos_bajo], 2); chk(tag + 'f2', row.iloc[6], [r.ref_menos_alt_d_falsos_negativos_alto], 2)
    chk(tag + 'h1', row.iloc[7], [r.ref_menos_alt_d_hospitalizaciones_bajo], 1); chk(tag + 'h2', row.iloc[8], [r.ref_menos_alt_d_hospitalizaciones_alto], 1)
# S5
pp = pd.read_csv(os.path.join(B, 'bia_precio_pct_barrido.csv'))
for i, row in T('TableS11_pct_price.csv').iterrows():
    r = pp.iloc[i]; chk(f'S5 {i}', row.iloc[0], [r.precio_pct_usd], 1); chk(f'S5 {i}c', row.iloc[2], [abs(r.ref_menos_alt_dcost_acum_3a_cop) / 1e6], 1)
# S6
na = pd.read_csv(os.path.join(B, 'bia_nacional_TratarATodos_menos_alternativa_SUPUESTO.csv'), dtype={'horizonte_anios': str}); SC = {'Low': 'bajo', 'Base': 'base', 'High': 'alto'}
for _, row in T('TableS13_national_ASSUMPTION.csv').iterrows():
    r = na[(na.alternativa == AL[row.iloc[0]]) & (na.adopcion == 'media') & (na.horizonte_anios == '3')].iloc[0]; s = SC[row.iloc[1]]; tag = 'S6 ' + '/'.join(row.iloc[:2])
    chk(tag + 'N', row.iloc[2], [r[f'N_{s}_por_anio']], 0); chk(tag + 'c', row.iloc[3], [r[f'costo_cop_millones{sf}_{s}']], 0); chk(tag + 'f', row.iloc[4], [r[f'falsos_negativos{sf}_{s}']], 1); chk(tag + 'h', row.iloc[5], [r[f'hospitalizaciones{sf}_{s}']], 0); chk(tag + 'd', row.iloc[6], [r[f'muertes_tardio{sf}_{s}']], 2)
# S7
rr = pd.read_csv(os.path.join(B, 'ref_Rochester', 'bia_Rochester_menos_alternativa.csv')); AR = {'AAP+PCT': 'AAP+PCT', 'AAP+CRP': 'AAP+PCR', 'PECARN': 'PECARN', 'Step-by-Step': 'Step-by-Step', 'Treat-all': 'Tratar a todos'}
for _, row in T('TableS6_Rochester_reference.csv').iterrows():
    r = rr[(rr.alternativa == AR[row.iloc[0]]) & (rr.especificidad == 'combinadas (MS2)') & rr.escenario_mortalidad.str.startswith('MS2') & rr.escenario.str.contains('3 anios')].iloc[0]; tag = 'S7 ' + row.iloc[0]
    q = lambda c, sc=1: [r[c.replace('IC', '')] / sc if False else None]
    def tr(c, sc=1): return [r[c + '_Rochester_menos_alternativa'.replace('_Rochester', '_Rochester') if False else c] / sc]
    chk(tag + 'c', row.iloc[1], [r.costo_cop_Rochester_menos_alternativa / 1e6, r.IC95_PSA_costo_cop_Rochester_menos_alternativa_p2_5 / 1e6, r.IC95_PSA_costo_cop_Rochester_menos_alternativa_p97_5 / 1e6], 1)
    chk(tag + 'f', row.iloc[2], [r.falsos_negativos_Rochester_menos_alternativa, r.IC95_PSA_falsos_negativos_Rochester_menos_alternativa_p2_5, r.IC95_PSA_falsos_negativos_Rochester_menos_alternativa_p97_5], 2)
    chk(tag + 'h', row.iloc[3], [r.hospitalizaciones_Rochester_menos_alternativa, r.IC95_PSA_hospitalizaciones_Rochester_menos_alternativa_p2_5, r.IC95_PSA_hospitalizaciones_Rochester_menos_alternativa_p97_5], 1)
    chk(tag + 'dp', row.iloc[4], [r.muertes_tardio_Rochester_menos_alternativa], 4)
    chk(tag + 'dm', row.iloc[5], [r.muertes_tardio_Rochester_menos_alternativa_PSA_mediana, r.IC95_PSA_muertes_tardio_Rochester_menos_alternativa_p2_5, r.IC95_PSA_muertes_tardio_Rochester_menos_alternativa_p97_5], 3)
# T1: IC de Wilson alrededor del punto combinado (sens. y espec.) con n = conteos combinados; costos de por vida en la tabla de costos
from math import sqrt
def wilson(p, n, z=1.959964):
    d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d; return c - h, c + h
PT = {'AAP+PCT': (0.905, 0.552, 162, 8172), 'AAP+CRP': (0.962, 0.43551, 156, 9080), 'PECARN': (0.945, 0.499, 73, 3323), 'Step-by-Step': (0.917, 0.543, 85, 2771), 'Rochester': (0.816, 0.445, 87, 2098)}
for _, row in T('Table1A_strategies.csv').iterrows():
    if row.iloc[0] not in PT: continue
    se, sp, npos, nneg = PT[row.iloc[0]]; lo, hi = wilson(se, npos); lo2, hi2 = wilson(sp, nneg)
    chk('T1 Se ' + row.iloc[0], row.iloc[2], [se, lo, hi], 3); chk('T1 Sp ' + row.iloc[0], row.iloc[3], [sp, lo2, hi2], 3)
ms2 = pd.read_csv('/home/claude/ms/code/ms2_outputs/table2_base_case.csv').set_index('strategy'); M = {'AAP+PCT': 'AAP with PCT', 'AAP+CRP': 'AAP with CRP', 'PECARN': 'PECARN', 'Step-by-Step': 'Step-by-Step', 'Rochester': 'Rochester', 'Treat-all': 'Treat all'}
for _, row in T('TableS3C_lifetime_cost.csv').iterrows():
    k = M[row.iloc[0]]; chk('S3C usd ' + k, row.iloc[1], [ms2.loc[k, 'cost_usd']], 0); chk('S3C cop ' + k, row.iloc[2], [ms2.loc[k, 'cost_usd'] * 3468.37 / 1000], 1)
for (_, row), e in zip(T('TableS3B_episode_costs.csv').iterrows(), [737, 1276, 4463, None, None, None, None, None]):
    if e: chk('S3B usd', row.iloc[2], [e], 0)
# Tabla 3A: razon por anio de vida perdido = mediana por muerte / 76.6, IC del CSV (0 %)
for _, row in t3.iterrows():
    r = S(AL[row.iloc[0]]); chk('T3A avp med ' + row.iloc[0], row.iloc[4], [r['cop_evitado_por_muerte_tardio_adicional_PSA_mediana'] / 76.6 / 1e6, r['cop_evitado_por_AVP_adicional_0pct_IC95_PSA_p2_5'] / 1e6, r['cop_evitado_por_AVP_adicional_0pct_IC95_PSA_p97_5'] / 1e6], 1)
# Tabla S7 (univariado): muertes deterministicas = FN x pm x letalidad x (RR - 1)
for i, row in T('TableS7_one_way.csv').iloc[:len(tor)].iterrows():
    r = tor.iloc[i]; nm_ = r.parametro; pm, mt, rr_ = 0.2029, 0.0708, 2.0
    def dd(fn, lo_):
        a, b, c = pm, mt, rr_
        if nm_.startswith('Letalidad'): b = lo_
        if nm_.startswith('Meningitis entre'): a = lo_
        if nm_.startswith('RR de retraso'): c = lo_
        return fn * a * b * (c - 1)
    chk(f'S4 d lo {i}', row.iloc[9], [dd(r.ref_menos_alt_d_falsos_negativos_bajo, r.valor_bajo)], 4); chk(f'S4 d hi {i}', row.iloc[10], [dd(r.ref_menos_alt_d_falsos_negativos_alto, r.valor_alto)], 4)
# bdd (independiente): muertes = FN x (pm x mt x (RR-1) + (1-pm) x bdd), FN = -0.025 x (1 - 0.9050) x 1000 x 1.1 sobre 3 anios (adopcion 0.2+0.4+0.5)
_t = T('TableS7_one_way.csv').iloc[len(tor):]
_f = -(0.025 * (1 - 0.905) * 1000) * 1.1
for _, row in _t.iterrows():
    lo_, hi_ = [float(row.iloc[1]), float(row.iloc[2])]
    for v, cell in ((lo_, row.iloc[9]), (hi_, row.iloc[10])): chk('S4 bdd ' + str(v), cell, [_f * (0.2029 * 0.0708 + (1 - 0.2029) * v)], 4)
# Tabla S9 nacional: mediana PSA escalada
for _, row in T('TableS13_national_ASSUMPTION.csv').iterrows():
    r = na[(na.alternativa == AL[row.iloc[0]]) & (na.adopcion == 'media') & (na.horizonte_anios == '3')].iloc[0]; s_ = SC[row.iloc[1]]; q = S(AL[row.iloc[0]])
    chk('S9 med ' + '/'.join(row.iloc[:2]), row.iloc[7], [r[f'muertes_tardio{sf}_{s_}'] * q['muertes_tardio' + sf + '_PSA_mediana'] / q['muertes_tardio' + sf]], 2)
print(f'{n} celdas numericas comparadas; {len(bad)} discrepancias')
for b in bad[:30]: print(b)
sys.exit(1 if bad else 0)
