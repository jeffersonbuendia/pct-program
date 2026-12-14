"""
ms2_model_bia.py -- COPIA MODIFICADA del modelo de MS2 (/home/claude/ms/code/ms2_cua_analysis.py, no modificado).
Las funciones del modelo (SOAT, episodios, markov, run, ACC_*) estan copiadas VERBATIM. Cambios respecto al original:
  1. Se retiran las secciones de analisis/figuras de MS2 (no se ejecutan aqui).
  2. run_bia(): misma estructura de costos que run(), pero (a) SIN descuento y a 1 anio por lactante, y (b) las
     secuelas de meningitis se sacan del costo del episodio y se devuelven como flujo anual sin descontar, solo el
     componente medico (se excluye NONMEDICAL_SEVERE_2026COP, no lo paga el SGSSS).
  3. psa_bia(): MISMA semilla (20261208) y MISMA secuencia de numeros aleatorios que psa() de MS2; guarda los
     parametros de cada simulacion y los resultados de run_bia por estrategia.
  4. --regress: reproduce el caso base de MS2 (costos por lactante y perdidas por 1000, al USD) y verifica que
     el PSA regenerado (costos de por vida descontados) es identico a ms2_outputs/psa_draws.csv.
Uso: python ms2_model_bia.py --regress     (escribe ../data/psa_bia_draws.csv y ../data/base_bia_per_infant.csv)
"""
import os, sys
import numpy as np, pandas as pd
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data'); os.makedirs(DATA, exist_ok=True)
MS2_OUT = '/home/claude/ms/code/ms2_outputs'
import os, sys
import numpy as np, pandas as pd

# =============================== MODEL ===============================
from scipy.optimize import brentq

TRM = 3468.37; GDP = 34.9e6; WTP = 0.86 * GDP; R = 0.05; HORIZON = 100
SOAT = dict(ed=90100, val=67700, daily=91600, ic=87400, ward=383500, icu=2269200, lp=292800,
            bc=108300, cbc=37900, crp=77000, ua=124100, us=185300, eeg=110800, abr=277400,
            th=35100, ped=79100, fu=79100, aud=55200, imp=57800)

# ---- background mortality: Gompertz-Makeham calibrated to e0 (DANE 2025: 76.6) ----
def life_table(e0=76.6, q0=0.012):
    a, b = 0.0005, 0.085
    def ex(c):
        q = np.array([q0] + [1 - np.exp(-(a + c * np.exp(b * x))) for x in range(1, HORIZON)])
        q = np.clip(q, 0, 1); l = np.cumprod(np.r_[1, 1 - q[:-1]])
        return (l * (1 - q / 2)).sum() - e0, q
    c = brentq(lambda c: ex(c)[0], 1e-7, 1e-2)
    return ex(c)[1]
QX = life_table()

def disc(t): return 1 / (1 + R) ** t

def markov(u, annual_cost, adult_frac, rr_mort=1.0, start_cost=0.0):
    """Discounted QALYs and costs for a cohort entering a health state at age ~0, annual cycles,
    half-cycle correction, background mortality x rr_mort. Annual cost full to age 17, then adult_frac."""
    alive = 1.0; q_tot = 0.0; c_tot = start_cost
    for t in range(HORIZON):
        qx = min(1.0, QX[t] * rr_mort)
        nxt = alive * (1 - qx)
        mid = (alive + nxt) / 2
        q_tot += mid * u * disc(t + 0.5)
        c_tot += mid * annual_cost * (1 if t < 18 else adult_frac) * disc(t + 0.5)
        alive = nxt
    return q_tot, c_tot

# ---- micro-costed episodes, SOAT 2026 ----
def ep_fp(days=4.0, vial=15000):      # high risk, no IBI: LP, admission, empirical antibiotics until cultures negative
    return SOAT['val'] + SOAT['lp'] + days * (SOAT['ward'] + SOAT['daily']) + 3 * days * vial + SOAT['cbc'] + SOAT['crp']
def ep_bact(days=7.0, vial=15000):    # bacteraemia treated at first visit
    return SOAT['val'] + SOAT['lp'] + days * (SOAT['ward'] + SOAT['daily']) + 3 * days * vial + SOAT['bc'] + 2 * (SOAT['cbc'] + SOAT['crp']) + SOAT['ic']
def ep_men(los=21, icu=1, vial=15000):
    ward = los - icu
    return (ward * SOAT['ward'] + icu * SOAT['icu'] + los * SOAT['daily'] + SOAT['ed'] + SOAT['val'] + 3 * SOAT['ic'] + 2 * SOAT['lp']
            + 3 * SOAT['bc'] + 4 * SOAT['cbc'] + 4 * SOAT['crp'] + SOAT['ua'] + 2 * SOAT['us'] + SOAT['eeg'] + SOAT['abr'] + 3 * los * vial)
def ep_return():                     # re-consultation of a false negative: ED visit + repeat work-up
    return SOAT['ed'] + SOAT['cbc'] + SOAT['crp'] + SOAT['bc'] + SOAT['ua']
# Non-medical annual cost (orthotics/assistive devices, home adaptation, caregiver-support proxy)
# for severe sequelae: no SOAT code covers this, so it is derived from a Colombian source rather
# than assumed. Alvis-Guzman et al. (ISPOR LA 2013; Value in Health 16(7), 2013) microcosted
# meningitis-sequelae patients in Cartagena, Colombia (n=13: 5 psychomotor delay, 4 hearing loss,
# 3 epilepsy, 1 behavioural disorder), reporting subsequent-year cost of US$496.1 (health-system
# perspective) vs US$1085.7 (societal perspective, which adds orthoses/prostheses, home adaptation,
# transport and caregiver productivity loss). The difference (US$589.6, 2012 USD) is taken as the
# non-medical increment and inflated to 2026 COP using cumulative Colombian CPI 2013-2026 (DANE
# year-on-year rates; factor ~2.01), then converted back at the 2012 TRM used in the source study
# (COP 1768.23/US$): COP (1085.7-496.1)*1768.23*2.01 approx 2,093,238. This replaces an unsourced
# fixed figure (previously COP 1,200,000) that had no identifiable origin in the model or text.
NONMEDICAL_SEVERE_2026COP = 2_093_238
SEQ_ANNUAL = {'deaf': 96 * SOAT['th'] + SOAT['abr'] + 2 * SOAT['aud'] + 2 * SOAT['imp'] + 2 * SOAT['ic'],
              'mild': 144 * SOAT['th'] + 3 * SOAT['ic'] + 4 * SOAT['ped'],
              'severe': 288 * SOAT['th'] + 6 * SOAT['ic'] + 6 * SOAT['ped'] + SOAT['eeg'] + NONMEDICAL_SEVERE_2026COP + 5 * (SOAT['ward'] + SOAT['daily']) + SOAT['val']}
ADULT = {'deaf': 0.2, 'mild': 0.2, 'severe': 0.5}

BASE = dict(prev=0.025, pmen=0.2029, mort=0.0708, seq=0.11, RRd=2.0, bact_delay_death=0.0,
            c_pct=162000, vial=15000, men_los=21, men_icu=1, fp_days=4.0, bact_days=7.0,
            u_hosp=0.9921, u_menrec=0.9768, u_deaf=0.8611, u_mild=0.7393, u_sev=0.3903,
            seq_split=(1/3, 1/3, 1/3), rr_sev_mort=1.0, deaf_cost_override=None,
            uti=False, p_uti=0.0829, uti_rec_cost=None, seq_cost_mult=1.0)

# accuracy (IBI): pooled meta-analysis (base) and single-cohort (scenario); SBI sens for UTI scenario
# PSA: Se ~ Beta(Se*n_pos, (1-Se)*n_pos), Sp ~ Beta(Sp*n_neg, (1-Sp)*n_neg): centred on the base-case (pooled) value, with the pooled counts as sample size
ACC_POOLED = {'Step-by-Step': (0.917, 0.543, (85 - 7, 7), (1461, 1310)),   # pooled without FIDO: Velasco + Eraslan
              'PECARN': (0.945, 0.499, (71, 2), (1649, 1674)),               # pooled validation cohorts without FIDO: Velasco, Aronson, Burstein-Montreal, Orfanos
              'AAP con PCT': (0.905, 0.552, (147, 15), (4929, 3243)),        # pooled Velasco 8-60 d + Yankova 2025 29-60 d
              'AAP con PCR': (0.962, 0.4355, (151, 5), (3605, 5475)),        # pooled Burstein 2025 (Montreal, 8-60 d) + Yankova 2025 (REVISE II) 29-60 d, Tmax+ANC+CRP
              'Rochester': (0.816, 0.445, (71, 16), (933, 1165)),
              'Tratar a todos': (1.0, 0.0, None, None)}
ACC_SINGLE = {'Step-by-Step': (0.9211, 0.5215), 'PECARN': (0.9259, 0.4768)}
SBI_SENS = {'Step-by-Step': 0.747, 'PECARN': 0.988, 'AAP con PCT': 1.0, 'AAP con PCR': 1.0, 'Rochester': 0.971, 'Tratar a todos': 1.0}
TESTS = {'Step-by-Step': ['cbc', 'ua', 'bc', 'pct', 'crp'], 'PECARN': ['cbc', 'ua', 'bc', 'pct'], 'AAP con PCT': ['cbc', 'ua', 'bc', 'pct'],
         'AAP con PCR': ['cbc', 'ua', 'bc', 'crp'], 'Rochester': ['cbc', 'ua', 'bc'], 'Tratar a todos': ['cbc', 'ua', 'bc']}

def run(p, acc=None):
    acc = acc or {k: v[:2] for k, v in ACC_POOLED.items()}
    hl = (1 - p['u_hosp']) / 365
    # meningitis long-term outcomes
    qa_healthy, _ = markov(1.0, 0, 0)
    qa_rec, _ = markov(1.0, 0, 0); qa_rec -= (1 - p['u_menrec'])  # first-year decrement
    s = p['seq_split']; m = p['seq_cost_mult']
    deaf_q, deaf_c = markov(p['u_deaf'], SEQ_ANNUAL['deaf'] * m, ADULT['deaf'])
    if p['deaf_cost_override'] is not None: deaf_c = p['deaf_cost_override']
    mild_q, mild_c = markov(p['u_mild'], SEQ_ANNUAL['mild'] * m, ADULT['mild'])
    sev_q, sev_c = markov(p['u_sev'], SEQ_ANNUAL['severe'] * m, ADULT['severe'], rr_mort=p['rr_sev_mort'])
    seq_q = s[0] * deaf_q + s[1] * mild_q + s[2] * sev_q; seq_c = s[0] * deaf_c + s[1] * mild_c + s[2] * sev_c
    def men(rr):
        m = min(p['mort'] * rr, 0.9); sq = min(p['seq'] * rr, 0.9)
        return (1 - m) * ((1 - sq) * qa_rec + sq * seq_q), m, (1 - m) * sq * seq_c
    qt, mt, ct = men(1); qd, md, cd = men(p['RRd'])
    c_fp = ep_fp(p['fp_days'], p['vial']); c_b = ep_bact(p['bact_days'], p['vial']); c_m = ep_men(p['men_los'], p['men_icu'], p['vial'])
    out = {}
    for k in TESTS:
        se, sp = acc[k]; pr = p['prev']; pm = p['pmen']
        tp, fn, fp, tn = pr * se, pr * (1 - se), (1 - pr) * (1 - sp), (1 - pr) * sp
        c = SOAT['ed'] + sum(p['c_pct'] if t == 'pct' else SOAT[t] for t in TESTS[k])
        c += fp * c_fp + tn * SOAT['fu']
        c += tp * ((1 - pm) * c_b + pm * (c_m + ct))
        c += fn * (SOAT['fu'] + ep_return() + (1 - pm) * (c_b + 2 * (SOAT['ward'] + SOAT['daily'])) + pm * (c_m + 2 * (SOAT['ward'] + SOAT['daily']) + cd))
        q_b_delay = (1 - p['bact_delay_death']) * (qa_healthy - hl * (p['bact_days'] + 2))
        q = tn * qa_healthy + fp * (qa_healthy - hl * p['fp_days']) + tp * ((1 - pm) * (qa_healthy - hl * p['bact_days']) + pm * qt) \
            + fn * ((1 - pm) * q_b_delay + pm * qd)
        deaths = tp * pm * mt + fn * (pm * md + (1 - pm) * p['bact_delay_death'])
        if p['uti']:  # UTI without IBI among the non-IBI infants
            pu = p['p_uti'] * (1 - pr); su = SBI_SENS[k]
            rec = p['uti_rec_cost'] if p['uti_rec_cost'] is not None else SOAT['ed'] + 10 * 3000 + SOAT['ua']
            # rule-positive UTI: admitted (bacteraemia-like episode, 4 days); rule-negative UTI: recalled for culture, oral antibiotics
            c_uti = ep_fp(4.0, p['vial']) + SOAT['bc']
            c += pu * (su * c_uti + (1 - su) * (SOAT['fu'] + rec)) - pu * ((1 - sp) * c_fp + sp * SOAT['fu'])
            q += pu * (1 - sp) * hl * p['fp_days'] - pu * su * hl * 4
        out[k] = dict(cost=c, qaly=q, missed=fn * 1000, hosp=(tp + fp) * 1000, deaths=deaths * 1000)
    return pd.DataFrame(out).T

def frontier(df):
    d = df.sort_values('cost').copy(); keep = list(d.index)
    changed = True
    while changed:
        changed = False; dd = d.loc[keep]
        for i in range(1, len(dd)):
            if dd.qaly.iloc[i] <= dd.qaly.iloc[i - 1]: keep.remove(dd.index[i]); changed = True; break
        if changed: continue
        dd = d.loc[keep]; ic = dd.cost.diff() / dd.qaly.diff()
        for i in range(2, len(dd)):
            if ic.iloc[i] < ic.iloc[i - 1]: keep.remove(dd.index[i - 1]); changed = True; break
    d['ICER'] = np.nan; dd = d.loc[keep]; d.loc[keep, 'ICER'] = (dd.cost.diff() / dd.qaly.diff()).values
    d['estado'] = ['no dominada' if i in keep else 'dominada' for i in d.index]
    return d


# ====================================================================================
# ===================== MODIFICACIONES PARA EL BIA (MS4) =============================
# ====================================================================================
P = BASE; pooled = {k: v[:2] for k, v in ACC_POOLED.items()}
STRATS = list(TESTS)                      # orden de MS2
NONMED = NONMEDICAL_SEVERE_2026COP
NYEARS = 5                                # anios maximos de flujo de secuelas que se guardan
SEQ_MED = {'deaf': SEQ_ANNUAL['deaf'], 'mild': SEQ_ANNUAL['mild'], 'severe': SEQ_ANNUAL['severe'] - NONMED}

def seq_year_cost(p):
    """Costo medico anual esperado (sin descontar) por anio t=0..NYEARS-1 de un lactante con secuelas,
    ponderado por la supervivencia a mitad de ciclo (misma mortalidad de fondo QX y rr_mort que markov())
    y por la mezcla de secuelas (seq_split). Anio 0 = anio de la cohorte (como t=0 de markov())."""
    out = np.zeros(NYEARS)
    for share, key, rr in zip(p['seq_split'], ['deaf', 'mild', 'severe'], [1.0, 1.0, p['rr_sev_mort']]):
        alive = 1.0
        for t in range(NYEARS):
            nxt = alive * (1 - min(1.0, QX[t] * rr)); mid = (alive + nxt) / 2
            out[t] += share * SEQ_MED[key] * p['seq_cost_mult'] * mid; alive = nxt
    return out

def run_bia(p, acc=None):
    """Por estrategia y por lactante: costo del anio de la consulta SIN descuento (COP 2026, sin secuelas), flujo anual
    de secuelas medicas (COP, anios 0..4 sin descontar), ingresos, perdidas y muertes por 1000.
    Misma logica de run(); las lineas de costo son las de run() con ct,cd = 0 (secuelas aparte)."""
    acc = acc or {k: v[:2] for k, v in ACC_POOLED.items()}
    s_year = seq_year_cost(p)
    c_fp = ep_fp(p['fp_days'], p['vial']); c_b = ep_bact(p['bact_days'], p['vial']); c_m = ep_men(p['men_los'], p['men_icu'], p['vial'])
    mt = min(p['mort'], 0.9); sqt = min(p['seq'], 0.9)
    md = min(p['mort'] * p['RRd'], 0.9); sqd = min(p['seq'] * p['RRd'], 0.9)
    rows = {}
    for k in TESTS:
        se, sp = acc[k]; pr = p['prev']; pm = p['pmen']
        tp, fn, fp, tn = pr * se, pr * (1 - se), (1 - pr) * (1 - sp), (1 - pr) * sp
        c = SOAT['ed'] + sum(p['c_pct'] if t == 'pct' else SOAT[t] for t in TESTS[k])
        c += fp * c_fp + tn * SOAT['fu']
        c += tp * ((1 - pm) * c_b + pm * c_m)
        c += fn * (SOAT['fu'] + ep_return() + (1 - pm) * (c_b + 2 * (SOAT['ward'] + SOAT['daily'])) + pm * (c_m + 2 * (SOAT['ward'] + SOAT['daily'])))
        # flujo de secuelas: P(meningitis con secuela) * costo anual medico
        w = tp * pm * (1 - mt) * sqt + fn * pm * (1 - md) * sqd
        deaths = tp * pm * mt + fn * (pm * md + (1 - pm) * p['bact_delay_death'])
        # desenlaces adicionales (R5): punciones lumbares (ep_fp 1; ep_bact 1; ep_men 2; el falso negativo recibe la PL en el episodio tardio),
        # dias-cama (dias de episodio; el FN suma 2 dias adicionales como en el costo), dias de antibiotico (dias de episodio; los 2 dias extra del FN no llevan vial)
        lp = fp * 1 + (tp + fn) * ((1 - pm) * 1 + pm * 2)
        bed = fp * p['fp_days'] + tp * ((1 - pm) * p['bact_days'] + pm * p['men_los']) + fn * ((1 - pm) * (p['bact_days'] + 2) + pm * (p['men_los'] + 2))
        abx = fp * p['fp_days'] + (tp + fn) * ((1 - pm) * p['bact_days'] + pm * p['men_los'])
        rows[k] = dict(cost_1y=c, **{f'seq_y{t}': w * s_year[t] for t in range(NYEARS)},
                       missed=fn * 1000, hosp=(tp + fp) * 1000, hosp_total=(tp + fp + fn) * 1000, deaths=deaths * 1000,
                       lp=lp * 1000, bed_days=bed * 1000, abx_days=abx * 1000, seq_cases=w * 1000)
    return pd.DataFrame(rows).T

def psa_bia(n=3000, seed=20261208):
    """Copia de psa() de MS2: mismo orden de llamadas al generador => mismos parametros. Ademas guarda
    parametros y resultados de run_bia; y el costo de por vida descontado de run() para el control de regresion."""
    rng = np.random.default_rng(seed); recs = []; Cdisc = []
    for i in range(n):
        p = dict(P)
        p['prev'] = rng.beta(27, 1055); p['pmen'] = rng.beta(71, 279); p['mort'] = rng.beta(8, 105); p['seq'] = rng.beta(34.3, 272.3)
        p['RRd'] = float(np.exp(rng.normal(np.log(2.0), np.log(2.0) / 1.96)))
        p['bact_delay_death'] = rng.uniform(0, 0.10); p['c_pct'] = 162000 * rng.uniform(0.6, 1.4)
        k = 1 / 0.375 ** 2; p['fp_days'] = rng.gamma(k, 4.0 / k); p['bact_days'] = rng.uniform(6.5, 10)
        p['men_los'] = rng.uniform(14, 28); p['men_icu'] = min(rng.uniform(0, 10), p['men_los'])
        for u in ['u_hosp', 'u_menrec', 'u_deaf', 'u_mild', 'u_sev']: p[u] = rng.beta(P[u] * 100, (1 - P[u]) * 100)
        p['seq_cost_mult'] = rng.uniform(0.75, 1.25)
        acc = {s: (1.0, 0.0) if pos is None else (rng.beta(se * sum(pos), (1 - se) * sum(pos)), rng.beta(sp * sum(neg), (1 - sp) * sum(neg))) for s, (se, sp, pos, neg) in ACC_POOLED.items()}
        Cdisc.append(run(p, acc).cost.values)
        b = run_bia(p, acc)
        rec = {'sim': i}
        for key in ['prev', 'pmen', 'mort', 'seq', 'RRd', 'bact_delay_death', 'c_pct', 'fp_days', 'bact_days', 'men_los', 'men_icu',
                    'u_hosp', 'u_menrec', 'u_deaf', 'u_mild', 'u_sev', 'seq_cost_mult']: rec[key] = p[key]
        for s in STRATS:
            rec[f'se|{s}'], rec[f'sp|{s}'] = acc[s]
            for col in b.columns: rec[f'{col}|{s}'] = b.loc[s, col]
        recs.append(rec)
    return pd.DataFrame(recs), np.array(Cdisc)

def regress():
    """PASO 1: reproducir el caso base de MS2 al USD y el PSA al decimal."""
    usd = lambda x: x / TRM
    d = run(dict(P), pooled)
    exp_cost = {'AAP con PCT': 554, 'Step-by-Step': 582, 'Rochester': 584, 'PECARN': 590, 'AAP con PCR': 609, 'Tratar a todos': 889}
    exp_miss = {'AAP con PCT': 2.37, 'Step-by-Step': 2.07, 'Rochester': 4.60, 'PECARN': 1.38, 'AAP con PCR': 0.95, 'Tratar a todos': 0.0}
    ok = True
    for s in STRATS:
        c, m = usd(d.loc[s, 'cost']), d.loc[s, 'missed']
        good = round(c) == exp_cost[s] and round(m, 2) == exp_miss[s]; ok &= good
        print(f"  [{'OK' if good else 'DIFERENCIA'}] {s}: costo USD {c:.2f} (esperado {exp_cost[s]}), perdidas/1000 {m:.3f} (esperado {exp_miss[s]})")
    t2 = pd.read_csv(os.path.join(MS2_OUT, 'table2_base_case.csv')).set_index('strategy')
    en = {'AAP con PCT': 'AAP with PCT', 'AAP con PCR': 'AAP with CRP', 'PECARN': 'PECARN', 'Step-by-Step': 'Step-by-Step', 'Rochester': 'Rochester', 'Tratar a todos': 'Treat all'}
    for s in STRATS:
        ok &= abs(round(usd(d.loc[s, 'cost']), 2) - t2.loc[en[s], 'cost_usd']) < 1e-9 and round(d.loc[s, 'missed'], 2) == t2.loc[en[s], 'missed_per_1000'] and round(d.loc[s, 'hosp']) == t2.loc[en[s], 'admitted_per_1000']
    print('  table2_base_case.csv (costo a 2 decimales, perdidas, ingresos):', 'IDENTICO' if ok else 'DIFERENCIA')
    df, Cd = psa_bia()
    ref = pd.read_csv(os.path.join(MS2_OUT, 'psa_draws.csv'))
    cols = [f'cost_usd_{en[s]}' for s in STRATS]
    same = np.allclose(usd(Cd), ref[cols].values, rtol=0, atol=1e-9)
    # el orden de columnas de run() es TESTS = STRATS; psa_draws usa el mismo orden de run()
    print('  PSA regenerado (costos de por vida descontados) vs psa_draws.csv de MS2:', 'IDENTICO (3000 x 6)' if same else 'DIFERENTE')
    ok &= same
    df.to_csv(os.path.join(DATA, 'psa_bia_draws.csv'), index=False)
    b0 = run_bia(dict(P), pooled); b0['seq_total_5y'] = b0[[f'seq_y{t}' for t in range(NYEARS)]].sum(axis=1)
    b0.to_csv(os.path.join(DATA, 'base_bia_per_infant.csv')); print(b0.round(1).to_string())
    print('\nREPRODUCE MS2:', 'SI' if ok else 'NO -- DETENER'); return ok

if __name__ == '__main__':
    if '--regress' in sys.argv: sys.exit(0 if regress() else 1)
    print(__doc__)
