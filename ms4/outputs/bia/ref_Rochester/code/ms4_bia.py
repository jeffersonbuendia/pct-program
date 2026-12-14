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
LAB_ACT = 'Actual->PCT (residual PCR, ILUSTRATIVO)'; LAB_RO = 'Actual->PCT (residual Rochester, sensibilidad, ILUSTRATIVO)'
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
    R.append((LAB_RO, RO, 0.0, 'residual puro Rochester', mix(RO, 0.0)))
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
                p_dcost_negativo_CONDICIONAL_a_especificidades_combinadas_y_mezcla_fija=(c < 0).mean()))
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
CUR_T = {'Rochester->PCT (central: Rochester puro)': mix(RO, 0.0), 'Actual->PCT (h=850 ILUSTRATIVO, residual PCR)': mix(PCR, fbase), 'PCR->PCT': mix(PCR, 0.0)}
CUR_NM = {'Rochester->PCT (central: Rochester puro)': 'Rochester puro (central)', 'Actual->PCT (h=850 ILUSTRATIVO, residual PCR)': 'mezcla con residual PCR h=850 (ILUSTRATIVA; NO es Rochester)', 'PCR->PCT': 'residual PCR puro (NO es Rochester)'}
CUR_FILE = {'Rochester->PCT (central: Rochester puro)': 'rochester', 'Actual->PCT (h=850 ILUSTRATIVO, residual PCR)': 'actual', 'PCR->PCT': 'pcr'}
se1, sp1 = M.pooled[PCT]; se2, sp2 = M.pooled[PCR]
TOR = [('Especificidad AAP+PCT (0,388-0,706)', 0.388, 0.706, lambda v: dict(acc={PCT: (se1, v)})), ('Especificidad AAP+PCR (0,305-0,576)', 0.305, 0.576, lambda v: dict(acc={PCR: (se2, v)})),
       ('Sensibilidad AAP+PCT (0,848-0,942)', 0.848, 0.942, lambda v: dict(acc={PCT: (v, sp1)})), ('Sensibilidad AAP+PCR (0,915-0,983)', 0.915, 0.983, lambda v: dict(acc={PCR: (v, sp2)})),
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
    ax.set_xlabel('\n'.join(textwrap.wrap('Impacto presupuestal ACUMULADO a 3 anios por cohorte anual de 1000 lactantes elegibles, referencia - AAP+PCT (millones de COP de 2026; positivo = AAP+PCT REDUCE el costo frente a la referencia; NO es ahorro neto: ver falsos negativos y muertes por tratamiento tardio en el titulo)', 120)))
    _sel = {'PCR->PCT': ('PCR->PCT', 'residual puro (h = h_R)'), 'Rochester->PCT (central: Rochester puro)': (LAB_RO, 'residual puro Rochester')}.get(cname, (LAB_ACT, 'h=850 (ilustrativo)'))
    bm = sc[(sc.horizonte.astype(str) == '3') & (sc.especificidad == 'combinadas (MS2)') & (sc.adopcion == args.adoption) & (sc.comparador == _sel[0]) & (sc.calibracion == _sel[1])].iloc[0]
    ax.set_title('\n'.join(textwrap.wrap(f'Analisis univariado: referencia = {CUR_NM[cname]}, menos AAP+PCT; adopcion {args.adoption}, acumulado a 3 anios. Caso base: referencia - AAP+PCT = {es(b,1)} millones de COP, {es(-bm.dmissed,2)} falsos negativos, {es(-bm.ddeaths,3)} muertes por tratamiento tardio y {es(-bm.dhosp,0)} hospitalizaciones por 1000 lactantes con fiebre sin foco (positivo = AAP+PCT reduce; azul = valor bajo, naranja = valor alto; rayado = umbral)', 115)), loc='left', fontsize=11)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, 'fig_tornado_' + CUR_FILE[cname] + '.png'), dpi=120); plt.close(fig)
sc['horizonte'] = sc.horizonte.astype(str)
# consecuencias a 3 anios: Rochester = comparador CENTRAL (3 juegos de especificidad, IC95% del PSA de MS2 con especificidades combinadas); PCR, Step-by-Step, PECARN y Tratar a todos = sensibilidad
def pure(k): v = np.zeros(len(S)); v[ix[k]] = 1.0; return v
# ------------------------------ BASE ROCHESTER: Rochester - alternativa (motor generalizado) ------------------------------
# Rochester (practica actual, SUPUESTO de opinion de experto) = referencia pura; cada alternativa es la estrategia 'nueva' (adopcion del protocolo o plena).
# Todas las diferencias de esta tabla = Rochester - alternativa (positivo = la alternativa reduce), calculadas como diferencia de columnas ABSOLUTAS del motor
# (no como la tabla AAP+PCT-comparador con el signo invertido).
ALTS = [PCT, PCR, 'PECARN', 'Step-by-Step', TA]; ALT_LAB = {PCT: 'AAP+PCT', PCR: 'AAP+PCR', 'PECARN': 'PECARN', 'Step-by-Step': 'Step-by-Step', TA: 'Tratar a todos'}
MORTS = {'MS2 original (mort 7,08%, bdd 0)': {}, 'recalibrada BIA (mort 4%, bdd 0)': {'mort': 0.04, 'bact_delay_death': 0.0}}
def pure(k): v = np.zeros(len(S)); v[ix[k]] = 1.0; return v
def ro_row(tab, adopt, H, alt):
    r = bia(tab, pure(RO), adopt, new_k=alt); z = lambda k: r[k][:H].sum()
    return dict(costo_cop_Rochester=z('cur_cost'), costo_cop_escenario_con_alternativa=z('new_cost'), costo_cop_Rochester_menos_alternativa=z('cur_cost') - z('new_cost'),
                falsos_negativos_Rochester=z('abs_missed_actual'), falsos_negativos_escenario_con_alternativa=z('abs_missed_nuevo'), falsos_negativos_Rochester_menos_alternativa=z('abs_missed_actual') - z('abs_missed_nuevo'),
                hospitalizaciones_Rochester=z('abs_hosp_actual'), hospitalizaciones_escenario_con_alternativa=z('abs_hosp_nuevo'), hospitalizaciones_Rochester_menos_alternativa=z('abs_hosp_actual') - z('abs_hosp_nuevo'),
                muertes_tardio_Rochester=z('mt_actual'), muertes_tardio_escenario_con_alternativa=z('mt_nuevo'), muertes_tardio_Rochester_menos_alternativa=z('mt_actual') - z('mt_nuevo'))
RB = []
for mn, mp in MORTS.items():
    for spec, acc in SPEC.items():
        tabm = tab_from_run(p=mp, acc=acc)
        for alt in ALTS:
            if spec != 'combinadas (MS2)' and alt not in (PCT, PCR): continue      # las otras especificidades solo cambian AAP+PCT y AAP+PCR
            for esc, ad, H in (('adopcion del protocolo (media), 1 anio', ADOPT, 1), ('adopcion del protocolo (media), 3 anios acumulado', ADOPT, 3), ('adopcion del protocolo (media), 5 anios acumulado', ADOPT, 5),
                               ('adopcion plena, anio indice (sin rampa)', np.array(ADOPTS['plena']), 1)):
                RB.append(dict(especificidad=spec, escenario_mortalidad=mn, rol='CENTRAL' if (spec == 'combinadas (MS2)' and mn.startswith('MS2')) else 'sensibilidad', alternativa=ALT_LAB[alt], escenario=esc, **ro_row(tabm, ad, H, alt)))
RB = pd.DataFrame(RB)
psa_ic = {alt: [bia(t, pure(RO), ADOPT, new_k=alt) for t in DRAWTABS] for alt in ALTS}
def ic_of(alt, a_, b_):
    x = np.array([p_[a_][:3].sum() - p_[b_][:3].sum() for p_ in psa_ic[alt]]); return np.percentile(x, 2.5), np.percentile(x, 97.5)
CI = {}
for alt in ALTS:
    CI[alt] = dict(cost=ic_of(alt, 'cur_cost', 'new_cost'), fn=ic_of(alt, 'abs_missed_actual', 'abs_missed_nuevo'), hosp=ic_of(alt, 'abs_hosp_actual', 'abs_hosp_nuevo'), mt=ic_of(alt, 'mt_actual', 'mt_nuevo'))
for key, nm in (('cost', 'costo_cop_Rochester_menos_alternativa'), ('fn', 'falsos_negativos_Rochester_menos_alternativa'), ('hosp', 'hospitalizaciones_Rochester_menos_alternativa'), ('mt', 'muertes_tardio_Rochester_menos_alternativa')):
    for q, j in (('p2_5', 0), ('p97_5', 1)):
        RB[f'IC95_PSA_{nm}_{q}'] = [CI[[k for k in ALTS if ALT_LAB[k] == r.alternativa][0]][key][j] if (r.especificidad == 'combinadas (MS2)' and r.escenario_mortalidad.startswith('MS2') and r.escenario.startswith('adopcion del protocolo (media), 3')) else np.nan for r in RB.itertuples()]
# PSA recalibrado (mortalidad triangular 2,8-4-8%, bdd ~ Beta media 0,5%; flujo aparte semilla 20261209, igual que ms4_umbrales) y medianas PSA
from scipy.stats import beta as _Beta
_m = 0.005; _a = brentq(lambda a: _Beta.ppf(0.975, a, a * (1 - _m) / _m) - 0.02, 0.2, 20); _b = _a * (1 - _m) / _m
_rng = np.random.default_rng(20261209); _mort = _rng.triangular(0.028, 0.04, 0.08, len(draws)); _bdd = _rng.beta(_a, _b, len(draws))
_keys = ['prev', 'pmen', 'mort', 'seq', 'RRd', 'bact_delay_death', 'c_pct', 'fp_days', 'bact_days', 'men_los', 'men_icu', 'u_hosp', 'u_menrec', 'u_deaf', 'u_mild', 'u_sev', 'seq_cost_mult']
RECTABS = []
for i in range(len(draws)):
    r_ = draws.iloc[i]; p_ = {k: r_[k] for k in _keys}; p_['mort'] = _mort[i]; p_['bact_delay_death'] = _bdd[i]
    RECTABS.append(M.run_bia({**M.P, **p_}, {s_: (r_[f'se|{s_}'], r_[f'sp|{s_}']) for s_ in S}).loc[S, COLS].values.astype(float))
psa_rec = {alt: [bia(t, pure(RO), ADOPT, new_k=alt) for t in RECTABS] for alt in ALTS}
def mt_draws(P_, alt): return np.array([p_['mt_actual'][:3].sum() - p_['mt_nuevo'][:3].sum() for p_ in P_[alt]])
CENT = lambda r: (r.especificidad == 'combinadas (MS2)' and r.escenario_mortalidad.startswith('MS2') and r.escenario.startswith('adopcion del protocolo (media), 3'))
def _col(fn): return [fn([k for k in ALTS if ALT_LAB[k] == r.alternativa][0]) if CENT(r) else np.nan for r in RB.itertuples()]
RB['muertes_tardio_Rochester_menos_alternativa_PSA_mediana'] = _col(lambda k: np.median(mt_draws(psa_ic, k)))
RB['IC95_PSA_recalibrado_muertes_tardio_Rochester_menos_alternativa_p2_5'] = _col(lambda k: np.percentile(mt_draws(psa_rec, k), 2.5))
RB['IC95_PSA_recalibrado_muertes_tardio_Rochester_menos_alternativa_p97_5'] = _col(lambda k: np.percentile(mt_draws(psa_rec, k), 97.5))
RB['muertes_tardio_Rochester_menos_alternativa_PSA_recalibrado_mediana'] = _col(lambda k: np.median(mt_draws(psa_rec, k)))
RB['P_Rochester_menos_alternativa_costo_positivo_PSA'] = _col(lambda k: np.mean([p_['cur_cost'][:3].sum() - p_['new_cost'][:3].sum() > 0 for p_ in psa_ic[k]]))
RB.to_csv(os.path.join(OUT, 'bia_Rochester_menos_alternativa.csv'), index=False)
# prueba de identidad con el motor generalizado: (Rochester - alt) calculado con alt como 'nueva' y Rochester como referencia es igual a -(alt - Rochester) calculado con Rochester como 'nueva' y alt como referencia
IDT = []
for spec, acc in SPEC.items():
    tabm = tab_from_run(acc=acc)
    for alt in ALTS:
        for an, ad in (('media', ADOPT), ('plena', np.array(ADOPTS['plena']))):
            r1 = bia(tabm, pure(RO), ad, new_k=alt); r2 = bia(tabm, pure(alt), ad, new_k=RO)    # r1 = alt - Rochester ; r2 = Rochester - alt (desde la referencia alt)
            e = {k: abs(r1[k][:3].sum() + r2[k][:3].sum()) for k in ('cost', 'missed', 'hosp', 'deaths')}
            e['mt'] = abs((r1['mt_nuevo'] - r1['mt_actual'])[:3].sum() + (r2['mt_nuevo'] - r2['mt_actual'])[:3].sum())
            IDT.append(dict(especificidad=spec, alternativa=ALT_LAB[alt], adopcion=an, **{f'error_abs_{k}': v for k, v in e.items()}))
pd.DataFrame(IDT).to_csv(os.path.join(OUT, 'bia_prueba_identidad.csv'), index=False)
C = RB[(RB.rol == 'CENTRAL') & RB.escenario.str.contains('media\\), 3')].set_index('alternativa')
fig, axs = plt.subplots(2, 2, figsize=(16, 9)); axs = axs.ravel(); xs = np.arange(len(ALTS)) * 1.7; ACUM = 'acumulado a 3 anios; cohortes anuales de 1000'
RECI = {k: (np.percentile(mt_draws(psa_rec, k), 2.5), np.percentile(mt_draws(psa_rec, k), 97.5)) for k in ALTS}
for ax, (key, col, ttl, k_, dd) in zip(axs, [('cost', 'costo_cop_Rochester_menos_alternativa', f'COSTO: Rochester - alternativa (millones de COP; {ACUM})\npositivo = la alternativa REDUCE el costo frente a Rochester', 1e6, 1),
        ('fn', 'falsos_negativos_Rochester_menos_alternativa', f'FALSOS NEGATIVOS: Rochester - alternativa ({ACUM})\npositivo = la alternativa REDUCE los falsos negativos frente a Rochester', 1, 2),
        ('hosp', 'hospitalizaciones_Rochester_menos_alternativa', f'HOSPITALIZACIONES: Rochester - alternativa ({ACUM})\npositivo = la alternativa REDUCE las hospitalizaciones frente a Rochester', 1, 1),
        ('mt', 'muertes_tardio_Rochester_menos_alternativa', f'MUERTES POR TRATAMIENTO TARDIO: Rochester - alternativa ({ACUM})\npositivo = la alternativa REDUCE las muertes frente a Rochester', 1, 3)]):
    vals = np.array([C.loc[ALT_LAB[k], col] for k in ALTS]) / k_
    ax.bar(xs, vals, .6, color=[C1] + [C3] * 4)
    lo = np.array([CI[k][key][0] for k in ALTS]); hi = np.array([CI[k][key][1] for k in ALTS])   # IC95% PSA (MS2) de Rochester - alternativa
    off = -.08 if key == 'mt' else 0
    ax.errorbar(xs + off, vals, yerr=[vals - lo / k_, hi / k_ - vals], fmt='none', ecolor='k', capsize=4, lw=1, label='IC95% PSA MS2 (original)')
    if key == 'mt':
        rl = np.array([RECI[k][0] for k in ALTS]); rh = np.array([RECI[k][1] for k in ALTS])
        ax.errorbar(xs + .08, vals, yerr=[np.maximum(vals - rl, 0), np.maximum(rh - vals, 0)], fmt='none', ecolor=C2, capsize=4, lw=1.4, label='IC95% PSA recalibrado (mort 4%, bdd Beta)')
        ax.legend(fontsize=8, loc='upper left')
    for i, (x, v) in enumerate(zip(xs, vals)):
        txt = f'{es(v, dd)}\n[{es(lo[i] / k_, dd)}; {es(hi[i] / k_, dd)}]'
        ax.annotate(txt, (x + .33, v if key != 'mt' else 0.0), ha='left', va='center', fontsize=8)
    ax.set_xticks(xs); ax.set_xticklabels([ALT_LAB[k] for k in ALTS], fontsize=9); ax.axhline(0, color='k', lw=.8); ax.yaxis.set_major_formatter(fmt(0 if key in ('cost', 'hosp') else dd)); ax.set_title(ttl, fontsize=9, pad=6); ax.margins(x=.15, y=.2)
import textwrap as _tw
fig.suptitle(_tw.fill('Base = Rochester (practica actual, SUPUESTO de opinion de experto), especificidades combinadas (MS2), adopcion media. Cada barra = Rochester - alternativa; entre corchetes y bigotes: IC 95% del PSA de MS2 (cruza 0 = signo no establecido).\n'
             'Falso negativo = infeccion bacteriana invasiva clasificada como bajo riesgo en la primera consulta. Positivo = la alternativa reduce; negativo = la alternativa aumenta. Muertes: el caso base (bdd = 0) cae en el borde inferior del PSA original (bdd ~U(0;0,10), mediana 0,114 para AAP+PCT); en naranja el PSA recalibrado.', 230), x=.01, y=.995, ha='left', va='top', fontsize=9)
fig.tight_layout(rect=(0, 0, 1, .93)); fig.savefig(os.path.join(OUT, 'fig_consecuencias_3anios.png'), dpi=120); plt.close(fig)
# sensibilidad: AAP+PCT y AAP+PCR segun juego de especificidad (combinadas / REVISE II / cohortes individuales), mortalidad MS2 original
SN = RB[(RB.escenario.str.contains('media\\), 3')) & RB.escenario_mortalidad.str.startswith('MS2') & RB.alternativa.isin(['AAP+PCT', 'AAP+PCR'])]
fig, axs = plt.subplots(2, 2, figsize=(16, 9)); axs = axs.ravel(); SPL = list(SPEC); xs = np.arange(len(SPL)); wd = .38
for ax, (col, ttl, k_, dd) in zip(axs, [('costo_cop_Rochester_menos_alternativa', 'COSTO: Rochester - alternativa (millones de COP; acumulado a 3 anios, cohortes anuales de 1000)\npositivo = la alternativa REDUCE el costo', 1e6, 1), ('falsos_negativos_Rochester_menos_alternativa', 'FALSOS NEGATIVOS: Rochester - alternativa (acumulado a 3 anios, cohortes anuales de 1000)\npositivo = la alternativa REDUCE los falsos negativos', 1, 2),
        ('hospitalizaciones_Rochester_menos_alternativa', 'HOSPITALIZACIONES: Rochester - alternativa (acumulado a 3 anios, cohortes anuales de 1000)\npositivo = la alternativa REDUCE las hospitalizaciones', 1, 1), ('muertes_tardio_Rochester_menos_alternativa', 'MUERTES POR TRATAMIENTO TARDIO: Rochester - alternativa (acumulado a 3 anios, cohortes anuales de 1000)\npositivo = la alternativa REDUCE las muertes', 1, 3)]):
    for j, (alt, c) in enumerate((('AAP+PCT', C1), ('AAP+PCR', C3))):
        v = np.array([SN[(SN.especificidad == sp) & (SN.alternativa == alt)][col].iloc[0] for sp in SPL]) / k_
        ax.bar(xs + (j - .5) * wd, v, wd, color=c, label=alt)
        for x, vv in zip(xs + (j - .5) * wd, v): ax.annotate(es(vv, dd), (x, vv), xytext=(0, 4 if vv >= 0 else -4), textcoords='offset points', ha='center', va='bottom' if vv >= 0 else 'top', fontsize=9)
    ax.set_xticks(xs); ax.set_xticklabels(['combinadas (MS2)', 'REVISE II 29-60 d', 'cohortes individuales'], fontsize=9); ax.axhline(0, color='k', lw=.8); ax.yaxis.set_major_formatter(fmt(dd)); ax.set_title(ttl, fontsize=9, pad=6); ax.margins(y=.25)
axs[0].legend(fontsize=9)
fig.suptitle('Sensibilidad a la especificidad (3 anios, adopcion media, base Rochester). Cada barra = Rochester - alternativa; positivo = la alternativa reduce frente a Rochester.', x=.01, ha='left', fontsize=11)
fig.tight_layout(rect=(0, 0, 1, .95)); fig.savefig(os.path.join(OUT, 'fig_consecuencias_sensibilidad_especificidad.png'), dpi=120); plt.close(fig)
# impacto anual por anio: costo, falsos negativos, ingresos y muertes por tratamiento tardio juntos (M4)
fig, axs = plt.subplots(2, 2, figsize=(16, 9), sharex=True); A = pd.DataFrame(ann); A = A[A.especificidad == 'combinadas (MS2)']
series = ((LAB_RO, 'residual puro Rochester', 'k', '-', 'Rochester puro (central)'), ('PCR->PCT', 'residual puro (h = h_R)', C3, '-', 'residual PCR puro (NO es Rochester)'), (LAB_ACT, 'h=700 (ilustrativo)', C1, '--', 'mezcla residual PCR h=700 (ilustr.)'), (LAB_ACT, 'h=850 (ilustrativo)', C1, '-', 'mezcla residual PCR h=850 (ilustr.)'),
          (LAB_ACT, [x for x in A.calibracion.unique() if x.startswith('h=1000')][0], C2, '-', 'mezcla residual PCR h=1000 (cota teorica)'))
for ax, (col, sc_, ttl) in zip(axs.ravel(), (('dcost_cop', 1e6, 'COSTO anual: referencia - AAP+PCT (millones de COP por 1000)\npositivo = AAP+PCT REDUCE el costo'), ('dmissed', 1, 'FALSOS NEGATIVOS: referencia - AAP+PCT por 1000 lactantes con fiebre sin foco\npositivo = AAP+PCT REDUCE los falsos negativos (cohorte del anio)'),
                                              ('dhosp', 1, 'HOSPITALIZACIONES: referencia - AAP+PCT por 1000\npositivo = AAP+PCT REDUCE las hospitalizaciones (cohorte del anio)'), ('ddeaths', 1, 'MUERTES POR TRATAMIENTO TARDIO: referencia - AAP+PCT por 1000\npositivo = AAP+PCT REDUCE las muertes (cohorte del anio)'))):
    for (lab, cal, c, ls, nm) in series:
        d = A[(A.comparador == lab) & (A.calibracion == cal)]; ax.plot(d.anio, -d[col] / sc_, marker='o', color=c, ls=ls, label=nm)
    ax.axhline(0, color='k', lw=.8); ax.yaxis.set_major_formatter(fmt({'dmissed': 2, 'ddeaths': 3}.get(col, 0))); ax.set_xticks(range(2027, 2032)); ax.set_title(ttl, fontsize=11)
axs[0, 0].legend(fontsize=9, loc='upper left'); axs[0, 0].set_ylim(top=axs[0, 0].get_ylim()[1] * 1.45)
fig.suptitle(_tw.fill(f'Impacto ANUAL por anio (cohorte de 1000 lactantes con fiebre sin foco), adopcion {args.adoption}, combinadas. Referencia - AAP+PCT: negra = Rochester puro (central); las demas = mezclas con residual PCR (ILUSTRATIVAS, no Rochester). Costo y consecuencias siempre juntos', 190), x=.01, ha='left', fontsize=11)
fig.tight_layout(rect=(0, 0, 1, .93)); fig.savefig(os.path.join(OUT, 'fig_impacto_anual.png'), dpi=120); plt.close(fig)

# ------------------------------ umbrales, mortalidad recalibrada, AVP (BIA_umbrales_protocolo.md) ------------------------------
import ms4_umbrales as U
UMB = U.main(dict(OUT=OUT, TRM=TRM, es=es, fmt=fmt, plt=plt, draws=draws, DRAWTABS=DRAWTABS, ci=ci, COLS=COLS, POP=POP, NATTAG=NATTAG, bia=bia, BASE_FOR=None, ADOPT=ADOPT))

# ------------------------------ consola ------------------------------
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 40)
v = sc[(sc.horizonte == '3') & (sc.especificidad == 'combinadas (MS2)')][['comparador', 'calibracion', 'dcost_usd', 'dmissed', 'dhosp', 'ddeaths']].copy(); v['calibracion'] = v.calibracion.str[:34]
print('\nAcumulado a 3 anios por cohorte anual de 1000 (especificidades combinadas):'); print(v.round(2).to_string(index=False))
v = sc[(sc.horizonte == '3') & (sc.comparador == 'PCR->PCT')][['especificidad', 'dcost_usd', 'dmissed', 'dhosp']]; print('\nPCR->PCT a 3 anios segun especificidad:'); print(v.round(2).to_string(index=False))
print(f'\nSalidas: {OUT}   poblacion: {POPSRC}')
