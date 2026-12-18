"""Verificacion INDEPENDIENTE (R m4): recalcula 5 celdas de bia_escenarios.csv sin importar el modelo (tarifas SOAT 2026,
arbol, tabla de vida Gompertz-Makeham y secuelas con supervivencia reimplementados aqui). Tolerancia 1e-6 relativa."""
import os, sys, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ms4_alias
from scipy.optimize import brentq
sc = ms4_alias.read_old(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outputs', 'bia', 'bia_escenarios.csv'))
ed, val, daily, ic, ward, icu, lp, bc, cbc, crp, ua, us, eeg, abr, fu, th, ped, aud, imp = 90100, 67700, 91600, 87400, 383500, 2269200, 292800, 108300, 37900, 77000, 124100, 185300, 110800, 277400, 79100, 35100, 79100, 55200, 57800
vial, prev, pm, mt, sqt, RRd = 15000, 0.025, 0.2029, 0.0708, 0.11, 2.0
md, sqd = min(mt * RRd, .9), min(sqt * RRd, .9)
def qx():
    def f(c):
        q = np.array([0.012] + [1 - np.exp(-(0.0005 + c * np.exp(0.085 * x))) for x in range(1, 100)]); l = np.cumprod(np.r_[1, 1 - q[:-1]]); return (l * (1 - q / 2)).sum() - 76.6, q
    return f(brentq(lambda c: f(c)[0], 1e-7, 1e-2))[1]
Q = qx()
deaf = 96 * th + abr + 2 * aud + 2 * imp + 2 * ic; mild = 144 * th + 3 * ic + 4 * ped; sev = 288 * th + 6 * ic + 6 * ped + eeg + 5 * (ward + daily) + val
def seq_year(t):   # costo medico anual esperado por lactante con secuela en el anio t, con supervivencia a mitad de ciclo
    return sum(c / 3 * (np.prod(1 - Q[:t]) + np.prod(1 - Q[:t + 1])) / 2 for c in (deaf, mild, sev))
c_fp = val + lp + 4 * (ward + daily) + 12 * vial + cbc + crp
c_b = val + lp + 7 * (ward + daily) + 21 * vial + bc + 2 * (cbc + crp) + ic
c_m = 20 * ward + icu + 21 * daily + ed + val + 3 * ic + 2 * lp + 3 * bc + 4 * cbc + 4 * crp + ua + 2 * us + eeg + abr + 63 * vial
ret = ed + cbc + crp + bc + ua
def strat(tests, se, sp):
    tp, fn, fp, tn = prev * se, prev * (1 - se), (1 - prev) * (1 - sp), (1 - prev) * sp
    c = ed + sum(tests) + fp * c_fp + tn * fu + tp * ((1 - pm) * c_b + pm * c_m) + fn * (fu + ret + (1 - pm) * (c_b + 2 * (ward + daily)) + pm * (c_m + 2 * (ward + daily)))
    w = tp * pm * (1 - mt) * sqt + fn * pm * (1 - md) * sqd
    return dict(c=c, w=w, miss=fn * 1000, hosp=(tp + fp) * 1000)
def S(spec):
    p = {'comb': ((0.905, 0.552), (0.962, 0.4355)), 'rev': ((97 / 105, 4225 / 6665), (113 / 118, 872 / 2377)), 'ind': ((50 / 57, 704 / 1507), (77 / 78, 989 / 1949))}[spec]
    return dict(PCT=strat([cbc, ua, bc, 162000], *p[0]), PCR=strat([cbc, ua, bc, crp], *p[1]), TA=strat([cbc, ua, bc], 1.0, 0.0))
def cum_H(spec, f, H, ad=(.2, .4, .5, .55, .6)):
    s = S(spec); cur = lambda k: f * s['TA'][k] + (1 - f) * s['PCR'][k]
    cost = miss = hosp = 0.0
    for t in range(H):
        a = ad[t]; dc = a * (s['PCT']['c'] - cur('c')); dw = a * (s['PCT']['w'] - cur('w'))
        cost += 1000 * (dc + sum(dw * seq_year(j) for j in range(H - t)))     # secuelas t..H-1
        miss += a * (s['PCT']['miss'] - cur('miss')); hosp += a * (s['PCT']['hosp'] - cur('hosp'))
    return cost, miss, hosp
def f_of(spec, h): hr = S(spec)['PCR']['hosp']; return (h - hr) / (1000 - hr)   # f recalculado con las especificidades del juego (B1)
LA = 'Mezcla actual->PCT (residual PCR, ILUSTRATIVO)'
cells = [('comb', 0.0, 3, 'PCR->PCT', 'residual puro (h = h_R)'), ('comb', f_of('comb', 850), 5, LA, 'h=850 (ilustrativo)'), ('rev', f_of('rev', 700), 3, LA, 'h=700 (ilustrativo)'),
         ('ind', f_of('ind', 700), 3, LA, 'h=700 (ilustrativo)'), ('ind', 0.0, 5, 'PCR->PCT', 'residual puro (h = h_R)')]
nm = {'comb': 'combinadas (MS2)', 'rev': 'REVISE II 29-60 d', 'ind': 'cohortes individuales (Velasco / Montreal)'}
ok = True
for spec, f, H, lab, cal in cells:
    c, m, h = cum_H(spec, f, H); r = sc[(sc.especificidad == nm[spec]) & (sc.comparador == lab) & (sc.calibracion == cal) & (sc.horizonte.astype(str) == str(H)) & (sc.adopcion == 'media')].iloc[0]
    good = all(abs(a - b) <= 1e-6 * max(1, abs(b)) for a, b in ((c, r.dcost_cop), (m, r.dmissed), (h, r.dhosp))); ok &= good
    print(f"[{'OK' if good else 'FALLA'}] {nm[spec][:12]} {lab[:22]} {cal[:20]} H{H}: costo {c:,.1f} vs {r.dcost_cop:,.1f}; falsos negativos {m:.4f} vs {r.dmissed:.4f}; hospitalizaciones {h:.3f} vs {r.dhosp:.3f}")
# Base TRATAR A TODOS (motor generalizado): Tratar a todos - alternativa, recalculo independiente de Rochester, AAP+PCR y AAP+PCT (adopcion plena anio indice y 3 anios media)
OUTD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outputs', 'bia')
RBt = pd.read_csv(os.path.join(OUTD, 'bia_TratarATodos_menos_alternativa.csv')); RBt['h'] = RBt.horizonte_anios.astype(str)
RBt = RBt[(RBt.especificidad == 'combinadas (MS2)') & RBt.escenario_mortalidad.str.startswith('MS2')]
s0 = S('comb'); s0['RO'] = strat([cbc, ua, bc], .816, .445)
def dth(se): tp, fn = prev * se, prev * (1 - se); return 1000 * (tp * pm * mt + fn * pm * md)
SE_ = {'PCT': .905, 'PCR': .962, 'RO': .816, 'TA': 1.0}
for k_ in s0: s0[k_]['death'] = dth(SE_[k_])
def cumTA(alt, H, ad):
    cost = fn = hosp = mtd = 0.0
    for t in range(H):
        a = ad[t]; dc = s0[alt]['c'] - s0['TA']['c']; dw = s0[alt]['w'] - s0['TA']['w']
        cost += -1000 * a * (dc + dw * sum(seq_year(j) for j in range(H - t))); fn += a * (s0['TA']['miss'] - s0[alt]['miss']); hosp += a * (s0['TA']['hosp'] - s0[alt]['hosp']); mtd += a * (s0['TA']['death'] - s0[alt]['death'])
    return cost, fn, hosp, mtd
LE0 = sum((np.prod(1 - Q[:t]) + np.prod(1 - Q[:t + 1])) / 2 for t in range(len(Q)))
for alt, nmk in (('AAP+PCT', 'PCT'), ('AAP+PCR', 'PCR'), ('Rochester', 'RO')):
    for lab_, adn, H in (('plena anio indice', 'plena (sin rampa)', 1), ('media 3 anios', 'media', 3)):
        ad_ = (1., 1., 1., 1., 1.) if adn.startswith('plena') else (.2, .4, .5, .55, .6)
        c_, f_, h_, m_ = cumTA(nmk, H, ad_); row = RBt[(RBt.alternativa == alt) & (RBt.adopcion == adn) & (RBt.h == ('anio indice' if adn.startswith('plena') else '3'))].iloc[0]
        good = abs(c_ - row.costo_cop_TratarATodos_menos_alternativa) <= 1e-6 * abs(c_) and abs(f_ - row.falsos_negativos_TratarATodos_menos_alternativa) <= 1e-6 and abs(h_ - row.hospitalizaciones_TratarATodos_menos_alternativa) <= 1e-6 and abs(m_ - row.muertes_tardio_TratarATodos_menos_alternativa) <= 1e-8
        good &= abs(m_ * LE0 - row.AVP_TratarATodos_menos_alternativa_0pct) <= 1e-6 and abs(c_ / -f_ - row.cop_evitado_por_falso_negativo_adicional) <= 1e-6 * abs(c_ / f_) and abs(c_ / -m_ - row.cop_evitado_por_muerte_tardio_adicional) <= 1e-6 * abs(c_ / m_); ok &= good
        print(f"[{'OK' if good else 'FALLA'}] Tratar a todos - {alt} {lab_}: costo {c_/1e6:,.2f} M vs {row.costo_cop_TratarATodos_menos_alternativa/1e6:,.2f} M; falsos negativos {f_:.4f} vs {row.falsos_negativos_TratarATodos_menos_alternativa:.4f}; hospitalizaciones {h_:.3f} vs {row.hospitalizaciones_TratarATodos_menos_alternativa:.3f}; muertes tardio {m_:.5f} vs {row.muertes_tardio_TratarATodos_menos_alternativa:.5f}; COP por falso negativo adicional y por muerte tardio adicional y AVP (0%) coinciden")
# poblacion y total nacional (SUPUESTO): N = 453901 x tasa/1000 x proporcion, sin otro factor de termino
nat = ms4_alias.read_old(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outputs', 'bia', 'bia_nacional_rango_SUPUESTO.csv'))
for k, rate, pr in (('bajo', 6, .67), ('base', 11.5, .77), ('alto', 17, .88)):
    N = 453901 * rate / 1000 * pr; c, m, h = cum_H('comb', 0.0, 3)
    r = nat[(nat.comparador == 'PCR->PCT') & (nat.horizonte == 3)].iloc[0]
    good = abs(c * N / 1000 / 1e6 - r[f'dcost_{k}_cop_millones']) < 1e-6 and abs(m * N / 1000 - r[f'dmissed_{k}']) < 1e-6; ok &= good
    print(f"[{'OK' if good else 'FALLA'}] nacional {k}: N={N:,.0f}; PCR->PCT H3 {c*N/1000/1e6:,.1f} millones COP vs {r[f'dcost_{k}_cop_millones']:,.1f}; falsos negativos {m*N/1000:.2f} vs {r[f'dmissed_{k}']:.2f}")
print('VERIFICACION:', 'OK' if ok else 'FALLA')
