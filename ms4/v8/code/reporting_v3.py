# Calculos de reporte para MS4 v3 (no modifican el modelo ni los CSV del BIA): desglose de costos por categoria,
# costos unitarios y por episodio, distribuciones del PSA. Usa las funciones/constantes de ms4/code/ms2_model_bia.py.
import os, sys, numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); CODE = os.path.join(H, '..', 'code'); sys.path.insert(0, CODE)
import ms2_model_bia as M
S_ = M.SOAT; P0 = M.P; V = P0['vial']
CATS = ['Initial visit and screening tests', 'Hospital bed-days', 'Antibiotics', 'Lumbar punctures', 'Other diagnostics, consultations and follow-up', 'Medical sequelae (first 5 years)']
def ep_cats(kind, p):
    c = dict.fromkeys(CATS, 0.0)
    if kind == 'fp':
        d = p['fp_days']; c[CATS[1]] = d * (S_['ward'] + S_['daily']); c[CATS[2]] = 3 * d * V; c[CATS[3]] = S_['lp']; c[CATS[4]] = S_['val'] + S_['cbc'] + S_['crp']
    elif kind == 'bact':
        d = p['bact_days']; c[CATS[1]] = d * (S_['ward'] + S_['daily']); c[CATS[2]] = 3 * d * V; c[CATS[3]] = S_['lp']; c[CATS[4]] = S_['val'] + S_['bc'] + 2 * (S_['cbc'] + S_['crp']) + S_['ic']
    elif kind == 'men':
        los, icu = p['men_los'], p['men_icu']
        c[CATS[1]] = (los - icu) * S_['ward'] + icu * S_['icu'] + los * S_['daily']; c[CATS[2]] = 3 * los * V; c[CATS[3]] = 2 * S_['lp']
        c[CATS[4]] = S_['ed'] + S_['val'] + 3 * S_['ic'] + 3 * S_['bc'] + 4 * S_['cbc'] + 4 * S_['crp'] + S_['ua'] + 2 * S_['us'] + S_['eeg'] + S_['abr']
    elif kind == 'return':
        c[CATS[4]] = S_['ed'] + S_['cbc'] + S_['crp'] + S_['bc'] + S_['ua']
    return c
def add(a, b, w=1.0):
    for k in b: a[k] = a.get(k, 0.0) + w * b[k]
def breakdown(p=None, acc=None):
    """Costo esperado por 1000 lactantes (COP 2026, sin descuento): ano de la consulta + secuelas medicas de los primeros 5 anos,
    por estrategia y categoria. Replica las lineas de costo de run_bia() y verifica que la suma coincide con run_bia()."""
    p = {**P0, **(p or {})}; acc = acc or {k: v[:2] for k, v in M.ACC_POOLED.items()}
    ref = M.run_bia(p, acc); out = {}
    for k in M.TESTS:
        se, sp = acc[k]; pr = p['prev']; pm = p['pmen']
        tp, fn, fp, tn = pr * se, pr * (1 - se), (1 - pr) * (1 - sp), (1 - pr) * sp
        c = dict.fromkeys(CATS, 0.0)
        c[CATS[0]] += S_['ed'] + sum(p['c_pct'] if t == 'pct' else S_[t] for t in M.TESTS[k])
        c[CATS[4]] += tn * S_['fu']
        add(c, ep_cats('fp', p), fp); add(c, ep_cats('bact', p), tp * (1 - pm)); add(c, ep_cats('men', p), tp * pm)
        c[CATS[4]] += fn * (S_['fu'])
        add(c, ep_cats('return', p), fn); add(c, ep_cats('bact', p), fn * (1 - pm)); add(c, ep_cats('men', p), fn * pm)
        c[CATS[1]] += fn * 2 * (S_['ward'] + S_['daily'])
        c[CATS[5]] = sum(ref.loc[k, f'seq_y{t}'] for t in range(M.NYEARS))
        tot = sum(c.values()); chk = ref.loc[k, 'cost_1y'] + c[CATS[5]]
        assert abs(tot - chk) < 1e-6 * max(1, chk), (k, tot, chk)
        out[k] = {kk: v * 1000 for kk, v in c.items()}
    return out
if __name__ == '__main__':
    b = breakdown(); df = pd.DataFrame(b).T / 1e6; df['Total'] = df.sum(axis=1); print(df.round(1).to_string())
    print((pd.DataFrame(b).T.div(pd.DataFrame(b).T.sum(axis=1), axis=0) * 100).round(1).to_string())
