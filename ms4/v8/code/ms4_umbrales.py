"""
ms4_umbrales.py -- Analisis de umbrales (Se, h*), mortalidad recalibrada SOLO en el BIA, anos de vida perdidos (AVP),
frontera costo-muertes y condiciones de "no se puede concluir" (BIA_umbrales_protocolo.md). NO modifica MS2 ni ms2_model_bia.py.
Las funciones puras (delta, f_star, Sp_star, LE, frontera) dependen solo de ms2_model_bia; main(ctx) recibe objetos de ms4_bia.py.

Unidades: por 1000 lactantes elegibles, adopcion plena (100%), costo del anio indice + flujo medico de secuelas a 5 anios, COP 2026 sin descuento.
Todo comparador "Actual" distinto de PCR->PCT es SUPUESTO. La premisa "practica actual ~ Rochester" es SUPUESTO de opinion de experto, A VALIDAR
con panel de expertos (protocolo 1.5); no es un dato.
"""
import os, itertools
import numpy as np, pandas as pd
from scipy.optimize import brentq
import ms2_model_bia as M

S = M.STRATS; PCT, PCR, TA, RO, SBS, PEC = 'AAP con PCT', 'AAP con PCR', 'Tratar a todos', 'Rochester', 'Step-by-Step', 'PECARN'
SPEC = {'combinadas (MS2)': {}, 'REVISE II 29-60 d': {PCT: (97 / 105, 4225 / 6665), PCR: (113 / 118, 872 / 2377)},
        'cohortes individuales (Velasco / Montreal)': {PCT: (50 / 57, 704 / 1507), PCR: (77 / 78, 989 / 1949)}}
MORT = {'MS2 original (mort 7,08%, bdd 0)': dict(mort=0.0708, bact_delay_death=0.0, RRd=2.0),
        'recalibrada BIA (mort 4%, bdd 0)': dict(mort=0.04, bact_delay_death=0.0, RRd=2.0)}
SEQ_COLS = [f'seq_y{t}' for t in range(M.NYEARS)]

# ------------------------------------------------------------------ nucleo ------------------------------------------------------------------
def LE(r):
    """Esperanza de vida restante (anios) de la cohorte que entra al modelo: mismo QX y medio ciclo que markov() de MS2; r = tasa de descuento."""
    alive, tot = 1.0, 0.0
    for t in range(M.HORIZON):
        nxt = alive * (1 - M.QX[t]); tot += (alive + nxt) / 2 / (1 + r) ** (t + 0.5); alive = nxt
    return tot

def table(spec='combinadas (MS2)', p=None, acc=None, extra=None):
    """run_bia por estrategia. extra = {nombre: (panel_de_pruebas, Se, Sp)} inyecta una estrategia generica (sin tocar M.TESTS de forma permanente)."""
    a = {**M.pooled, **SPEC[spec], **(acc or {})}
    if extra:
        for k, (panel, se, sp) in extra.items(): M.TESTS[k] = panel; a[k] = (se, sp)
    try: d = M.run_bia({**M.P, **(p or {})}, a)
    finally:
        if extra:
            for k in extra: M.TESTS.pop(k, None)
    d = d.copy(); d['cost_5y'] = d['cost_1y'] + d[SEQ_COLS].sum(axis=1); return d

def delta(tab, w):
    """PCT - actual (mezcla w: dict estrategia->peso) por 1000, adopcion plena."""
    cur = lambda c: sum(x * tab.loc[k, c] for k, x in w.items())
    d = dict(dcost=1000 * (tab.loc[PCT, 'cost_5y'] - cur('cost_5y')), dibi=tab.loc[PCT, 'missed'] - cur('missed'), ddeaths=tab.loc[PCT, 'deaths'] - cur('deaths'),
             muertes_tardio_PCT=tab.loc[PCT, 'deaths'] - tab.loc[TA, 'deaths'], muertes_tardio_comparador=cur('deaths') - tab.loc[TA, 'deaths'],
             dseq=tab.loc[PCT, 'seq_cases'] - cur('seq_cases'), dhosp=tab.loc[PCT, 'hosp'] - cur('hosp'), dhosp_total=tab.loc[PCT, 'hosp_total'] - cur('hosp_total'))
    for r in (0.0, 0.03, 0.05): d[f'davp_{int(r*100)}'] = d['ddeaths'] * LE(r)
    d['cuadrante'] = quadrant(d['dcost'], d['ddeaths'], d['dibi']); return d

def quadrant(dc, dd, di):
    if abs(dd) < 1e-9: return 'no concluyente (dMuertes = 0)'
    if dc < 0 and dd < 0: return 'PCT domina (AAP+PCT cuesta menos y tiene menos muertes por tratamiento tardio)'
    if dc < 0 and dd > 0: return 'SO: AAP+PCT cuesta menos pero con mas muertes por tratamiento tardio'
    if dc > 0 and dd < 0: return 'NE: AAP+PCT cuesta mas pero con menos muertes por tratamiento tardio'
    return 'PCT dominada (AAP+PCT cuesta mas y tiene mas muertes por tratamiento tardio)'

def ratios(d):
    """Razones SOLO segun cuadrante (T7): nunca en dominancia ni con |dMuertes| < 1e-6."""
    out = dict(cop_ahorrado_por_muerte_adicional=np.nan, cop_ahorrado_por_AVP_adicional_0=np.nan, cop_ahorrado_por_AVP_adicional_5=np.nan,
               cop_costo_por_muerte_evitada=np.nan, cop_costo_por_AVP_evitado_0=np.nan, cop_costo_por_AVP_evitado_5=np.nan)
    if abs(d['ddeaths']) < 1e-6: return out
    if d['cuadrante'].startswith('SO'):
        out.update(cop_ahorrado_por_muerte_adicional=-d['dcost'] / d['ddeaths'], cop_ahorrado_por_AVP_adicional_0=-d['dcost'] / d['davp_0'], cop_ahorrado_por_AVP_adicional_5=-d['dcost'] / d['davp_5'])
    if d['cuadrante'].startswith('NE'):
        out.update(cop_costo_por_muerte_evitada=d['dcost'] / -d['ddeaths'], cop_costo_por_AVP_evitado_0=d['dcost'] / -d['davp_0'], cop_costo_por_AVP_evitado_5=d['dcost'] / -d['davp_5'])
    return out

def se_of(spec, k): return {**M.pooled, **SPEC[spec]}[k][0]
def sp_of(spec, k): return {**M.pooled, **SPEC[spec]}[k][1]
def f_star(spec, res=RO):
    """f* (TA + residual) bajo el cual PCT reduce IBI y muertes: (Se_PCT - Se_res)/(1 - Se_res). Invariante a RRd, mort, bdd."""
    return (se_of(spec, PCT) - se_of(spec, res)) / (1 - se_of(spec, res))
def h_star(spec, res=RO, tab=None):
    tab = tab if tab is not None else table(spec); hr = tab.loc[res, 'hosp']; return hr + f_star(spec, res) * (1000 - hr)
def f_cost(spec, res=RO, p=None):
    """f de paridad de costo (costo lineal en f): 0 si PCT ahorra con cualquier f; NaN si nunca ahorra."""
    t = table(spec, p); c0 = delta(t, {res: 1.0})['dcost']; c1 = delta(t, {TA: 1.0})['dcost']
    if c0 <= 0: return 0.0
    if c1 >= 0: return np.nan
    return c0 / (c0 - c1)

PANELS = {'Rochester (cbc,ua,bc)': ['cbc', 'ua', 'bc'], 'PCR (cbc,ua,bc,crp)': ['cbc', 'ua', 'bc', 'crp'], 'vacio (solo consulta)': []}
def Sp_star(se_a, panel, spec, p=None):
    """Sp de la estrategia generica (Se_a, panel) que iguala el costo de AAP+PCT (brentq sobre run_bia). T9: |C - C_PCT| < 1 COP por lactante."""
    cpct = table(spec, p).loc[PCT, 'cost_5y']
    f = lambda sp: table(spec, p, extra={'GEN': (PANELS[panel], se_a, sp)}).loc['GEN', 'cost_5y'] - cpct
    if f(0.0) * f(1.0) > 0: return np.nan
    return brentq(f, 0.0, 1.0, xtol=1e-12)

def frontier(rows):
    """rows: lista de (nombre, costo, muertes). Dominancia estricta y extendida (costo incremental por muerte evitada no monotono)."""
    d = sorted(rows, key=lambda r: (r[1], r[2])); keep = []
    for r in d:
        if any(o[1] <= r[1] and o[2] <= r[2] and (o[1] < r[1] or o[2] < r[2]) for o in d if o is not r): continue
        keep.append(r)
    ch = True
    while ch and len(keep) > 2:
        ch = False
        for i in range(1, len(keep) - 1):
            a, b, c = keep[i - 1], keep[i], keep[i + 1]
            if (b[1] - a[1]) / max(a[2] - b[2], 1e-12) > (c[1] - b[1]) / max(b[2] - c[2], 1e-12): keep.pop(i); ch = True; break   # dominancia extendida
    return [r[0] for r in keep]

# ------------------------------------------------------------------ main ------------------------------------------------------------------
def main(ctx):
    OUT, TRM, es, fmt, plt = ctx['OUT'], ctx['TRM'], ctx['es'], ctx['fmt'], ctx['plt']; res_tabs = {}
    C1, C2, C3 = '#1b6ca8', '#d95f02', '#6a6a6a'
    PREM = 'SUPUESTO de opinion de experto (premisa "practica actual ~ Rochester"), a validar con panel'
    RR, MT, BD = (1.2, 2.0, 4.0), (0.035, 0.05, 0.0708, 0.10, 0.14), (0.0, 0.005, 0.01, 0.02)
    # --- (1) f*, h*, Sp* ---
    fs = []
    for spec in SPEC:
        t = table(spec); fs.append(dict(especificidad=spec, Se_PCT=se_of(spec, PCT), Se_Rochester=se_of(spec, RO), f_star=f_star(spec), h_R_Rochester=t.loc[RO, 'hosp'], h_star=h_star(spec, tab=t),
                                         f_paridad_costo=f_cost(spec), premisa=PREM))
    pd.DataFrame(fs).to_csv(os.path.join(OUT, 'umbral_f_star.csv'), index=False); fs = pd.DataFrame(fs)
    sp = []
    for spec in SPEC:
        for panel in PANELS:
            for se_a in (0.80, 0.95): sp.append(dict(especificidad=spec, panel=panel, Se_a=se_a, Se_PCT=se_of(spec, PCT), Sp_paridad_costo=Sp_star(se_a, panel, spec)))
    pd.DataFrame(sp).to_csv(os.path.join(OUT, 'umbral_Sp_star.csv'), index=False)
    # --- (2) grilla (RRd x mort x bdd x 3 juegos x comparadores puros y mezclas TA/Rochester f en pasos de 0,05) ---
    comps = [(k, {k: 1.0}) for k in (RO, SBS, PEC, PCR, TA)] + [(f'mezcla TA+Rochester f={f:.2f}', {TA: f, RO: 1 - f}) for f in np.round(np.arange(0, 1.0001, .05), 2)]
    G = []
    for spec in SPEC:
        for rr, mt, bd in itertools.product(RR, MT, BD):
            t = table(spec, dict(RRd=rr, mort=mt, bact_delay_death=bd))
            for nm, w in comps: G.append(dict(especificidad=spec, RRd=rr, mort=mt, bdd=bd, comparador=nm, **delta(t, w)))
    G = pd.DataFrame(G); G.to_csv(os.path.join(OUT, 'umbral_grilla.csv'), index=False)
    # --- comparadores puros: ambos escenarios de mortalidad, RRd 1,2/2/4, con razones y banderas ---
    P = []
    for spec in SPEC:
        for mn, mp in MORT.items():
            for rr in RR:
                t = table(spec, {**mp, 'RRd': rr})
                for nm, w in comps[:5]:
                    d = delta(t, w); P.append(dict(especificidad=spec, escenario_mortalidad=mn, RRd=rr, comparador=nm, **d, **ratios(d)))
    P = pd.DataFrame(P); P.to_csv(os.path.join(OUT, 'umbral_comparadores_puros.csv'), index=False)
    # --- mezclas de referencia A/B/C (ILUSTRATIVAS) y simplex TA/Rochester/PCR ---
    REF = {'A conservadora (ILUSTRATIVA)': {TA: .7, RO: .2, PCR: .1}, 'B intermedia (ILUSTRATIVA)': {TA: .3, RO: .3, PCR: .4}, 'C moderna (ILUSTRATIVA)': {TA: .1, RO: .1, PCR: .4, PEC: .4}}
    X = []
    for spec in SPEC:
        t = table(spec)
        for nm, w in REF.items():
            sem = sum(x * se_of(spec, k) for k, x in w.items()); spm = sum(x * sp_of(spec, k) for k, x in w.items()); d = delta(t, w)
            X.append(dict(especificidad=spec, mezcla=nm, Se_mezcla=sem, Sp_mezcla=spm, Se_PCT=se_of(spec, PCT), reduce_IBI_y_muertes=sem < se_of(spec, PCT), **d, **ratios(d)))
    pd.DataFrame(X).to_csv(os.path.join(OUT, 'umbral_mezclas_ABC.csv'), index=False)
    SX = []
    for spec in SPEC:
        t = table(spec)
        for a in np.round(np.arange(0, 1.0001, .05), 2):
            for b in np.round(np.arange(0, 1.0001 - a, .05), 2):
                w = {TA: a, RO: b, PCR: max(0.0, 1 - a - b)}; d = delta(t, w)
                SX.append(dict(especificidad=spec, w_TA=a, w_Rochester=b, w_PCR=w[PCR], Se_mezcla=sum(x * se_of(spec, k) for k, x in w.items()), **d))
    SX = pd.DataFrame(SX); SX.to_csv(os.path.join(OUT, 'umbral_simplex.csv'), index=False)
    # --- (2b) variacion de Se de Rochester 0,72-0,94 (H4): 0,816 es de UNA cohorte (Gomez 2016, 71/87; IC Wilson 0,722-0,884; Sp 0,445, IC 0,424-0,466): razonable pero PESIMISTA ---
    SE_PTS = sorted(set(list(np.round(np.arange(0.72, 0.9401, 0.01), 3)) + [0.727, 0.815, 0.816, 0.896, 0.927, 0.941]))
    SP_ALT = {0.727: 0.559, 0.815: 0.598}      # pares (Se, Sp) de otros estudios (solo resumen): Karachi 2026, Aronson 2018; Sp ajustada solo donde hay dato
    RS = []
    for spec in SPEC:
        for mn, mp in MORT.items():
            for se_r in SE_PTS:
                for sp_lab, sp_r in [('Sp fija 0,445', 0.445)] + ([('Sp ajustada al estudio', SP_ALT[se_r])] if se_r in SP_ALT else []):
                    t = table(spec, mp, acc={RO: (se_r, sp_r)}); d = delta(t, {RO: 1.0})
                    RS.append(dict(especificidad=spec, escenario_mortalidad=mn, Se_Rochester=se_r, Sp_Rochester=sp_r, supuesto_Sp=sp_lab, Se_PCT=se_of(spec, PCT),
                                   conclusion_invertida=se_r >= se_of(spec, PCT), nota='Con Se_Rochester >= Se_PCT la conclusion SE INVIERTE: AAP+PCT tiene mas falsos negativos y mas muertes por tratamiento tardio', **d, **ratios(d)))
    RS = pd.DataFrame(RS); RS.to_csv(os.path.join(OUT, 'umbral_Se_Rochester.csv'), index=False)
    fig, axs = plt.subplots(1, 3, figsize=(16, 9))
    g = RS[(RS.escenario_mortalidad == list(MORT)[0]) & (RS.supuesto_Sp == 'Sp fija 0,445')]
    for spec, c in zip(SPEC, cols_ := [C1, C2, C3]):
        h = g[g.especificidad == spec]
        for ax, col, sc_ in zip(axs, ('dibi', 'ddeaths', 'dcost'), (1, 1, 1e6)):
            ax.plot(h.Se_Rochester, -h[col] / sc_, color=c, label=spec.split(' (V')[0]); ax.axvline(se_of(spec, PCT), color=c, ls=':')
    for ax, t_, d_ in zip(axs, ('FALSOS NEGATIVOS: Rochester - AAP+PCT, por 1000 lactantes\ncon fiebre sin foco (positivo = AAP+PCT reduce)', 'MUERTES POR TRATAMIENTO TARDIO: Rochester - AAP+PCT, por 1000\nlactantes con fiebre sin foco (positivo = AAP+PCT reduce)', 'COSTO: Rochester - AAP+PCT (millones de COP por 1000;\npositivo = AAP+PCT reduce el costo)'), (2, 3, 0)):
        ax.axhline(0, color='k', lw=.8); ax.set_title(t_, fontsize=11); ax.set_xlabel('Sensibilidad de Rochester (Sp fija 0,445)'); ax.xaxis.set_major_formatter(fmt(2)); ax.yaxis.set_major_formatter(fmt(d_))
        ax.axvspan(0.722, 0.884, color='#dddddd', alpha=.5, lw=0)
    axs[0].legend(fontsize=9, loc='lower left')
    import textwrap
    fig.suptitle('\n'.join(textwrap.wrap('ANALISIS SECUNDARIO POR PARES (Rochester - AAP+PCT). Se de Rochester frente a AAP+PCT (lineas punteadas = Se de AAP+PCT de cada juego). A la derecha de la linea la conclusion se INVIERTE (AAP+PCT tiene mas falsos negativos y mas muertes por tratamiento tardio). Banda gris = IC 95% de 0,816 (cohorte unica Gomez 2016). Adopcion plena, RRd 2, letalidad 7,08%.', 150)), x=.01, ha='left', fontsize=12)
    fig.tight_layout(rect=(0, 0, 1, .93)); fig.savefig(os.path.join(OUT, 'fig_Se_Rochester.png'), dpi=120); plt.close(fig)
    # --- (3) PSA: original (bdd ~ U(0;0,10), mort 7,08%) y recalibrado BIA (mort triangular 2,8-4-8%, bdd ~ Beta media 0,5%, p97,5 ~2%) ---
    draws, DRAWTABS, ci = ctx['draws'], ctx['DRAWTABS'], ctx['ci']
    from scipy.stats import beta as Beta
    m = 0.005; a_ = brentq(lambda a: Beta.ppf(0.975, a, a * (1 - m) / m) - 0.02, 0.2, 20); b_ = a_ * (1 - m) / m
    rng = np.random.default_rng(20261209)       # flujo aparte: NO altera los sorteos de MS2 (semilla 20261208)
    mort_new = rng.triangular(0.028, 0.04, 0.08, len(draws)); bdd_new = rng.beta(a_, b_, len(draws))
    COMP_PSA = [(k, {k: 1.0}) for k in (RO, SBS, PEC, PCR, TA)] + [('mezcla TA+Rochester f=0,50 (ILUSTRATIVA)', {TA: .5, RO: .5}), ('mezcla TA+Rochester f=0,85 (ILUSTRATIVA)', {TA: .85, RO: .15})]
    def dtab(arr):
        d = pd.DataFrame(arr, index=S, columns=ctx['COLS']); d['cost_5y'] = d['cost_1y'] + d[SEQ_COLS].sum(axis=1); return d
    psa = {'original MS2 (bdd ~ U(0;0,10), mort 7,08%)': [], 'recalibrado BIA (bdd ~ Beta media 0,5%, mort tri 2,8-4-8%)': []}
    keys = ['prev', 'pmen', 'mort', 'seq', 'RRd', 'bact_delay_death', 'c_pct', 'fp_days', 'bact_days', 'men_los', 'men_icu', 'u_hosp', 'u_menrec', 'u_deaf', 'u_mild', 'u_sev', 'seq_cost_mult']
    k_orig, k_new = list(psa)
    for i in range(len(draws)):
        r = draws.iloc[i]; psa[k_orig].append(dtab(DRAWTABS[i]))
        p = {k: r[k] for k in keys}; p['mort'] = mort_new[i]; p['bact_delay_death'] = bdd_new[i]
        acc = {s: (r[f'se|{s}'], r[f'sp|{s}']) for s in S}
        d = M.run_bia({**M.P, **p}, acc); d['cost_5y'] = d['cost_1y'] + d[SEQ_COLS].sum(axis=1); psa[k_orig if False else k_new].append(d)
    PS = []; LE0, LE5 = LE(0.0), LE(0.05)
    for vn, tabs in psa.items():
        for nm, w in COMP_PSA:
            dd = [delta(t, w) for t in tabs]; c = np.array([x['dcost'] for x in dd]); dm = np.array([x['ddeaths'] for x in dd]); di = np.array([x['dibi'] for x in dd])
            PS.append(dict(version_psa=vn, comparador=nm, dcost_mediana=np.median(c), dcost_p2_5=np.percentile(c, 2.5), dcost_p97_5=np.percentile(c, 97.5),
                           dibi_mediana=np.median(di), ddeaths_mediana=np.median(dm), ddeaths_p2_5=np.percentile(dm, 2.5), ddeaths_p97_5=np.percentile(dm, 97.5),
                           davp0_mediana=np.median(dm) * LE0, muertes_tardio_PCT_mediana=np.median([x['muertes_tardio_PCT'] for x in dd]), muertes_tardio_comparador_mediana=np.median([x['muertes_tardio_comparador'] for x in dd]), P_menos_muertes=(dm < 0).mean(), P_menor_costo=(c < 0).mean(), P_ambas=((dm < 0) & (c < 0)).mean(), IC_muertes_cruza_0=np.percentile(dm, 2.5) < 0 < np.percentile(dm, 97.5)))
    PS = pd.DataFrame(PS); PS.to_csv(os.path.join(OUT, 'umbral_psa_mortalidad.csv'), index=False)
    # proporcion de dMuertes (PCT-Rochester) atribuible a bdd en el PSA original
    t_orig = psa[k_orig]; share = []
    for i in range(len(draws)):
        rr_, mt_, pm_, bd_ = draws.iloc[i]['RRd'], draws.iloc[i]['mort'], draws.iloc[i]['pmen'], draws.iloc[i]['bact_delay_death']; dse = t_orig[i].loc[RO, 'missed'] - t_orig[i].loc[PCT, 'missed']
        a1 = dse / 1000 * pm_ * mt_ * (rr_ - 1); a2 = dse / 1000 * (1 - pm_) * bd_; share.append(a2 / (a1 + a2))
    bdd_share = float(np.median(share))
    # --- (4) frontera costo-muertes y condiciones de no concluir ---
    FR = []; NC = []
    nat_mid = ctx['POP']['base'][0]
    for spec in SPEC:
        for mn, mp in MORT.items():
            t = table(spec, mp); fr = frontier([(k, t.loc[k, 'cost_5y'] * 1000, t.loc[k, 'deaths']) for k in S]); 
            for k in S: FR.append(dict(especificidad=spec, escenario_mortalidad=mn, estrategia=k, costo_por_1000=t.loc[k, 'cost_5y'] * 1000, muertes_por_1000=t.loc[k, 'deaths'] - t.loc[TA, 'deaths'], IBI_perdidas_por_1000=t.loc[k, 'missed'], en_frontera=k in fr))
            for nm, w in comps[:5]:
                d = delta(t, w); vn = k_orig if mn.startswith('MS2') else k_new; ps = PS[(PS.version_psa == vn) & (PS.comparador == nm)].iloc[0]
                c1 = True                                                       # 1. h/f desconocidos y su rango cruza h*: hoy siempre (h* 708-819 dentro de lo plausible)
                c2 = spec.startswith('cohortes') and nm == RO and d['dcost'] > 0  # 2. cohortes individuales: PCT no domina ni a Rochester
                c3 = False                                                      # 3. RRd = 1 y bdd = 0 (no aplica a RRd base 2; se evalua en la grilla)
                comb = spec.startswith('combinadas')                              # el PSA solo existe con especificidades combinadas
                c4 = (ps.P_ambas < 0.8) or bool(ps.IC_muertes_cruza_0) if comb else True   # 4. P(ambas) < 0,8 o IC cruza 0; sin PSA -> no evaluable = no concluir
                c5 = abs(d['ddeaths']) / 1000 * nat_mid * 3 < 0.5                 # 5. |dMuertes| nacional (3 anios, N base, adopcion plena) < 0,5
                NC.append(dict(especificidad=spec, escenario_mortalidad=mn, comparador=nm, **{k: d[k] for k in ('dcost', 'dibi', 'muertes_tardio_PCT', 'muertes_tardio_comparador', 'ddeaths', 'davp_0', 'cuadrante')}, P_ambas=ps.P_ambas if comb else np.nan, IC95_ddeaths_p2_5=ps.ddeaths_p2_5 if comb else np.nan, IC95_ddeaths_p97_5=ps.ddeaths_p97_5 if comb else np.nan, nota_PSA='' if comb else 'PSA solo con especificidades combinadas: NA',
                               c1_h_desconocido_cruza_hstar=c1, c2_cohortes_PCT_no_domina_Rochester=c2, c3_RRd1_bdd0=c3, c4_Pambas_menor_0_8_o_IC_cruza_0=c4, c5_muertes_nacionales_menor_0_5=c5, puede_concluir=not (c1 or c2 or c3 or c4 or c5)))
    pd.DataFrame(FR).assign(estrategia=lambda d: d.estrategia.str.replace('AAP con ', 'AAP+')).to_csv(os.path.join(OUT, 'umbral_frontera_costo_muertes.csv'), index=False); NC = pd.DataFrame(NC); NC.to_csv(os.path.join(OUT, 'umbral_no_concluir.csv'), index=False)
    # --- nacional (SUPUESTO): N bajo/base/alto x delta por 1000; adopcion plena (anio indice) y media (acumulado 3 y 5 anios) ---
    bia, tab_np, ADOPT = ctx['bia'], ctx['BASE_FOR'], ctx['ADOPT']; NAT = []
    for spec in SPEC:
        for mn, mp in MORT.items():
            t = table(spec, mp); tn = t.loc[S, ctx['COLS']].values.astype(float)
            for nm, w in comps[:5] + [(f'mezcla TA+Rochester f={f:.2f} (ILUSTRATIVA)', {TA: f, RO: 1 - f}) for f in (0.5, 0.85)]:
                cur = np.zeros(len(S)); [cur.__setitem__(S.index(k), x) for k, x in w.items()]
                for ad_n, ad in (('plena', np.ones(M.NYEARS)), ('media', ADOPT)):
                    r = bia(tn, cur, ad)
                    for H in ((1,) if ad_n == 'plena' else (1, 3, 5)):
                        c = {k: r[k][:H].sum() for k in ('cost', 'missed', 'deaths', 'hosp', 'seq_cases')}
                        for kk, nn in ctx['POP'].items():
                            s_ = nn[0] / 1000.0
                            NAT.append(dict(especificidad=spec, escenario_mortalidad=mn, comparador=nm, adopcion=ad_n, horizonte=H, poblacion=kk, N_por_anio=nn[0], etiqueta=ctx['NATTAG'],
                                            dcost_cop_millones=c['cost'] * s_ / 1e6, dibi=c['missed'] * s_, muertes_tardio_escenario_nuevo=r['mt_nuevo'][:H].sum() * s_, muertes_tardio_escenario_actual=r['mt_actual'][:H].sum() * s_, ddeaths_esperadas_modeladas=c['deaths'] * s_, davp_sin_descuento=c['deaths'] * s_ * LE0,
                                            davp_5pct=c['deaths'] * s_ * LE5, dingresos=c['hosp'] * s_, dsecuelas=c['seq_cases'] * s_))
    pd.DataFrame(NAT).to_csv(os.path.join(OUT, 'umbral_nacional_SUPUESTO.csv'), index=False)
    # --- figuras (sin recortes) ---
    def wrap(t, n=95):
        import textwrap; return '\n'.join(textwrap.wrap(t, n))
    fig, axs = plt.subplots(1, 2, figsize=(16, 9)); ff = np.round(np.arange(0, 1.0001, .05), 2); cols = [C1, C2, C3]
    for (spec, c) in zip(SPEC, cols):
        g = G[(G.especificidad == spec) & (G.RRd == 2.0) & (G.mort == 0.0708) & (G.bdd == 0) & G.comparador.str.startswith('mezcla')]
        axs[0].plot(-g.dcost / 1e6, -g.ddeaths, color=c, label=spec.split(' (V')[0]); axs[1].plot(ff, -g.ddeaths, color=c, label=spec.split(' (V')[0])
        fstar = fs[fs.especificidad == spec].f_star.iloc[0]; axs[1].axvline(fstar, color=c, ls=':'); axs[1].text(fstar + 0.01, 0.0385 - 0.004 * list(SPEC).index(spec), f'f*={es(fstar,3)}', color=c, ha='left', fontsize=9, bbox=dict(fc='w', ec='none', pad=1))
    axs[0].set_xlabel('COSTO: practica actual - AAP+PCT (millones de COP por 1000; positivo = AAP+PCT reduce el costo)'); axs[0].set_ylabel('MUERTES POR TRATAMIENTO TARDIO: practica actual - AAP+PCT, por 1000\nlactantes con fiebre sin foco (positivo = AAP+PCT reduce las muertes)')
    axs[1].set_xlabel('f = fraccion de "tratar a todos" en la mezcla actual (resto Rochester, SUPUESTO)'); axs[1].set_ylabel('MUERTES POR TRATAMIENTO TARDIO: practica actual - AAP+PCT, por 1000\nlactantes con fiebre sin foco (positivo = AAP+PCT reduce)')
    for ax in axs: ax.axhline(0, color='k', lw=.8); ax.xaxis.set_major_formatter(fmt(1)); ax.yaxis.set_major_formatter(fmt(3)); ax.legend(fontsize=9)
    axs[0].axvline(0, color='k', lw=.8); fig.suptitle(wrap('Umbral f*: AAP+PCT reduce falsos negativos y muertes por tratamiento tardio solo si f < f* (invariante a RRd, letalidad y bdd). Premisa "practica actual ~ Rochester" = SUPUESTO de opinion de experto, a validar con panel. Adopcion plena, RRd 2, letalidad 7,08%.', 150), x=.01, ha='left', fontsize=12)
    fig.tight_layout(rect=(0, 0, 1, .92)); fig.savefig(os.path.join(OUT, 'fig_umbral_f_star.png'), dpi=120); plt.close(fig)
    fig, axs = plt.subplots(1, 2, figsize=(16, 9), sharey=False)
    for ax, mn in zip(axs, MORT):
        d = pd.DataFrame(FR); d = d[(d.especificidad == 'combinadas (MS2)') & (d.escenario_mortalidad == mn)]
        for _, r in d.iterrows():
            ax.scatter(r.costo_por_1000 / 1e6, r.muertes_por_1000, s=90, color=C1 if r.en_frontera else C3, marker='o' if r.en_frontera else 'x', zorder=3)
        OFF = {PCT: (-8, 12, 'right'), SBS: (10, 4, 'left'), RO: (10, 4, 'left'), PEC: (10, 4, 'left'), PCR: (10, 8, 'left'), TA: (-8, 12, 'right')}
        for _, r in d.iterrows():
            dx, dy, ha_ = OFF[r.estrategia]; ax.annotate(r.estrategia.replace('AAP con ', 'AAP+'), (r.costo_por_1000 / 1e6, r.muertes_por_1000), xytext=(dx, dy), textcoords='offset points', fontsize=9, ha=ha_)
        fr = d[d.en_frontera].sort_values('costo_por_1000'); ax.plot(fr.costo_por_1000 / 1e6, fr.muertes_por_1000, color=C1, lw=1)
        ax.set_title(wrap(f'Frontera costo-muertes, combinadas, {mn}. Azul = en la frontera, gris x = dominada', 60), fontsize=11, loc='left')
        ax.set_xlabel('Costo por 1000 lactantes (millones de COP, anio indice + secuelas 5 anios)'); ax.xaxis.set_major_formatter(fmt(0)); ax.yaxis.set_major_formatter(fmt(3)); ax.margins(x=.15, y=.15)
    axs[0].set_ylabel('Muertes por tratamiento tardio por 1000 lactantes con fiebre sin foco\n(muertes de la estrategia - muertes de Tratar a todos)'); fig.tight_layout(); fig.savefig(os.path.join(OUT, 'fig_frontera_costo_muertes.png'), dpi=120); plt.close(fig)
    fig, axs = plt.subplots(1, 3, figsize=(16, 9))
    for ax, spec in zip(axs, SPEC):
        g = SX[SX.especificidad == spec]; sc_ = ax.scatter(g.w_TA, g.w_Rochester, c=-g.ddeaths, cmap='RdBu', s=70, vmin=-0.05, vmax=0.05)
        ax.set_title(wrap(spec, 28), fontsize=11); ax.set_xlabel('Peso de tratar a todos'); ax.xaxis.set_major_formatter(fmt(1)); ax.yaxis.set_major_formatter(fmt(1))
        for a in np.linspace(0, 1, 21):                    # curva de nivel Se_mezcla = Se_PCT sobre el simplex (PCR = 1 - a - b)
            sT, sR, sC, sP = se_of(spec, TA), se_of(spec, RO), se_of(spec, PCR), se_of(spec, PCT)
            if abs(sR - sC) > 1e-12:
                b = (sP - sC - a * (sT - sC)) / (sR - sC)
                if 0 <= b <= 1 - a: ax.plot(a, b, 'k.', ms=2)
    axs[0].set_ylabel('Peso de Rochester (SUPUESTO); PCR = resto'); cb = fig.colorbar(sc_, ax=axs, shrink=.8); cb.set_label('MUERTES POR TRATAMIENTO TARDIO: mezcla actual - AAP+PCT, por 1000\nlactantes con fiebre sin foco (azul = AAP+PCT reduce, rojo = AAP+PCT aumenta)', fontsize=10); fig.text(.01, .02, 'Puntos negros: Se_mezcla = Se_PCT (umbral). Pesos: tratar a todos (eje x), Rochester (eje y), AAP+PCR (resto). Mezclas ILUSTRATIVAS.', fontsize=10)
    fig.suptitle(wrap('Simplex tratar a todos / Rochester / AAP+PCR: signo de (mezcla actual - AAP+PCT) en muertes por tratamiento tardio (adopcion plena, RRd 2, letalidad 7,08%)', 140), x=.01, ha='left', fontsize=12)
    fig.savefig(os.path.join(OUT, 'fig_simplex.png'), dpi=120, bbox_inches=None); plt.close(fig)
    pd.DataFrame([dict(parametro='mediana de la fraccion de la diferencia de muertes por tratamiento tardio (Rochester - AAP+PCT) atribuible a bdd en el PSA original U(0;0,10)', valor=bdd_share), dict(parametro='Beta bdd recalibrado: a', valor=a_), dict(parametro='Beta bdd recalibrado: b', valor=b_),
                  dict(parametro='LE sin descuento / 3% / 5%', valor=f'{LE0:.2f} / {LE(0.03):.2f} / {LE5:.2f}')]).to_csv(os.path.join(OUT, 'umbral_notas_psa.csv'), index=False)
    return dict(RS=RS, fs=fs, P=P, PS=PS, NC=NC, G=G, bdd_share=bdd_share, a_beta=(a_, b_), X=pd.DataFrame(X))
