"""
ms4_bia.py -- Analisis de impacto presupuestal (BIA) de la ruta AAP 2021 con PCT para lactantes febriles de 29-60 dias,
Colombia. Perspectiva pagador (SGSSS). Sin descuento. COP constantes de 2026. Version 2 (ronda 1 de revision).

Insumos : ms2_model_bia.py (copia del modelo de MS2; salidas guardadas en ../data/psa_bia_draws.csv, semilla 20261208)
          ../data_raw/H3_poblacion_elegible.csv (filas S1-S4, SUPUESTO) y H2_datos.csv (nacidos 2024); si no existe H3 -> PLACEHOLDER
Uso     : python ms4_bia.py                 (resultados por 1000 lactantes; sin tablas nacionales)
          python ms4_bia.py --exploratory   (ademas tablas nacionales con PLACEHOLDER rotulado, NO DATO)
          python ms4_bia.py --final         (falla si la poblacion es PLACEHOLDER o falta H3)
Opciones: --adoption media|lenta|rapida (caso base: media del protocolo 1.6)  --h-base 850

DEFINICIONES
 Cohorte anual de 1000 lactantes elegibles. Costos del anio de la consulta en el anio t; costo medico anual de secuelas
 de meningitis arrastrado a los anios t..H (sin descuento, sin componente no medico, truncado al horizonte; se imputa
 desde el anio indice t=0 como en el Markov de MS2; la muerte no se costea). Signo: positivo = mayor gasto (nuevo - actual).
 SALIDAS (R3): (i) impacto ANUAL por anio calendario 1..5 por 1000 lactantes elegibles por anio; (ii) ACUMULADO real a
 1, 3 y 5 anios para esa misma cohorte anual (suma de los anios); (iii) diferencia por lactante con adopcion PLENA
 (100%, sin rampa) en el anio indice (separa efecto de adopcion y efecto por lactante).
 ESCENARIO ACTUAL (R1): residual R = manejo no protocolizado basado en PCR = mismas pruebas y Se/Sp que AAP+PCR (caso
 base); Rochester y 'tratar a todos' son sensibilidad. Mezcla actual = f x TratarATodos + (1-f) x R, con f a partir de la
 tasa de hospitalizacion h (por 1000): f = (h - h_R)/(1000 - h_R). h por debajo de h_R (574 con AAP+PCR) o de 459 (minimo
 de cualquier estrategia) esta FUERA DEL DOMINIO del arbol y se recorta a f=0 (caso Bogota 2007-08, h=337).
 ESCENARIO NUEVO: a_t x AAP+PCT + (1-a_t) x actual (desplazamiento proporcional).
 Comparadores: 'Actual->PCT' y 'PCR->PCT' (= actual con f=0 y R=PCR).
 Conjuntos de especificidad (protocolo 2.2): combinadas (MS2), REVISE II 29-60 d, cohortes individuales (Velasco / Montreal).
"""
import os, sys, re, argparse
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ms2_model_bia as M
import ms4_alias
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from scipy.optimize import brentq

ap = argparse.ArgumentParser()
ap.add_argument('--final', action='store_true'); ap.add_argument('--exploratory', action='store_true')
ap.add_argument('--adoption', default='media'); ap.add_argument('--h-base', type=float, default=850.0)
args = ap.parse_args()
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
OUT = os.path.join(ROOT, 'outputs', 'bia'); os.makedirs(OUT, exist_ok=True); ms4_alias.install(OUT)   # nombres finales: falsos negativos / muertes por tratamiento tardio
POP_PATH = os.path.join(ROOT, 'data_raw', 'H3_poblacion_elegible.csv')
TRM = M.TRM   # 3468,37 COP/USD: valor de MS2 (2026); fuente primaria NO documentada en MS2 (verificar BanRep). USD solo referencia.
S = M.STRATS; ix = {s: i for i, s in enumerate(S)}; NY = 5
COLS = ['cost_1y'] + [f'seq_y{t}' for t in range(NY)] + ['missed', 'hosp', 'hosp_total', 'deaths', 'lp', 'bed_days', 'abx_days', 'seq_cases']
ci = {c: i for i, c in enumerate(COLS)}
PCT, PCR, TA, RO = 'AAP con PCT', 'AAP con PCR', 'Tratar a todos', 'Rochester'
ADOPTS = {'lenta': [.10, .20, .30, .35, .40], 'media': [.20, .40, .50, .55, .60], 'rapida': [.40, .60, .70, .75, .80], 'plena': [1.0] * NY}  # protocolo 1.6 (anio 1/2/3/5); anio 4 interpolado
ADOPT = np.array(ADOPTS[args.adoption])
SPEC = {'combinadas (MS2)': {}, 'REVISE II 29-60 d': {PCT: (97 / 105, 4225 / 6665), PCR: (113 / 118, 872 / 2377)},
        'cohortes individuales (Velasco / Montreal)': {PCT: (50 / 57, 704 / 1507), PCR: (77 / 78, 989 / 1949)}}

# ------------------------------ poblacion elegible (H3) ------------------------------
def read_pop():
    """Poblacion elegible = nacidos DANE 2024 definitivo (H2) x tasa de consultas de urgencias por fiebre 29-60 d por 1000 nacidos (H3 S1-S3,
    SUPUESTO; ya restringida a sanos y a termino, por lo que NO se aplica de nuevo p_termino: se evita doble conteo) x proporcion elegible AAP (H3 S4).
    N constante por anio (natalidad en caida no modelada)."""
    if not os.path.exists(POP_PATH): return None, 'falta H3_poblacion_elegible.csv'
    d = pd.read_csv(POP_PATH).set_index('id')
    try:
        rate = [float(d.loc[i, 'valor']) for i in ('S1', 'S2', 'S3')]
        prop = [float(x) for x in re.findall(r'(\d\.\d+)', str(d.loc['S4', 'valor']))]
        h2 = pd.read_csv(os.path.join(ROOT, 'data_raw', 'H2_datos.csv')).set_index('parametro')
        births = float(h2.loc['nacimientos_vivos_2024_definitivo', 'valor'])
    except (KeyError, ValueError) as e: sys.exit(f'ERROR: formato de H3/H2 no reconocido ({e!r})')
    if len(prop) != 3 or births != 453901: sys.exit('ERROR: S4 debe traer 3 proporciones y nacidos 2024 definitivo = 453901')
    n = [births * r / 1000 * p for r, p in zip(rate, prop)]
    return {k: np.full(NY, v) for k, v in zip(('bajo', 'base', 'alto'), n)}, 'H3 S1-S5 (SUPUESTO) x nacidos DANE 2024 definitivo 453.901 (H2)'
POP, POPSRC = read_pop(); PLACEHOLDER = POP is None
if PLACEHOLDER:
    msg = f'POBLACION = PLACEHOLDER ({POPSRC})'
    if args.final: sys.exit('ERROR (--final): ' + msg)
    print('*** ' + msg + (' ; tablas nacionales solo con --exploratory ***' if not args.exploratory else ' ; tablas nacionales con 10.000/20.000/40.000 (NO ES DATO) ***'))
    POP = {'bajo': np.full(NY, 10000.), 'base': np.full(NY, 20000.), 'alto': np.full(NY, 40000.)}
DO_NAT = (not PLACEHOLDER) or args.exploratory
NATTAG = 'SUPUESTO' if not PLACEHOLDER else 'PLACEHOLDER (NO ES DATO)'

# ------------------------------ insumos del modelo ------------------------------
draws = pd.read_csv(os.path.join(ROOT, 'data', 'psa_bia_draws.csv'))
def tab_from_run(p=None, acc=None, ward=None):
    old = M.SOAT['ward']
    if ward is not None: M.SOAT['ward'] = ward
    try: d = M.run_bia({**M.P, **(p or {})}, {**M.pooled, **(acc or {})})
    finally: M.SOAT['ward'] = old
    return d.loc[S, COLS].values.astype(float)
DRAWTABS = [np.array([[draws.iloc[i][f'{c}|{s}'] for c in COLS] for s in S]) for i in range(len(draws))]
BASE = {k: tab_from_run(acc=a) for k, a in SPEC.items()}

def mix(res, f):
    v = np.zeros(len(S)); v[ix[TA]] += f; v[ix[res]] += 1 - f; return v
def f_from_h(h, res, tab):
    hr = tab[ix[res], ci['hosp']]; return float(np.clip((h - hr) / (1000 - hr), 0, 1)), h < hr
E_NEW = np.eye(len(S))[ix[PCT]]
def pure(k): v = np.zeros(len(S)); v[ix[k]] = 1.0; return v

def bia(tab, cur, adopt, new_k=PCT):
    """Por cohorte anual de 1000 lactantes. Costos por anio calendario (0..4); desenlaces clinicos por anio de cohorte.
    Motor GENERALIZADO: new_k = cualquier estrategia como 'nueva' (defecto AAP con PCT); cur = mezcla de referencia (p. ej. Rochester puro). Diferencias internas = nueva - referencia;
    ademas devuelve columnas ABSOLUTAS por escenario (abs_*_nuevo / abs_*_actual) para construir Rochester - alternativa."""
    E_NEW = np.eye(len(S))[ix[new_k]]
    ab = {f'abs_{k}_{w}': np.zeros(NY) for k in ('missed', 'hosp', 'deaths') for w in ('nuevo', 'actual')}
    cost = np.zeros(NY); cur_cost = np.zeros(NY); new_cost = np.zeros(NY); dn = np.zeros(NY); dc = np.zeros(NY); clin = {k: np.zeros(NY) for k in ['missed', 'hosp', 'hosp_total', 'deaths', 'lp', 'bed_days', 'abx_days', 'seq_cases']}
    for t in range(NY):
        a = adopt[t]; new = a * E_NEW + (1 - a) * cur
        for u in range(t, NY):
            j = u - t; c_n = new @ tab[:, ci[f'seq_y{j}']] + (new @ tab[:, 0] if j == 0 else 0); c_c = cur @ tab[:, ci[f'seq_y{j}']] + (cur @ tab[:, 0] if j == 0 else 0)
            cost[u] += 1000 * (c_n - c_c); new_cost[u] += 1000 * c_n; cur_cost[u] += 1000 * c_c
        for k in clin: clin[k][t] = (new - cur) @ tab[:, ci[k]]
        dn[t] = new @ tab[:, ci['deaths']]; dc[t] = cur @ tab[:, ci['deaths']]
        for k in ('missed', 'hosp', 'deaths'): ab[f'abs_{k}_nuevo'][t] = new @ tab[:, ci[k]]; ab[f'abs_{k}_actual'][t] = cur @ tab[:, ci[k]]
    ta = np.full(NY, tab[ix[TA], ci['deaths']])   # muertes de Tratar a todos (referencia sin falsos negativos)
    return dict(cost=cost, new_cost=new_cost, cur_cost=cur_cost, **clin, **ab, mt_nuevo=dn - ta, mt_actual=dc - ta)
def cum(r, H): return {k: r[k][:H].sum() for k in r}

# ------------------------------ escenarios ------------------------------
tab0 = BASE['combinadas (MS2)']
hbase = args.h_base
fb, _ = f_from_h(hbase, PCR, tab0)
LAB_ACT = 'Mezcla actual->PCT (residual PCR, ILUSTRATIVO)'; LAB_RO = 'Mezcla actual->PCT (residual Rochester, ILUSTRATIVO)'
def rows_for(tab):
    """Filas de escenario con f recalculado a partir de h CON LA TABLA (juego de especificidad) en uso (B1).
    h = ingresos por 1000 (verdaderos + falsos positivos). Se omite toda h < h_R del juego (fuera de dominio, no alcanzable: no se recorta a f=0)."""
    R = []
    R.append(('PCR->PCT', PCR, 0.0, 'residual puro (h = h_R)', mix(PCR, 0.0)))
    for h, cal in ((700, 'h=700 (ilustrativo)'), (850, 'h=850 (ilustrativo)'), (1000, 'h=1000 (cota superior teorica: todos hospitalizados)')):
        f, out = f_from_h(h, PCR, tab)
        if not out: R.append((LAB_ACT, PCR, f, cal, mix(PCR, f)))
    for h in (700, 850):
        f, out = f_from_h(h, RO, tab)
        if not out: R.append((LAB_RO, RO, f, f'h={h} (ilustrativo)', mix(RO, f)))
    R.append((LAB_RO, RO, 0.0, 'Rochester puro (referencia de la version previa)', mix(RO, 0.0)))
    return R + [('Actual->PCT (' + k.split(' (')[0] + ', ILUSTRATIVA)', None, np.nan, k, v) for k, v in REFMIX.items()]
# Mezclas de referencia del protocolo 1.5 (participaciones ILUSTRATIVAS, sin dato: el protocolo no las cuantifica)
def vmix(**kw):
    v = np.zeros(len(S))
    for k, x in kw.items(): v[ix[k.replace('_', ' ')]] = x
    return v
REFMIX = {'Mezcla ref. A conservadora (ILUSTRATIVA: 70% TA, 20% Rochester, 10% PCR)': vmix(Tratar_a_todos=.7, Rochester=.2, AAP_con_PCR=.1),
          'Mezcla ref. B intermedia (ILUSTRATIVA: 30% TA, 30% Rochester, 40% PCR)': vmix(Tratar_a_todos=.3, Rochester=.3, AAP_con_PCR=.4),
          'Mezcla ref. C moderna (ILUSTRATIVA: 10% TA, 10% Rochester, 40% PCR, 40% PECARN)': vmix(Tratar_a_todos=.1, Rochester=.1, AAP_con_PCR=.4, PECARN=.4)}
ROWS = rows_for(tab0)   # filas con la calibracion de las especificidades combinadas (PSA, adopcion, tornado)

def metrics(r, H, tab=None):
    c = cum(r, H); d = dict(dcost_cop=c['cost'], dcost_usd=c['cost'] / TRM, dmissed=c['missed'], dhosp=c['hosp'], dhosp_total=c['hosp_total'], ddeaths=c['deaths'],
        dlp=c['lp'], dbed_days=c['bed_days'], dcamas_anio=c['bed_days'] / 365, dabx_days=c['abx_days'], dseq_cases=c['seq_cases'],
             muertes_tardio_escenario_nuevo=c['mt_nuevo'], muertes_tardio_escenario_actual=c['mt_actual'])
    d['cop_ahorrado_por_IBI_adicional'] = -c['cost'] / c['missed'] if (c['cost'] < 0 and c['missed'] > 1e-9) else np.nan
    d['cop_ahorrado_por_ingreso_evitado'] = c['cost'] / c['hosp'] if (c['cost'] < 0 and c['hosp'] < -1e-9) else np.nan
    return d
recs = []; ann = []
for spec, acc in SPEC.items():
    tab = BASE[spec]
    for (lab, res, f, cal, cur) in rows_for(tab):
        r = bia(tab, cur, ADOPT)
        hcur = cur @ tab[:, ci['hosp']]
        for H in (1, 3, 5): recs.append(dict(especificidad=spec, comparador=lab, residual=res, f=f, calibracion=cal, h_actual=hcur, fuera_de_dominio=False, adopcion=args.adoption, horizonte=H, **metrics(r, H)))
        for u in range(NY): ann.append(dict(especificidad=spec, comparador=lab, calibracion=cal, adopcion=args.adoption, anio=2027 + u, dcost_cop=r['cost'][u], dcost_usd=r['cost'][u] / TRM,
                                            dmissed=r['missed'][u], dhosp=r['hosp'][u], dhosp_total=r['hosp_total'][u], ddeaths=r['deaths'][u], muertes_tardio_escenario_nuevo=r['mt_nuevo'][u], muertes_tardio_escenario_actual=r['mt_actual'][u], dlp=r['lp'][u], dbed_days=r['bed_days'][u], dabx_days=r['abx_days'][u]))
        rp = bia(tab, cur, np.array(ADOPTS['plena']))      # (iii) por lactante con adopcion plena, anio indice
        recs.append(dict(especificidad=spec, comparador=lab, residual=res, f=f, calibracion=cal, h_actual=hcur, fuera_de_dominio=False, adopcion='plena (sin rampa)', horizonte='anio indice',
                         **metrics({k: v[:1] for k, v in rp.items()}, 1)))
sc = pd.DataFrame(recs)
# PSA (solo especificidades combinadas, adopcion del caso base): incertidumbre clinico-economica de MS2
def psa_rows():
    out = []
    for (lab, res, f, cal, cur) in ROWS:
        rs = [bia(t, cur, ADOPT) for t in DRAWTABS]
        for H in (1, 3, 5):
            c = np.array([x['cost'][:H].sum() for x in rs]); m = np.array([x['missed'][:H].sum() for x in rs]); h = np.array([x['hosp'][:H].sum() for x in rs])
            q = lambda a: (np.median(a), np.percentile(a, 2.5), np.percentile(a, 97.5))
            out.append(dict(especificidad='combinadas (MS2)', comparador=lab, calibracion=cal, horizonte=H, adopcion=args.adoption,
                psa_dcost_mediana=q(c)[0], psa_dcost_p2_5=q(c)[1], psa_dcost_p97_5=q(c)[2], psa_dmissed_mediana=q(m)[0], psa_dmissed_p2_5=q(m)[1], psa_dmissed_p97_5=q(m)[2],
                psa_dhosp_mediana=q(h)[0], psa_dhosp_p2_5=q(h)[1], psa_dhosp_p97_5=q(h)[2],
                P_alternativa_gasta_menos_CONDICIONAL_a_especificidades_combinadas_y_mezcla_fija=(c < 0).mean()))
    return pd.DataFrame(out)
pa = psa_rows()
sc = sc.merge(pa, on=['especificidad', 'comparador', 'calibracion', 'horizonte', 'adopcion'], how='left')
sc.to_csv(os.path.join(OUT, 'bia_escenarios.csv'), index=False)
pd.DataFrame(ann).to_csv(os.path.join(OUT, 'bia_impacto_anual_por_1000.csv'), index=False)

# adopcion como escenario (no tornado)
ad = []
for an, av in ADOPTS.items():
    if an == 'plena': continue
    for (lab, res, f, cal, cur) in ROWS:
        for H in (1, 3, 5): ad.append(dict(adopcion=an, comparador=lab, calibracion=cal, horizonte=H, **metrics(bia(tab0, cur, np.array(av)), H)))
pd.DataFrame(ad).to_csv(os.path.join(OUT, 'bia_escenarios_adopcion.csv'), index=False)

# ------------------------------ tornado por comparador (R6) ------------------------------
fbase, _ = f_from_h(hbase, PCR, tab0)
CUR_T = {'Tratar a todos->AAP+PCT (central)': pure(TA)}
CUR_NM = {'Tratar a todos->AAP+PCT (central)': 'Tratar a todos (todos hospitalizados con antibiotico)'}
CUR_FILE = {'Tratar a todos->AAP+PCT (central)': 'PCT_vs_TratarATodos'}
se1, sp1 = M.pooled[PCT]; se2, sp2 = M.pooled[PCR]
TOR = [('Especificidad AAP+PCT (0,388-0,706)', 0.388, 0.706, lambda v: dict(acc={PCT: (se1, v)})),
       ('Sensibilidad AAP+PCT (0,848-0,942)', 0.848, 0.942, lambda v: dict(acc={PCT: (v, sp1)})),
       ('Precio PCT +/-40% (COP 97.200-226.800)', 97200, 226800, lambda v: dict(p={'c_pct': v})), ('Estancia falso positivo (2-6 d)', 2.0, 6.0, lambda v: dict(p={'fp_days': v})),
       ('Estancia bacteriemia (6,5-10 d) [efecto 0]', 6.5, 10.0, lambda v: dict(p={'bact_days': v})), ('Estancia meningitis (14-28 d) [efecto 0]', 14, 28, lambda v: dict(p={'men_los': v})),
       ('Prevalencia IBI (1,5-4,0%)', 0.015, 0.04, lambda v: dict(p={'prev': v})), ('Letalidad meningitis (3,5-14%)', 0.035, 0.14, lambda v: dict(p={'mort': v})),
       ('Secuelas post-meningitis (5-20%)', 0.05, 0.20, lambda v: dict(p={'seq': v})), ('Meningitis entre IBI (15-25%)', 0.15, 0.25, lambda v: dict(p={'pmen': v})),
       ('RR de retraso (1-4)', 1.0, 4.0, lambda v: dict(p={'RRd': v})), ('Costo anual de secuelas (+/-25%)', 0.75, 1.25, lambda v: dict(p={'seq_cost_mult': v})),
       ('Tarifa de cama (+/-25%; rango propio, no de MS2)', 0.75 * M.SOAT['ward'], 1.25 * M.SOAT['ward'], lambda v: dict(ward=v)),
       ('[Umbral, no incertidumbre] Precio PCT hasta USD 97,03 (empate MS2)', 162000, 97.03 * TRM, lambda v: dict(p={'c_pct': v}))]
tr = []
for cname, cur in CUR_T.items():
    b = cum(bia(tab0, cur, ADOPT), 3)
    for lab, lo, hi, fn in TOR:
        a = cum(bia(tab_from_run(**fn(lo)), cur, ADOPT), 3); c = cum(bia(tab_from_run(**fn(hi)), cur, ADOPT), 3)
        tr.append(dict(comparador=cname, parametro=lab, valor_bajo=lo, valor_alto=hi, base_dcost_cop=b['cost'], dcost_bajo=a['cost'], dcost_alto=c['cost'], dmissed_bajo=a['missed'], dmissed_alto=c['missed'],
                       dhosp_bajo=a['hosp'], dhosp_alto=c['hosp'], rango=abs(c['cost'] - a['cost']), es_umbral=lab.startswith('[Umbral')))
tor = pd.DataFrame(tr); tor.to_csv(os.path.join(OUT, 'bia_tornado.csv'), index=False)
# barrido de precio y precio de empate (costo acumulado a 3 anios = 0)
sw = []
for cname, cur in CUR_T.items():
    for usdp in (28.0, 46.7, 60, 80, 97.03, 120):
        pr = usdp * TRM; r = cum(bia(tab_from_run({'c_pct': pr}), cur, ADOPT), 3); sw.append(dict(comparador=cname, precio_pct_usd=usdp, precio_pct_cop=pr, dcost_acum_3a_cop=r['cost'], dmissed=r['missed']))
    f_ = lambda p: cum(bia(tab_from_run({'c_pct': p}), cur, ADOPT), 3)['cost']
    try: be = brentq(f_, 50000, 5e6); sw.append(dict(comparador=cname, precio_pct_usd=be / TRM, precio_pct_cop=be, dcost_acum_3a_cop=0.0, dmissed=np.nan, nota='precio de empate (impacto presupuestal = 0)'))
    except ValueError: sw.append(dict(comparador=cname, nota='sin precio de empate en 50.000-5.000.000 COP'))
pd.DataFrame(sw).to_csv(os.path.join(OUT, 'bia_precio_pct_barrido.csv'), index=False)

# ------------------------------ tablas nacionales (rango rotulado) ------------------------------
if DO_NAT:
    # N constante por anio (H3 entrega un valor por escenario) => escala lineal sobre el resultado por 1000
    nat = []
    for spec in SPEC:
        for (lab, res, f, cal, cur) in rows_for(BASE[spec]):
            r = bia(BASE[spec], cur, ADOPT)
            for H in (1, 3, 5):
                m = cum(r, H); row = dict(especificidad=spec, comparador=lab, calibracion=cal, horizonte=H, etiqueta=NATTAG)
                for k in ('bajo', 'base', 'alto'):
                    s_ = POP[k][0] / 1000.0   # N constante por anio => escala lineal sobre el resultado por 1000
                    row[f'N_{k}_por_anio'] = POP[k][0]; row[f'dcost_{k}_cop_millones'] = m['cost'] * s_ / 1e6; row[f'dmissed_{k}'] = m['missed'] * s_
                    row[f'dhosp_{k}'] = m['hosp'] * s_; row[f'ddeaths_{k}'] = m['deaths'] * s_; row[f'muertes_tardio_escenario_nuevo_{k}'] = m['mt_nuevo'] * s_; row[f'muertes_tardio_escenario_actual_{k}'] = m['mt_actual'] * s_; row[f'dlp_{k}'] = m['lp'] * s_; row[f'dbed_days_{k}'] = m['bed_days'] * s_; row[f'dabx_days_{k}'] = m['abx_days'] * s_
                nat.append(row)
    pd.DataFrame(nat).to_csv(os.path.join(OUT, 'bia_nacional_rango_SUPUESTO.csv'), index=False)

# ------------------------------ figuras 16:9, espanol, coma decimal ------------------------------
def es(x, d=1):
    s = f'{x:,.{d}f}'; return s.replace(',', '#').replace('.', ',').replace('#', '.')
fmt = lambda d=0: FuncFormatter(lambda x, _: es(x, d))
plt.rcParams.update({'font.size': 11, 'axes.spines.top': False, 'axes.spines.right': False})
C1, C2, C3 = '#1b6ca8', '#d95f02', '#6a6a6a'
for cname in CUR_T:
    t = tor[tor.comparador == cname].sort_values('rango').reset_index(drop=True); b = -t.base_dcost_cop[0] / 1e6
    fig, ax = plt.subplots(figsize=(16, 9))
    span = max(t.dcost_bajo.max(), t.dcost_alto.max(), t.base_dcost_cop.max()) / 1e6 - min(t.dcost_bajo.min(), t.dcost_alto.min(), t.base_dcost_cop.min()) / 1e6   # (el signo no cambia la amplitud)
    for i, r in t.iterrows():
        lo, hi = -r.dcost_bajo / 1e6, -r.dcost_alto / 1e6; hatch = '//' if r.es_umbral else None
        ax.barh(i, lo - b, left=b, color=C1, height=.6, hatch=hatch); ax.barh(i, hi - b, left=b, color=C2, height=.6, hatch=hatch)
        if abs(hi - lo) < 0.06 * span: ax.text(max(lo, hi, b) + 0.01 * span, i, f'{es(lo,1)} | {es(hi,1)}', ha='left', va='center', fontsize=9)   # barras angostas: una sola etiqueta, sin solapes
        else:
            ax.text(min(lo, hi) - 0.01 * span, i, es(min(lo, hi), 1), ha='right', va='center', fontsize=9); ax.text(max(lo, hi) + 0.01 * span, i, es(max(lo, hi), 1), ha='left', va='center', fontsize=9)
    ax.axvline(b, color='k', lw=1); ax.set_yticks(range(len(t))); ax.set_yticklabels(t.parametro, fontsize=10); ax.xaxis.set_major_formatter(fmt(0)); ax.margins(x=.15)
    import textwrap
    ax.set_xlabel('\n'.join(textwrap.wrap('Impacto presupuestal ACUMULADO a 3 anios por cohorte anual de 1000 lactantes elegibles, Tratar a todos - AAP+PCT (millones de COP de 2026; positivo = AAP+PCT gasta menos que Tratar a todos; NO es ahorro neto: ver falsos negativos y muertes por tratamiento tardio en el titulo)', 120)))
    from types import SimpleNamespace as _NS
    _mtm = np.median([(lambda r_: r_['mt_actual'][:3].sum() - r_['mt_nuevo'][:3].sum())(bia(t_, CUR_T[cname], ADOPT)) for t_ in DRAWTABS]) if 'MED_MT' not in globals() else MED_MT
    globals()['MED_MT'] = _mtm
    _r = cum(bia(tab0, CUR_T[cname], ADOPT), 3); bm = _NS(dmissed=_r['missed'], ddeaths=_r['deaths'], dhosp=_r['hosp'])
    ax.set_title('\n'.join(textwrap.wrap(f'Analisis univariado: {CUR_NM[cname]} - AAP+PCT; adopcion {args.adoption}, acumulado a 3 anios. Caso base: Tratar a todos - AAP+PCT = {es(b,1)} millones de COP, {es(-bm.dmissed,2)} falsos negativos, {es(-bm.ddeaths,3)} muertes por tratamiento tardio (punto con bdd = 0; mediana PSA {es(_mtm,3)}) y {es(-bm.dhosp,0)} hospitalizaciones por 1000 lactantes con fiebre sin foco (costo y hospitalizaciones positivos = AAP+PCT gasta/hospitaliza menos; falsos negativos y muertes negativos = AAP+PCT deja pasar mas / tiene mas muertes por tratamiento tardio; azul = valor bajo, naranja = valor alto; rayado = umbral)', 115)), loc='left', fontsize=11)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, 'fig_tornado_' + CUR_FILE[cname] + '.png'), dpi=120); plt.close(fig)
sc['horizonte'] = sc.horizonte.astype(str)
import ms4_umbrales as U
import textwrap as _tw
from scipy.stats import beta as _Beta
# ------------------------------ BASE TRATAR A TODOS: Tratar a todos - alternativa (motor generalizado) ------------------------------
# Referencia (practica actual, premisa del usuario) = Tratar a todos puro (todos hospitalizados con antibiotico, 0 falsos negativos). Alternativa = 'nueva' estrategia con la adopcion del protocolo.
# Diferencias = Tratar a todos - alternativa, calculadas restando columnas ABSOLUTAS del motor (bia(..., new_k=alt)). Muertes por tratamiento tardio = muertes de la estrategia - muertes de Tratar a todos (>= 0), asi que TA - alt <= 0.
ALTS = [RO, 'Step-by-Step', 'PECARN', PCR, PCT]; ALT_LAB = {RO: 'Rochester', 'Step-by-Step': 'Step-by-Step', 'PECARN': 'PECARN', PCR: 'AAP+PCR', PCT: 'AAP+PCT'}
MORTS = {'MS2 original (mort 7,08%, bdd 0)': {}, 'recalibrada BIA (mort 4%, bdd 0)': {'mort': 0.04, 'bact_delay_death': 0.0}}
ADSETS = [('media', ADOPTS['media'], (1, 3, 5)), ('lenta', ADOPTS['lenta'], (1, 3, 5)), ('rapida', ADOPTS['rapida'], (1, 3, 5)), ('plena', ADOPTS['plena'], (1,))]
LEs = {0: U.LE(0.0), 3: U.LE(0.03), 5: U.LE(0.05)}
def vec(r, H):
    z = lambda k: r[k][:H].sum()
    return dict(cost=z('cur_cost') - z('new_cost'), fn=z('abs_missed_actual') - z('abs_missed_nuevo'), hosp=z('abs_hosp_actual') - z('abs_hosp_nuevo'), mt=z('mt_actual') - z('mt_nuevo'))
def metr(v):
    c, f, m = np.asarray(v['cost'], float), np.asarray(v['fn'], float), np.asarray(v['mt'], float); o = dict(v)
    with np.errstate(all='ignore'):
        o['r_fn'] = np.where((c > 0) & (f < -1e-12), c / -f, np.nan); o['r_mt'] = np.where((c > 0) & (m < -1e-12), c / -m, np.nan)
        for k_, le in LEs.items(): o[f'avp{k_}'] = m * le
        o['inv_mt'] = np.where((c > 0) & (m < -1e-12), -m / (c / 1e9), np.nan); o['r_avp0'] = np.where((c > 0) & (m < -1e-12), c / (-m * LEs[0]), np.nan); o['r_avp5'] = np.where((c > 0) & (m < -1e-12), c / (-m * LEs[5]), np.nan)
    return o
MEAS = [('costo_cop_TratarATodos_menos_alternativa', 'cost'), ('falsos_negativos_TratarATodos_menos_alternativa', 'fn'), ('hospitalizaciones_TratarATodos_menos_alternativa', 'hosp'), ('muertes_tardio_TratarATodos_menos_alternativa', 'mt'),
        ('cop_evitado_por_falso_negativo_adicional', 'r_fn'), ('cop_evitado_por_muerte_tardio_adicional', 'r_mt'), ('muertes_tardio_adicionales_por_1000M_COP_evitados', 'inv_mt'), ('AVP_TratarATodos_menos_alternativa_0pct', 'avp0'), ('AVP_TratarATodos_menos_alternativa_3pct', 'avp3'), ('AVP_TratarATodos_menos_alternativa_5pct', 'avp5'),
        ('cop_evitado_por_AVP_adicional_0pct', 'r_avp0'), ('cop_evitado_por_AVP_adicional_5pct', 'r_avp5')]
# PSA original (3000 sorteos MS2) y recalibrado (mortalidad triangular 2,8-4-8%, bdd ~ Beta media 0,5%; flujo aparte semilla 20261209)
_m = 0.005; _a = brentq(lambda a: _Beta.ppf(0.975, a, a * (1 - _m) / _m) - 0.02, 0.2, 20); _b = _a * (1 - _m) / _m
_rng = np.random.default_rng(20261209); _mort = _rng.triangular(0.028, 0.04, 0.08, len(draws)); _bdd = _rng.beta(_a, _b, len(draws))
_keys = ['prev', 'pmen', 'mort', 'seq', 'RRd', 'bact_delay_death', 'c_pct', 'fp_days', 'bact_days', 'men_los', 'men_icu', 'u_hosp', 'u_menrec', 'u_deaf', 'u_mild', 'u_sev', 'seq_cost_mult']
RECTABS = []
for i in range(len(draws)):
    r_ = draws.iloc[i]; p_ = {k: r_[k] for k in _keys}; p_['mort'] = _mort[i]; p_['bact_delay_death'] = _bdd[i]
    RECTABS.append(M.run_bia({**M.P, **p_}, {s_: (r_[f'se|{s_}'], r_[f'sp|{s_}']) for s_ in S}).loc[S, COLS].values.astype(float))
def psa_vecs(tabs):
    V = {}
    for an, av, Hs in ADSETS:
        for alt in ALTS:
            for H in Hs: V[(an, alt, H)] = {k: np.zeros(len(tabs)) for k in ('cost', 'fn', 'hosp', 'mt')}
            for i, t in enumerate(tabs):
                r = bia(t, pure(TA), np.array(av), new_k=alt)
                for H in Hs:
                    v = vec(r, H)
                    for k in v: V[(an, alt, H)][k][i] = v[k]
    return {k: metr(v) for k, v in V.items()}
PSA = {'MS2 original (mort 7,08%, bdd 0)': psa_vecs(DRAWTABS), 'recalibrada BIA (mort 4%, bdd 0)': psa_vecs(RECTABS)}
RB = []
for mn, mp in MORTS.items():
    for spec, acc in SPEC.items():
        tabm = tab_from_run(p=mp, acc=acc)
        for alt in ALTS:
            if spec != 'combinadas (MS2)' and alt not in (PCT, PCR): continue      # REVISE II y cohortes solo cambian AAP+PCT y AAP+PCR
            for an, av, Hs in ADSETS:
                for H in Hs:
                    r = bia(tabm, pure(TA), np.array(av), new_k=alt); z = lambda k: r[k][:H].sum(); m = metr(vec(r, H))
                    row = dict(especificidad=spec, escenario_mortalidad=mn, rol='CENTRAL' if (spec == 'combinadas (MS2)' and mn.startswith('MS2')) else 'sensibilidad', alternativa=ALT_LAB[alt], adopcion=an if an != 'plena' else 'plena (sin rampa)', horizonte_anios=H if an != 'plena' else 'anio indice',
                               costo_cop_TratarATodos=z('cur_cost'), costo_cop_escenario_con_alternativa=z('new_cost'), falsos_negativos_TratarATodos=z('abs_missed_actual'), falsos_negativos_escenario_con_alternativa=z('abs_missed_nuevo'),
                               hospitalizaciones_TratarATodos=z('abs_hosp_actual'), hospitalizaciones_escenario_con_alternativa=z('abs_hosp_nuevo'), muertes_tardio_TratarATodos=z('mt_actual'), muertes_tardio_escenario_con_alternativa=z('mt_nuevo'))
                    for nm, key in MEAS: row[nm] = float(m[key])
                    for nm, key in MEAS:
                        if spec == 'combinadas (MS2)':
                            x = PSA[mn][(an, alt, H)][key]; row[nm + '_IC95_PSA_p2_5'] = float(np.nanpercentile(x, 2.5)) if np.isfinite(x).any() else np.nan; row[nm + '_IC95_PSA_p97_5'] = float(np.nanpercentile(x, 97.5)) if np.isfinite(x).any() else np.nan
                        else: row[nm + '_IC95_PSA_p2_5'] = row[nm + '_IC95_PSA_p97_5'] = np.nan
                    if spec == 'combinadas (MS2)':
                        row['muertes_tardio_TratarATodos_menos_alternativa_PSA_mediana'] = float(np.median(PSA[mn][(an, alt, H)]['mt'])); row['P_costo_TratarATodos_menos_alternativa_positivo_PSA'] = float((PSA[mn][(an, alt, H)]['cost'] > 0).mean())
                        row['cop_evitado_por_muerte_tardio_adicional_PSA_mediana'] = float(np.nanmedian(PSA[mn][(an, alt, H)]['r_mt'])); row['muertes_tardio_adicionales_por_1000M_COP_evitados_PSA_mediana'] = float(np.nanmedian(PSA[mn][(an, alt, H)]['inv_mt'])); row['prop_PSA_con_razon_definida_muerte'] = float(np.isfinite(PSA[mn][(an, alt, H)]['r_mt']).mean())
                        row['prop_PSA_con_razon_definida_falso_negativo'] = float(np.isfinite(PSA[mn][(an, alt, H)]['r_fn']).mean())
                    RB.append(row)
RB = pd.DataFrame(RB); RB.to_csv(os.path.join(OUT, 'bia_TratarATodos_menos_alternativa.csv'), index=False)
CEN = RB[(RB.rol == 'CENTRAL') & (RB.adopcion == 'media') & (RB.horizonte_anios == 3)].set_index('alternativa')
REC = RB[(RB.especificidad == 'combinadas (MS2)') & RB.escenario_mortalidad.str.startswith('recal') & (RB.adopcion == 'media') & (RB.horizonte_anios == 3)].set_index('alternativa')
def _ic(df, alt, nm): return df.loc[alt, nm + '_IC95_PSA_p2_5'], df.loc[alt, nm + '_IC95_PSA_p97_5']
# ---- figura central: 4 paneles, 3 anios, adopcion media
LEG = 'Tratar a todos - alternativa. Costo y hospitalizaciones positivos = la alternativa gasta / hospitaliza menos; falsos negativos y muertes negativos = la alternativa deja pasar mas / tiene mas muertes por tratamiento tardio.'
ACUM = 'acumulado 3 anios; cohortes anuales de 1000'
fig, axs = plt.subplots(2, 2, figsize=(16, 9)); axs = axs.ravel(); xs = np.arange(len(ALTS)) * 1.7
for ax, (nm, ttl, k_, dd) in zip(axs, [('costo_cop_TratarATodos_menos_alternativa', f'COSTO: Tratar a todos - alternativa (millones de COP; {ACUM})\npositivo = la alternativa GASTA MENOS', 1e6, 0),
        ('falsos_negativos_TratarATodos_menos_alternativa', f'FALSOS NEGATIVOS: Tratar a todos - alternativa ({ACUM})\nnegativo = la alternativa DEJA PASAR MAS infecciones', 1, 2),
        ('hospitalizaciones_TratarATodos_menos_alternativa', f'HOSPITALIZACIONES: Tratar a todos - alternativa ({ACUM})\npositivo = la alternativa HOSPITALIZA MENOS', 1, 0),
        ('muertes_tardio_TratarATodos_menos_alternativa', f'MUERTES POR TRATAMIENTO TARDIO: Tratar a todos - alternativa ({ACUM})\nnegativo = la alternativa tiene MAS muertes por tratamiento tardio', 1, 3)]):
    vals = np.array([CEN.loc[ALT_LAB[k], nm] for k in ALTS]) / k_; lo = np.array([_ic(CEN, ALT_LAB[k], nm)[0] for k in ALTS]) / k_; hi = np.array([_ic(CEN, ALT_LAB[k], nm)[1] for k in ALTS]) / k_
    ax.bar(xs, vals, .6, color=[C3] * 4 + [C1]); off = -.08 if nm.startswith('muertes') else 0
    _md = nm.startswith('muertes'); _MD = np.array([CEN.loc[ALT_LAB[k], nm + '_PSA_mediana'] for k in ALTS]) if _md else vals
    if _md: ax.plot(xs + off, _MD, 'kD', ms=6, zorder=5, label='mediana PSA (original)')
    ax.errorbar(xs + off, _MD, yerr=[np.maximum(_MD - lo, 0), np.maximum(hi - _MD, 0)], fmt='none', ecolor='k', capsize=4, lw=1, label='IC95% PSA MS2 (original)')
    if nm.startswith('muertes'):
        rl = np.array([_ic(REC, ALT_LAB[k], nm)[0] for k in ALTS]); rh = np.array([_ic(REC, ALT_LAB[k], nm)[1] for k in ALTS])
        _RM = np.array([REC.loc[ALT_LAB[k], nm + '_PSA_mediana'] for k in ALTS]); ax.plot(xs + .08, _RM, 'D', color=C2, ms=6, zorder=5, label='mediana PSA (recalibrado)')
        ax.errorbar(xs + .08, _RM, yerr=[np.maximum(_RM - rl, 0), np.maximum(rh - _RM, 0)], fmt='none', ecolor=C2, capsize=4, lw=1.4, label='IC95% PSA recalibrado (mortalidad triangular 2,8-4-8%, bdd Beta)'); ax.legend(fontsize=7.5, loc='lower left', bbox_to_anchor=(0.2, 0.0)); ax.text(0.995, 0.03, 'barra = punto\n(bdd = 0, extremo\ninferior del PSA)', transform=ax.transAxes, ha='right', va='bottom', fontsize=7.5, color='#444444')
    for i, (x, v) in enumerate(zip(xs, vals)):
        if nm.startswith('muertes'): ax.annotate(f'punto {es(v, dd)}\nmed. {es(_MD[i], dd)}', (x + .33, 0.0), xytext=(0, 4), textcoords='offset points', ha='left', va='bottom', fontsize=7.5)   # IC en el CSV y en los bigotes (original negro, recalibrado naranja)
        else: ax.annotate(f'{es(v, dd)}\n[{es(lo[i], dd)}; {es(hi[i], dd)}]', (x + .33, v), ha='left', va='center', fontsize=8)
    ax.set_xticks(xs); ax.set_xticklabels([ALT_LAB[k] for k in ALTS], fontsize=9); ax.axhline(0, color='k', lw=.8); ax.yaxis.set_major_formatter(fmt(0 if dd == 0 else (1 if dd == 2 else dd))); ax.set_title(ttl, fontsize=9, pad=6); ax.margins(x=.15, y=.2)
    _y0, _y1 = ax.get_ylim(); ax.set_ylim(_y0, max(_y1, 0.14 * (_y1 - _y0)) if _y1 <= 1e-9 else _y1)
    if _y1 <= 1e-9: ax.set_ylim(_y0, 0.12 * (0 - _y0))
fig.suptitle(_tw.fill('Referencia = TRATAR A TODOS (premisa de practica actual: todos hospitalizados con antibiotico, 0 falsos negativos; cota superior de hospitalizacion), especificidades combinadas (MS2), adopcion media. ' + LEG + ' Entre corchetes y bigotes: IC 95% del PSA de MS2 (cruza 0 = signo no establecido); en naranja el PSA recalibrado de mortalidad. Falso negativo = infeccion bacteriana invasiva clasificada como bajo riesgo en la primera consulta.', 230), x=.01, y=.995, ha='left', va='top', fontsize=9)
fig.tight_layout(rect=(0, 0, 1, .92)); fig.savefig(os.path.join(OUT, 'fig_consecuencias_3anios.png'), dpi=120); plt.close(fig)
# ---- sensibilidad: AAP+PCT y AAP+PCR segun juego de especificidad (mortalidad original, 3 anios, media)
SN = RB[(RB.adopcion == 'media') & (RB.horizonte_anios == 3) & RB.escenario_mortalidad.str.startswith('MS2') & RB.alternativa.isin(['AAP+PCT', 'AAP+PCR'])]
fig, axs = plt.subplots(2, 2, figsize=(16, 9)); axs = axs.ravel(); SPL = list(SPEC); xs = np.arange(len(SPL)); wd = .38
for ax, (nm, ttl, k_, dd) in zip(axs, [('costo_cop_TratarATodos_menos_alternativa', f'COSTO: Tratar a todos - alternativa (millones de COP; {ACUM})\npositivo = la alternativa GASTA MENOS', 1e6, 0), ('falsos_negativos_TratarATodos_menos_alternativa', f'FALSOS NEGATIVOS: Tratar a todos - alternativa ({ACUM})\nnegativo = la alternativa DEJA PASAR MAS', 1, 2),
        ('hospitalizaciones_TratarATodos_menos_alternativa', f'HOSPITALIZACIONES: Tratar a todos - alternativa ({ACUM})\npositivo = la alternativa HOSPITALIZA MENOS', 1, 0), ('muertes_tardio_TratarATodos_menos_alternativa', f'MUERTES POR TRATAMIENTO TARDIO: Tratar a todos - alternativa ({ACUM})\nnegativo = la alternativa tiene MAS muertes', 1, 3)]):
    for j, (alt, c) in enumerate((('AAP+PCT', C1), ('AAP+PCR', C3))):
        v = np.array([SN[(SN.especificidad == sp) & (SN.alternativa == alt)][nm].iloc[0] for sp in SPL]) / k_
        ax.bar(xs + (j - .5) * wd, v, wd, color=c, label=alt)
        for x, vv in zip(xs + (j - .5) * wd, v): ax.annotate(es(vv, dd), (x, vv), xytext=(0, 4 if vv >= 0 else -4), textcoords='offset points', ha='center', va='bottom' if vv >= 0 else 'top', fontsize=9)
    ax.set_xticks(xs); ax.set_xticklabels(['combinadas (MS2)', 'REVISE II 29-60 d', 'cohortes individuales'], fontsize=9); ax.axhline(0, color='k', lw=.8); ax.yaxis.set_major_formatter(fmt(0 if dd == 0 else (1 if dd == 2 else dd))); ax.set_title(ttl, fontsize=9, pad=6); ax.margins(y=.25)
axs[0].legend(fontsize=9)
fig.suptitle('Sensibilidad a la especificidad (3 anios, adopcion media, referencia = Tratar a todos). Cada barra = Tratar a todos - alternativa; costo y hospitalizaciones positivos = la alternativa gasta / hospitaliza menos; falsos negativos y muertes negativos = la alternativa deja pasar mas / tiene mas muertes.', x=.01, ha='left', fontsize=10, wrap=True)
fig.tight_layout(rect=(0, 0, 1, .93)); fig.savefig(os.path.join(OUT, 'fig_consecuencias_sensibilidad_especificidad.png'), dpi=120); plt.close(fig)
# ---- serie anual: Tratar a todos - alternativa por anio (adopcion media, combinadas)
AN = []
for alt in ALTS:
    r = bia(tab0, pure(TA), ADOPT, new_k=alt)
    for u in range(NY): AN.append(dict(alternativa=ALT_LAB[alt], anio=2027 + u, costo_cop_TratarATodos_menos_alternativa=r['cur_cost'][u] - r['new_cost'][u], falsos_negativos_TratarATodos_menos_alternativa=r['abs_missed_actual'][u] - r['abs_missed_nuevo'][u],
                                       hospitalizaciones_TratarATodos_menos_alternativa=r['abs_hosp_actual'][u] - r['abs_hosp_nuevo'][u], muertes_tardio_TratarATodos_menos_alternativa=r['mt_actual'][u] - r['mt_nuevo'][u]))
AN = pd.DataFrame(AN); AN.to_csv(os.path.join(OUT, 'bia_impacto_anual_TratarATodos_menos_alternativa.csv'), index=False)
fig, axs = plt.subplots(2, 2, figsize=(16, 9), sharex=True)
for ax, (nm, ttl, k_, dd) in zip(axs.ravel(), [('costo_cop_TratarATodos_menos_alternativa', 'COSTO anual: Tratar a todos - alternativa (millones de COP por 1000)\npositivo = la alternativa GASTA MENOS (el costo de secuelas se arrastra entre cohortes)', 1e6, 0), ('falsos_negativos_TratarATodos_menos_alternativa', 'FALSOS NEGATIVOS: Tratar a todos - alternativa (por 1000, cohorte del anio)\nnegativo = la alternativa DEJA PASAR MAS', 1, 2),
        ('hospitalizaciones_TratarATodos_menos_alternativa', 'HOSPITALIZACIONES: Tratar a todos - alternativa (por 1000, cohorte del anio)\npositivo = la alternativa HOSPITALIZA MENOS', 1, 0), ('muertes_tardio_TratarATodos_menos_alternativa', 'MUERTES POR TRATAMIENTO TARDIO: Tratar a todos - alternativa (por 1000, cohorte del anio)\nnegativo = la alternativa tiene MAS muertes', 1, 3)]):
    for alt in ALTS:
        d = AN[AN.alternativa == ALT_LAB[alt]]; ax.plot(d.anio, d[nm] / k_, marker='o', color={PCT: C1, RO: C2, 'Step-by-Step': '#7b3f98', 'PECARN': '#8c6d1f', PCR: '#2a9d4a'}[alt], ls='-' if alt in (PCT, RO) else '--', lw=2.6 if alt in (PCT, RO) else 1.4, label=ALT_LAB[alt])
    ax.axhline(0, color='k', lw=.8); ax.yaxis.set_major_formatter(fmt(dd if dd != 2 else 1)); ax.set_xticks(range(2027, 2032)); ax.set_title(ttl, fontsize=10)
axs[0, 0].legend(fontsize=9, loc='upper left'); axs[0, 0].set_ylim(top=axs[0, 0].get_ylim()[1] * 1.3)
fig.suptitle(_tw.fill(f'Impacto ANUAL por anio (cohorte de 1000 lactantes con fiebre sin foco), adopcion {args.adoption}, combinadas. Referencia = Tratar a todos. ' + LEG, 200), x=.01, y=.995, va='top', ha='left', fontsize=10)
fig.tight_layout(rect=(0, 0, 1, .92)); fig.savefig(os.path.join(OUT, 'fig_impacto_anual.png'), dpi=120); plt.close(fig)
# ---- barrido de precio PCT (Tratar a todos - AAP+PCT, 3 anios, adopcion media)
PR = np.linspace(20, 400, 24); PV = []
for usdp in PR:
    r = cum(bia(tab_from_run({'c_pct': usdp * TRM}), pure(TA), ADOPT), 3); PV.append((usdp, -r['cost'] / 1e6, -r['missed'], -r['hosp']))
_mt_p = vec(bia(tab0, pure(TA), ADOPT), 3)['mt']
be_t = brentq(lambda p: cum(bia(tab_from_run({'c_pct': p}), pure(TA), ADOPT), 3)['cost'], 50000, 5e6) / TRM
PV = np.array(PV); fig, ax = plt.subplots(figsize=(16, 9))
ax.plot(PV[:, 0], PV[:, 1], color=C1, lw=2.5); ax.axhline(0, color='k', lw=.8); ax.axvline(97.03, color=C2, ls='--'); ax.axvline(46.7, color=C3, ls=':'); ax.axvline(be_t, color='k', ls='-.')
ax.text(97.03 + 3, 40, 'USD 97,03: umbral de empate de MS2\n(no es un rango de incertidumbre)', color=C2, fontsize=10, rotation=90, va='bottom', ha='left')
ax.text(46.7 - 3, 40, 'caso base USD 46,7 (COP 162.000)', color=C3, fontsize=10, rotation=90, va='bottom', ha='right')
ax.text(be_t - 4, 40, f'precio de empate frente a Tratar a todos: USD {es(be_t, 0)}', ha='right', rotation=90, va='bottom', fontsize=10)
ax.text(0.89, 0.97, f'Con cualquier precio el resultado en consecuencias es el mismo (no dependen del precio):\nfalsos negativos {es(PV[0, 2], 2)} por 1000 (AAP+PCT deja pasar mas),\nhospitalizaciones +{es(PV[0, 3], 0)} por 1000 (AAP+PCT hospitaliza menos),\nmuertes por tratamiento tardio {es(_mt_p, 3)} por 1000 (punto, bdd = 0; mediana PSA -0,131).', transform=ax.transAxes, ha='right', va='top', fontsize=10, bbox=dict(fc='w', ec='#999999'))
ax.yaxis.set_major_formatter(fmt(0)); ax.xaxis.set_major_formatter(fmt(0)); ax.set_xlabel('Precio de la prueba de PCT (USD)'); ax.set_ylabel('COSTO: Tratar a todos - AAP+PCT (millones de COP; acumulado 3 anios, cohortes anuales de 1000;\npositivo = AAP+PCT gasta menos que Tratar a todos)')
fig.suptitle(_tw.fill('Barrido del precio de PCT, referencia = Tratar a todos, adopcion media, combinadas. Costo y consecuencias siempre juntos: un menor gasto no es ahorro neto porque AAP+PCT deja pasar mas infecciones.', 170), x=.01, ha='left', fontsize=11)
fig.tight_layout(rect=(0, 0, 1, .94)); fig.savefig(os.path.join(OUT, 'fig_precio_pct.png'), dpi=120); plt.close(fig)
# ---- nacional (SUPUESTO): Tratar a todos - alternativa x N bajo/base/alto
if DO_NAT:
    NT = []
    for alt in ALTS:
        for an, av, Hs in ADSETS:
            for H in Hs:
                m = vec(bia(tab0, pure(TA), np.array(av), new_k=alt), H); row = dict(alternativa=ALT_LAB[alt], adopcion=an, horizonte_anios=H, etiqueta=NATTAG)
                for k in ('bajo', 'base', 'alto'):
                    s_ = POP[k][0] / 1000.0; row[f'N_{k}_por_anio'] = POP[k][0]; row[f'costo_cop_millones_TratarATodos_menos_alternativa_{k}'] = m['cost'] * s_ / 1e6; row[f'falsos_negativos_TratarATodos_menos_alternativa_{k}'] = m['fn'] * s_
                    row[f'hospitalizaciones_TratarATodos_menos_alternativa_{k}'] = m['hosp'] * s_; row[f'muertes_tardio_TratarATodos_menos_alternativa_{k}'] = m['mt'] * s_
                NT.append(row)
    pd.DataFrame(NT).to_csv(os.path.join(OUT, 'bia_nacional_TratarATodos_menos_alternativa_SUPUESTO.csv'), index=False)
# ------------------------------ umbrales, mortalidad recalibrada, AVP (BIA_umbrales_protocolo.md) ------------------------------
import ms4_umbrales as U
UMB = U.main(dict(OUT=OUT, TRM=TRM, es=es, fmt=fmt, plt=plt, draws=draws, DRAWTABS=DRAWTABS, ci=ci, COLS=COLS, POP=POP, NATTAG=NATTAG, bia=bia, BASE_FOR=None, ADOPT=ADOPT))
# analisis de umbrales con mezclas TA + Rochester (f*, h*, simplex) y el barrido previo de Se de Rochester como comparador: SECUNDARIOS (premisa previa); se apartan en una subcarpeta
import shutil
SEC = os.path.join(OUT, 'secundario_mezclas'); os.makedirs(SEC, exist_ok=True)
for f_ in ('umbral_f_star.csv', 'umbral_mezclas_ABC.csv', 'umbral_simplex.csv', 'fig_umbral_f_star.png', 'fig_simplex.png', 'fig_Se_Rochester.png'):
    if os.path.exists(os.path.join(OUT, f_)): shutil.move(os.path.join(OUT, f_), os.path.join(SEC, f_))
# Se/Sp de Rochester COMO ALTERNATIVA (Tratar a todos - Rochester), adopcion plena, anio indice, por 1000
SE_G = sorted(set(list(np.round(np.arange(0.72, 0.9401, 0.01), 3)) + [0.727, 0.816, 0.941])); SP_G = [0.424, 0.445, 0.466, 0.559, 0.598]; SR = []
for mn, mp in MORTS.items():
    for se_r in SE_G:
        for sp_r in SP_G:
            r = bia(tab_from_run(p=mp, acc={RO: (se_r, sp_r)}), pure(TA), np.array(ADOPTS['plena']), new_k=RO); v = vec(r, 1)
            SR.append(dict(escenario_mortalidad=mn, Se_Rochester=se_r, Sp_Rochester=sp_r, costo_cop_TratarATodos_menos_Rochester=v['cost'], falsos_negativos_TratarATodos_menos_Rochester=v['fn'], hospitalizaciones_TratarATodos_menos_Rochester=v['hosp'], muertes_tardio_TratarATodos_menos_Rochester=v['mt']))
SR = pd.DataFrame(SR); SR.to_csv(os.path.join(OUT, 'bia_Se_Sp_Rochester_alternativa.csv'), index=False)
pct_ref = {mn: vec(bia(tab_from_run(p=mp), pure(TA), np.array(ADOPTS['plena']), new_k=PCT), 1) for mn, mp in MORTS.items()}; MN0, MN1 = list(MORTS)
fig, axs = plt.subplots(1, 3, figsize=(16, 9)); g0 = SR[(SR.Sp_Rochester == 0.445)]
for j, (nm, ttl, k_, dd) in enumerate([('falsos_negativos_TratarATodos_menos_Rochester', 'FALSOS NEGATIVOS: Tratar a todos - Rochester (por 1000)\nnegativo = Rochester deja pasar mas', 1, 2), ('muertes_tardio_TratarATodos_menos_Rochester', 'MUERTES POR TRATAMIENTO TARDIO: Tratar a todos - Rochester (por 1000)\nnegativo = Rochester tiene mas muertes', 1, 3)]):
    ax = axs[j]; key = {0: 'fn', 1: 'mt'}[j]
    for mn, ls, lb in ((MN0, '-', 'mortalidad original 7,08%'), (MN1, '--', 'recalibrada 4%')):
        h = g0[g0.escenario_mortalidad == mn]; ax.plot(h.Se_Rochester, h[nm] / k_, color=C1, ls=ls, label=(f'Rochester, {lb}' if nm.startswith('muertes') else 'Rochester')); ax.axhline(pct_ref[mn][key] / k_, color=C2, ls=ls, lw=1, label=(f'AAP+PCT, {lb}' if nm.startswith('muertes') else 'AAP+PCT'))
        if j == 0: break
    ax.axvline(0.905, color=C3, ls=':'); ax.text(0.903, ax.get_ylim()[0] + 0.02 * (ax.get_ylim()[1] - ax.get_ylim()[0]), 'Se de AAP+PCT 0,905', rotation=90, ha='right', va='bottom', fontsize=8, color=C3)
    ax.axvspan(0.722, 0.884, color='#dddddd', alpha=.5, lw=0); ax.axhline(0, color='k', lw=.8); ax.set_title(ttl, fontsize=10); ax.set_xlabel('Sensibilidad de Rochester (Sp fija 0,445)'); ax.xaxis.set_major_formatter(fmt(2)); ax.yaxis.set_major_formatter(fmt(dd)); ax.legend(fontsize=8, loc='upper left')
ax = axs[2]; g1 = SR[(SR.escenario_mortalidad == MN0) & (SR.Se_Rochester.isin([0.727, 0.816, 0.941]))]
for se_r, c in zip((0.727, 0.816, 0.941), (C1, C3, '#7b3f98')):
    h = g1[g1.Se_Rochester == se_r]; ax.plot(h.Sp_Rochester, h.costo_cop_TratarATodos_menos_Rochester / 1e6, marker='o', color=c, label=f'Rochester Se {es(se_r, 3)}')
ax.axhline(pct_ref[MN0]['cost'] / 1e6, color=C2, ls='--', lw=1.5, label='AAP+PCT'); ax.set_xlabel('Especificidad de Rochester (Gomez 2016: 0,445; IC 0,424-0,466)'); ax.set_title('COSTO: Tratar a todos - Rochester (millones de COP por 1000;\npositivo = Rochester gasta menos)', fontsize=10); ax.xaxis.set_major_formatter(fmt(3)); ax.yaxis.set_major_formatter(fmt(0)); ax.legend(fontsize=8, loc='upper left')
fig.suptitle(_tw.fill('Rochester como ALTERNATIVA frente a Tratar a todos (adopcion plena, anio indice). La Se de 0,816 es de UNA cohorte (Gomez 2016, IC 0,722-0,884; banda gris) y es pesimista; con Se de Rochester >= 0,905 Rochester deja pasar menos que AAP+PCT. Costo y hospitalizaciones positivos = la alternativa gasta / hospitaliza menos; falsos negativos y muertes negativos = deja pasar mas / mas muertes.', 190), x=.01, ha='left', fontsize=10)
fig.tight_layout(rect=(0, 0, 1, .91)); fig.savefig(os.path.join(OUT, 'fig_Se_Sp_Rochester_alternativa.png'), dpi=120); plt.close(fig)

# ------------------------------ consola ------------------------------
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 40)
v = sc[(sc.horizonte == '3') & (sc.especificidad == 'combinadas (MS2)')][['comparador', 'calibracion', 'dcost_usd', 'dmissed', 'dhosp', 'ddeaths']].copy(); v['calibracion'] = v.calibracion.str[:34]
print('\nAcumulado a 3 anios por cohorte anual de 1000 (especificidades combinadas):'); print(v.round(2).to_string(index=False))
v = sc[(sc.horizonte == '3') & (sc.comparador == 'PCR->PCT')][['especificidad', 'dcost_usd', 'dmissed', 'dhosp']]; print('\nPCR->PCT a 3 anios segun especificidad:'); print(v.round(2).to_string(index=False))
print(f'\nSalidas: {OUT}   poblacion: {POPSRC}')

# ---- postproceso de etiquetas en TODOS los CSV de salida (incluye umbral_*, secundario_mezclas/ y ref_Rochester/)
import glob as _gl
for _f in _gl.glob(os.path.join(OUT, '**', '*.csv'), recursive=True):
    _t = open(_f, encoding='utf-8').read(); _t2 = _t.replace('AAP con ', 'AAP+')
    if os.path.basename(_f) == 'bia_TratarATodos_menos_alternativa.csv' and os.path.dirname(_f) == os.path.normpath(OUT):
        _t2 = _t2.replace('MS2 original (mort 7,08%, bdd 0)', 'MS2 original (punto: mort 7,08%, bdd 0; IC: PSA MS2 con bdd U(0;0,10))').replace('recalibrada BIA (mort 4%, bdd 0)', 'recalibrada BIA (punto: mort 4%, bdd 0; IC: PSA mortalidad triangular 2,8-4-8%, bdd Beta)')
    if _t2 != _t: open(_f, 'w', encoding='utf-8').write(_t2)
