#!/usr/bin/env python3
"""MS4: DiD / event study / triple difference of PCT use in Colombian infants after AAP 2021 (cut 2022-01).
Usage:  python ms4_did_analysis.py --simulate        (test on simulated data)
        python ms4_did_analysis.py --csv cubo.csv     (real RIPS monthly cube)
Columns: mes (YYYY-MM), edad_grupo, dx, personas_pct, personas_atendidas.
"""
import argparse, os, warnings
import numpy as np, pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

warnings.filterwarnings("ignore")
EDADES = ['0-28d', '29-90d', '3-11m', '1-17a']
DXS = ['IVU', 'sepsis_meningitis', 'fiebre_R50_P81', 'bronquiolitis']
EXPUESTOS = ['0-28d', '29-90d']
INDICACION = ['IVU', 'sepsis_meningitis', 'fiebre_R50_P81']
CUT = '2022-01'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outputs')

# ---------------- (1) simulation ----------------
def simulate(true_rr=1.8, seed=2):
    rng = np.random.default_rng(seed)
    meses = pd.period_range('2015-01', '2024-12', freq='M')
    base = {'0-28d': .30, '29-90d': .22, '3-11m': .08, '1-17a': .03}
    dxm = {'IVU': 1.0, 'sepsis_meningitis': 1.3, 'fiebre_R50_P81': 0.9, 'bronquiolitis': 0.4}
    size = {'0-28d': 3000, '29-90d': 6000, '3-11m': 25000, '1-17a': 80000}
    rows = []
    for i, m in enumerate(meses):
        covid = 0.55 if m.year in (2020, 2021) and (m >= pd.Period('2020-04') ) else 1.0
        for e in EDADES:
            for d in DXS:
                season = 1 + .25 * np.cos(2 * np.pi * (m.month - 6) / 12) * (1.5 if d == 'bronquiolitis' else .4)
                n = rng.poisson(size[e] * dxm[d] * .1 * covid * season * (1 + .002 * i))
                n = max(n, 1)
                p = min(base[e] * .5 * dxm[d] * (1 + .004 * i), .95)
                if m >= pd.Period(CUT) and e in EXPUESTOS and d in INDICACION:
                    p = min(p * true_rr, .95)
                mu = n * p
                k = rng.negative_binomial(50, 50 / (50 + mu)) if mu > 0 else 0   # overdispersed
                rows.append((str(m), e, d, min(k, n), n))
    return pd.DataFrame(rows, columns=['mes', 'edad_grupo', 'dx', 'personas_pct', 'personas_atendidas'])

# ---------------- (6) load + validate ----------------
def validate(df):
    req = ['mes', 'edad_grupo', 'dx', 'personas_pct', 'personas_atendidas']
    miss = [c for c in req if c not in df.columns]
    if miss: raise ValueError(f'Columnas faltantes: {miss}')
    if not df.mes.astype(str).str.fullmatch(r'\d{4}-\d{2}').all(): raise ValueError('mes debe ser YYYY-MM')
    for c, v in (('edad_grupo', EDADES), ('dx', DXS)):
        bad = set(df[c]) - set(v)
        if bad: raise ValueError(f'Valores inesperados en {c}: {bad}')
    for c in ('personas_pct', 'personas_atendidas'):
        if df[c].isna().any() or (df[c] < 0).any(): raise ValueError(f'{c}: NA o negativos')
    if (df.personas_pct > df.personas_atendidas).any(): raise ValueError('personas_pct > personas_atendidas')
    if (df.personas_atendidas == 0).any(): print('AVISO: filas con denominador 0 (se excluyen)')
    if df.duplicated(['mes', 'edad_grupo', 'dx']).any(): raise ValueError('Duplicados mes-edad-dx')
    full = len(df.mes.unique()) * len(EDADES) * len(DXS)
    if len(df) != full: print(f'AVISO: cubo incompleto ({len(df)} de {full} celdas)')
    return df

def load_csv(path):
    df = pd.read_csv(path, dtype={'mes': str}); return prepare(validate(df))

def prepare(df):
    df = df[df.personas_atendidas > 0].copy()
    p = pd.PeriodIndex(df.mes, freq='M')
    df['t'] = (p.year - 2015) * 12 + p.month - 1
    df['mon'] = p.month
    df['time_idx'] = df['t']
    df['covid'] = ((df.mes >= '2020-04') & (df.mes <= '2021-12')).astype(int)
    df['exp'] = df.edad_grupo.isin(EXPUESTOS).astype(int)
    df['ind'] = df.dx.isin(INDICACION).astype(int)
    df['stratum'] = df.edad_grupo + '|' + df.dx
    df['log_off'] = np.log(df.personas_atendidas)
    return df.reset_index(drop=True)

# ---------------- (2) NB GLM ----------------
def fit_nb(formula, d):
    d = d.copy()
    # alpha by ML from discrete NB2, then GLM NB with that alpha
    y, X = __import__('patsy').dmatrices(formula, d, return_type='dataframe')
    try:
        nb = sm.NegativeBinomial(y, X, offset=d.log_off.values).fit(disp=0, maxiter=200)
        alpha = float(nb.params['alpha'])
    except Exception:
        alpha = 0.1
    alpha = min(max(alpha, 1e-4), 10)
    m = sm.GLM(y, X, family=sm.families.NegativeBinomial(alpha=alpha), offset=d.log_off.values)
    # robust SE clustered by month
    res = m.fit(cov_type='cluster', cov_kwds={'groups': d.t.values})
    return res, alpha

def rr(res, term):
    b, se = res.params[term], res.bse[term]
    return np.exp(b), np.exp(b - 1.96 * se), np.exp(b + 1.96 * se), res.pvalues[term]

BASE = 'personas_pct ~ C(stratum) + t + C(mon) + covid'

def did_main(df, post_col='post'):
    d = df[df.dx.isin(INDICACION)].copy()
    d['post'] = (d.mes >= CUT).astype(int); d['expost'] = d.exp * d.post
    res, a = fit_nb(BASE + ' + post + expost', d)
    return rr(res, 'expost'), a

def did_by_dx(df):
    out = {}
    for dx in DXS:
        d = df[df.dx == dx].copy(); d['post'] = (d.mes >= CUT).astype(int); d['expost'] = d.exp * d.post
        res, a = fit_nb(BASE + ' + post + expost', d); out[dx] = rr(res, 'expost')
    return out

# ---------------- (3) event study ----------------
def event_study(df, dxset=INDICACION, ref='2021H2'):
    d = df[df.dx.isin(dxset)].copy()
    d['semestre'] = d.mes.str[:4] + np.where(d.mon <= 6, 'H1', 'H2')
    sems = sorted(d.semestre.unique()); sems = [s for s in sems if s != ref]
    terms = []
    for s in sems:
        c = 'es_' + s; d[c] = ((d.semestre == s) & (d.exp == 1)).astype(int); terms.append(c)
    d['post'] = (d.mes >= CUT).astype(int)
    res, a = fit_nb(BASE + ' + post + ' + ' + '.join(terms), d)
    rows = [(s, *rr(res, 'es_' + s)[:3]) for s in sems]
    rows.append((ref, 1, 1, 1))
    return pd.DataFrame(rows, columns=['semestre', 'rr', 'lo', 'hi']).sort_values('semestre').reset_index(drop=True)

def plot_event(es, path, title='Event study: 0-90d vs mayores (IVU/sepsis/fiebre)'):
    fig, ax = plt.subplots(figsize=(9, 4.5))
    x = np.arange(len(es))
    ax.errorbar(x, es.rr, yerr=[es.rr - es.lo, es.hi - es.rr], fmt='o', color='#1f4e79', capsize=3)
    ax.axhline(1, color='gray', ls='--'); ax.set_yscale('log')
    cut = list(es['semestre']).index('2022H1') - .5
    ax.axvline(cut, color='crimson', ls=':', label='Guia AAP 2021 (corte 2022-01)')
    ax.set_xticks(x); ax.set_xticklabels(es['semestre'], rotation=60)
    ax.set_ylabel('RR relativo (ref. 2021H2)'); ax.set_title(title); ax.legend()
    fig.tight_layout(); fig.savefig(path, dpi=150); plt.close(fig)

# ---------------- (4) triple difference ----------------
def triple_diff(df):
    d = df.copy(); d['post'] = (d.mes >= CUT).astype(int)
    d['expost'] = d.exp * d.post; d['indpost'] = d.ind * d.post; d['ddd'] = d.exp * d.ind * d.post
    # exp:ind absorbed by stratum FE; ind x t and exp x t not included (strata share trends)
    res, a = fit_nb(BASE + ' + post + expost + indpost + ddd', d)
    return rr(res, 'ddd'), a

# ---------------- (5) placebos ----------------
def placebo(df, fake):
    d = df[(df.mes < CUT) & df.dx.isin(INDICACION)].copy()
    d['post'] = (d.mes >= fake).astype(int); d['expost'] = d.exp * d.post
    res, a = fit_nb(BASE + ' + post + expost', d)
    return rr(res, 'expost')

def fmt(r): return f'RR {r[0]:.3f} (IC95 {r[1]:.3f}-{r[2]:.3f}), p={r[3]:.3g}'

def run(df, tag=''):
    os.makedirs(OUT, exist_ok=True)
    res = {}
    r, a = did_main(df); res['did'] = r; print('DiD principal (indicaciones):', fmt(r), f'alpha={a:.3f}')
    res['by_dx'] = did_by_dx(df)
    for k, v in res['by_dx'].items(): print(f'  DiD {k}:', fmt(v))
    r, a = triple_diff(df); res['ddd'] = r; print('Triple dif (vs bronquiolitis):', fmt(r))
    res['placebo'] = {}
    for f in ('2019-01', '2020-01'):
        res['placebo'][f] = placebo(df, f); print(f'Placebo {f}:', fmt(res['placebo'][f]))
    es = event_study(df); es.to_csv(os.path.join(OUT, f'ms4_event_study{tag}.csv'), index=False)
    plot_event(es, os.path.join(OUT, f'ms4_event_study{tag}.png'))
    esb = event_study(df, ['bronquiolitis'])
    plot_event(esb, os.path.join(OUT, f'ms4_event_study_bronquiolitis{tag}.png'), 'Event study control negativo: bronquiolitis')
    return res

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--csv'); ap.add_argument('--simulate', action='store_true')
    a = ap.parse_args()
    if a.csv: run(load_csv(a.csv))
    else:
        sim = simulate(); sim.to_csv(os.path.join(OUT, 'ms4_simulated_cube.csv'), index=False)
        run(prepare(validate(sim)), '_sim')
