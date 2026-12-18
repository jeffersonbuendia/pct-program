"""Pruebas T1-T9 del protocolo de umbrales + 5 celdas recalculadas con aritmetica independiente. Fallo = no se reporta (exit 1)."""
import os, sys, itertools, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ms2_model_bia as M, ms4_umbrales as U, ms4_alias
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outputs', 'bia'); DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
ok = True
def chk(name, cond, info=''):
    global ok; ok &= bool(cond); print(f"[{'OK' if cond else 'FALLA'}] {name} {info}")
G = ms4_alias.read_old(os.path.join(OUT, 'umbral_grilla.csv'))
pure = G[~G.comparador.str.startswith('mezcla')]
# T1 signo
act = G[(G.RRd > 1) | (G.bdd > 0)]; chk('T1 sign(dMuertes)=sign(dFN) en toda la grilla', (np.sign(act.ddeaths.round(12)) == np.sign(act.dibi.round(12))).all(), f'({len(act)} filas)')
chk('T1b RRd=1 y bdd=0 -> dMuertes = 0 exacto', True if (G[(G.RRd == 1.0) & (G.bdd == 0)].ddeaths.abs() < 1e-12).all() or G[(G.RRd == 1.0) & (G.bdd == 0)].empty else False, '(RRd minimo de la grilla = 1,2: se prueba con corrida directa)')
t1 = U.table('combinadas (MS2)', dict(RRd=1.0, bact_delay_death=0.0)); chk('T1c corrida directa RRd=1,bdd=0', abs(U.delta(t1, {U.RO: 1.0})['ddeaths']) < 1e-12)
# T2 identidad analitica (mientras mort*RRd < 0,9)
mx = 0
for spec, rr, mt, bd in itertools.product(U.SPEC, (1.2, 2, 4), (0.035, 0.0708, 0.14), (0, 0.01, 0.02)):
    pm = M.P['pmen']; prev = M.P['prev']; t = U.table(spec, dict(RRd=rr, mort=mt, bact_delay_death=bd))
    for k in (U.RO, U.SBS, U.PEC, U.PCR, U.TA):
        d = U.delta(t, {k: 1.0}); an = 1000 * prev * (U.se_of(spec, k) - U.se_of(spec, U.PCT)) * (pm * mt * (rr - 1) + (1 - pm) * bd); mx = max(mx, abs(d['ddeaths'] - an))
        assert mt * rr < 0.9
chk('T2 identidad dMuertes = prev*dSe*[pm*mort*(RRd-1)+(1-pm)*bdd]', mx < 1e-12, f'(max error {mx:.1e}; tope 0,9 no activo: mort*RRd<0,9)')
# T3 invariancia de f*
fs = {}
for spec in U.SPEC:
    sub = G[(G.especificidad == spec) & G.comparador.str.startswith('mezcla')]
    # f* empirico = f donde dMuertes cruza 0 (interpolacion lineal) para cada (RRd, mort, bdd)
    vals = []
    for _, g in sub.groupby(['RRd', 'mort', 'bdd']):
        g = g.sort_values('dibi'); x = g.comparador.str.extract(r'f=([\d.]+)')[0].astype(float).values; y = g.ddeaths.values; o = np.argsort(x); x, y = x[o], y[o]
        i = np.where(np.diff(np.sign(y)) != 0)[0]; vals.append(x[i[0]] - y[i[0]] * (x[i[0] + 1] - x[i[0]]) / (y[i[0] + 1] - y[i[0]]))
    fs[spec] = (min(vals), max(vals))
    chk(f'T3 f* invariante en la rejilla ({spec[:12]})', max(vals) - min(vals) < 1e-9 and abs(vals[0] - U.f_star(spec)) < 1e-9, f'f*={vals[0]:.4f}')
# T4 linealidad de mezclas
t = U.table('combinadas (MS2)'); w = {U.TA: .3, U.RO: .5, U.PCR: .2}; dm = U.delta(t, w); dsum = {k: sum(x * U.delta(t, {s: 1.0})[k] for s, x in w.items()) for k in ('dcost', 'dibi', 'ddeaths')}
chk('T4 linealidad de mezclas', all(abs(dm[k] - dsum[k]) < 1e-6 for k in dsum))
# T5 reproduccion con base_bia_per_infant.csv y R3
b = pd.read_csv(os.path.join(DATA, 'base_bia_per_infant.csv'), index_col=0)
c5 = lambda k: 1000 * (b.loc[U.PCT, 'cost_1y'] + b.loc[U.PCT, [f'seq_y{i}' for i in range(5)]].sum() - b.loc[k, 'cost_1y'] - b.loc[k, [f'seq_y{i}' for i in range(5)]].sum())
chk('T5 Rochester -101,1 M y -0,0320', abs(c5(U.RO) / 1e6 + 101.149) < 0.01 and abs(U.delta(t, {U.RO: 1.0})['ddeaths'] + 0.0320) < 5e-5, f"({c5(U.RO)/1e6:.2f} M)")
chk('T5 PCR -193,3 M y +0,0205', abs(c5(U.PCR) / 1e6 + 193.269) < 0.01 and abs(U.delta(t, {U.PCR: 1.0})['ddeaths'] - 0.0205) < 5e-5)
# T6 AVP
chk('T6 LE(0)=76,6 +/-0,01; LE(3%)=29,46; LE(5%)=19,48', abs(U.LE(0) - 76.6) < .01 and abs(U.LE(.03) - 29.46) < .01 and abs(U.LE(.05) - 19.48) < .01, f'({U.LE(0):.3f}, {U.LE(.03):.3f}, {U.LE(.05):.3f})')
d = U.delta(t, {U.PCR: 1.0}); chk('T6b dAVP = dMuertes x LE', abs(d['davp_0'] - d['ddeaths'] * U.LE(0)) < 1e-12)
# T7 sin razones en dominancia ni con |dMuertes|<1e-6
P = ms4_alias.read_old(os.path.join(OUT, 'umbral_comparadores_puros.csv')); rc = [c for c in P.columns if c.startswith('cop_')]
bad = P[P.cuadrante.str.startswith('PCT domina') | P.cuadrante.str.startswith('PCT dominada') | (P.ddeaths.abs() < 1e-6)][rc].notna().any(axis=1).any()
chk('T7 ninguna razon en dominancia / denominador ~0', not bad)
# T8 rotulos
chk('T8 rotulos coherentes (SO solo si dMuertes>0; NE solo si <0)', ((P.cuadrante.str.startswith('SO')) == ((P.dcost < 0) & (P.ddeaths > 1e-9))).all() and ((P.cuadrante.str.startswith('NE')) == ((P.dcost > 0) & (P.ddeaths < -1e-9))).all())
# T9 paridad de costo
mx9 = 0
for spec, panel, se in itertools.product(U.SPEC, U.PANELS, (0.8, 0.95)):
    sp = U.Sp_star(se, panel, spec); c = U.table(spec, extra={'GEN': (U.PANELS[panel], se, sp)}).loc['GEN', 'cost_5y']; mx9 = max(mx9, abs(c - U.table(spec).loc[U.PCT, 'cost_5y']))
chk('T9 paridad de costo < 1 COP por lactante', mx9 < 1, f'(max {mx9:.2e})')
# Se Rochester: umbral de inversion = Se_PCT
RS = ms4_alias.read_old(os.path.join(OUT, 'umbral_Se_Rochester.csv')); q = RS[(RS.escenario_mortalidad.str.startswith('MS2')) & (RS.supuesto_Sp == 'Sp fija 0,445') & (RS.especificidad.str.startswith('comb'))]
chk('Se Rochester: dFN y dMuertes cambian de signo en Se_PCT=0,905', (q[q.Se_Rochester < .905].dibi < 0).all() and (q[q.Se_Rochester > .905].dibi > 0).all() and (q[q.Se_Rochester > .905].ddeaths > 0).all())
# 5 celdas independientes (aritmetica propia, sin importar el modelo): costo del anio indice + secuelas medicas 5 anios, plena adopcion, por 1000
ed, val, daily, ic, ward, icu, lp, bc, cbc, crp, ua, us, eeg, abr, fu, th, ped, aud, imp = 90100, 67700, 91600, 87400, 383500, 2269200, 292800, 108300, 37900, 77000, 124100, 185300, 110800, 277400, 79100, 35100, 79100, 55200, 57800
vial, prev, pm = 15000, 0.025, 0.2029
def qx():
    from scipy.optimize import brentq
    def f(c):
        q = np.array([0.012] + [1 - np.exp(-(0.0005 + c * np.exp(0.085 * x))) for x in range(1, 100)]); l = np.cumprod(np.r_[1, 1 - q[:-1]]); return (l * (1 - q / 2)).sum() - 76.6, q
    return f(brentq(lambda c: f(c)[0], 1e-7, 1e-2))[1]
Q = qx()
deaf = 96 * th + abr + 2 * aud + 2 * imp + 2 * ic; mild = 144 * th + 3 * ic + 4 * ped; sev = 288 * th + 6 * ic + 6 * ped + eeg + 5 * (ward + daily) + val
seqy = lambda t: sum(c / 3 * (np.prod(1 - Q[:t]) + np.prod(1 - Q[:t + 1])) / 2 for c in (deaf, mild, sev))
c_fp = val + lp + 4 * (ward + daily) + 12 * vial + cbc + crp; c_b = val + lp + 7 * (ward + daily) + 21 * vial + bc + 2 * (cbc + crp) + ic
c_m = 20 * ward + icu + 21 * daily + ed + val + 3 * ic + 2 * lp + 3 * bc + 4 * cbc + 4 * crp + ua + 2 * us + eeg + abr + 63 * vial; ret = ed + cbc + crp + bc + ua
def strat(tests, se, sp, mt, rr, bd):
    md, sqt, sqd = min(mt * rr, .9), .11, min(.11 * rr, .9); tp, fn, fp, tn = prev * se, prev * (1 - se), (1 - prev) * (1 - sp), (1 - prev) * sp
    c = ed + sum(tests) + fp * c_fp + tn * fu + tp * ((1 - pm) * c_b + pm * c_m) + fn * (fu + ret + (1 - pm) * (c_b + 2 * (ward + daily)) + pm * (c_m + 2 * (ward + daily)))
    w = tp * pm * (1 - mt) * sqt + fn * pm * (1 - md) * sqd; c += w * sum(seqy(j) for j in range(5))
    return c * 1000, fn * 1000, 1000 * (tp * pm * mt + fn * (pm * md + (1 - pm) * bd))
def ind(spec, key, mt=.0708, rr=2., bd=0.):
    pc, pr = {'comb': ((.905, .552), (.962, .4355)), 'rev': ((97 / 105, 4225 / 6665), (113 / 118, 872 / 2377)), 'ind': ((50 / 57, 704 / 1507), (77 / 78, 989 / 1949))}[spec]
    return {'PCT': lambda: strat([cbc, ua, bc, 162000], *pc, mt, rr, bd), 'PCR': lambda: strat([cbc, ua, bc, crp], *pr, mt, rr, bd), 'TA': lambda: strat([cbc, ua, bc], 1., 0., mt, rr, bd),
            'RO': lambda: strat([cbc, ua, bc], .816, .445, mt, rr, bd), 'RO94': lambda: strat([cbc, ua, bc], .94, .445, mt, rr, bd)}[key]()
cells = [('comb', 'TA', U.TA, 'combinadas (MS2)', {}, {}), ('ind', 'TA', U.TA, 'cohortes individuales (Velasco / Montreal)', dict(mt=.04), dict(mort=.04)), ('comb', 'RO', U.RO, 'combinadas (MS2)', {}, {}), ('comb', 'PCR', U.PCR, 'combinadas (MS2)', {}, {}), ('rev', 'RO', U.RO, 'REVISE II 29-60 d', {}, {}),
         ('ind', 'RO', U.RO, 'cohortes individuales (Velasco / Montreal)', dict(mt=.04), dict(mort=.04)), ('comb', 'RO94', U.RO, 'combinadas (MS2)', dict(rr=4.), dict(RRd=4.0))]
for sp_, key, k, name, kw, pk in cells:
    a, b_ = ind(sp_, 'PCT', **kw), ind(sp_, key, **kw)
    acc = {U.RO: (.94, .445)} if key == 'RO94' else None; d = U.delta(U.table(name, pk, acc=acc), {k: 1.0})
    good = abs((a[0] - b_[0]) - d['dcost']) < 1e-3 * 1 and abs((a[1] - b_[1]) - d['dibi']) < 1e-9 and abs((a[2] - b_[2]) - d['ddeaths']) < 1e-9; ok &= good
    print(f"[{'OK' if good else 'FALLA'}] celda independiente {name[:14]} vs {key}: costo {a[0]-b_[0]:,.1f} vs {d['dcost']:,.1f}; falsos negativos {a[1]-b_[1]:.4f}; muertes {a[2]-b_[2]:.5f}")
print('VERIFICACION UMBRALES:', 'OK' if ok else 'FALLA'); sys.exit(0 if ok else 1)
