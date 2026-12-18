# Construye CSV y DOCX de tablas MS4 desde ms4/outputs/bia/. Ejecutar: python3 build_tablas.py
import os, math, json as _json, re as _re, pandas as pd, numpy as np
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(H, '..', 'outputs', 'bia'); OUT = os.path.join(H, 'tablas_csv')
MS2T2 = '/home/claude/ms/code/ms2_outputs/table2_base_case.csv'; TRM = 3468.37
MIN = '−'
K = TRM * 1e3   # COP -> thousand USD: value_cop / K
FX = 'Costs in thousand 2026 US dollars (COP 3,468.37 per US$).'
USDK = 'thousand 2026 USD'
sys_path_hook = __import__('sys').path.insert(0, H)
import reporting_v3 as RP
import reporting_v4 as R4
import ms2_model_bia as M2
LE0 = 76.6
def fm(x, d=1):
    if x is None or (isinstance(x, float) and math.isnan(x)): return '—'
    s = f"{x:,.{d}f}"
    if float(s.replace(',', '')) == 0: s = s.lstrip('-')
    return s.replace('-', MIN)
def ci(lo, hi, d=1): return f"[{fm(lo, d)}; {fm(hi, d)}]"
def wil(k, n, z=1.959964):
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return c - h, c + h
D = pd.read_csv(os.path.join(B, 'bia_TratarATodos_menos_alternativa.csv'), dtype={'horizonte_anios': str})
ALT = ['Rochester', 'Step-by-Step', 'PECARN', 'AAP+PCR', 'AAP+PCT']
EN = {'AAP+PCR': 'AAP+CRP', 'AAP+PCT': 'AAP+PCT', 'Rochester': 'Rochester', 'Step-by-Step': 'Step-by-Step', 'PECARN': 'PECARN'}
COMB = 'combinadas (MS2)'; ORIG = 'MS2 original'; RECAL = 'recalibrada'
def sel(alt, adop='media', hor='3', spec=COMB, mort=ORIG):
    m = D[(D.alternativa == alt) & (D.especificidad == spec) & (D.escenario_mortalidad.str.startswith(mort)) & (D.adopcion.str.startswith(adop)) & (D.horizonte_anios == hor)]
    assert len(m) == 1, (alt, adop, hor, spec, mort, len(m)); return m.iloc[0]
C = 'costo_cop_TratarATodos_menos_alternativa'; FN = 'falsos_negativos_TratarATodos_menos_alternativa'; HO = 'hospitalizaciones_TratarATodos_menos_alternativa'; DE = 'muertes_tardio_TratarATodos_menos_alternativa'
def ic(r, col): return r[col + '_IC95_PSA_p2_5'], r[col + '_IC95_PSA_p97_5']
DIFF = 'Treat-all minus alternative'
T = []   # tablas
def add(**k): T.append(k)
# ---------------- Table 1
ms2 = pd.read_csv(MS2T2).set_index('strategy')
ACC = {'AAP+PCT': (0.905, 0.552, 147, 15, 4929, 3243, 'Velasco (8-60 d) (35) and Yankova/REVISE II (29-60 d) (40)', 'AAP with PCT', 'CBC, urinalysis, blood culture, PCT'),
       'AAP+PCR': (0.962, 0.4355, 151, 5, 3605, 5475, 'Burstein/Montreal (8-60 d) (9) and Yankova/REVISE II (29-60 d) (40); the CRP pathway of that study used a neutrophil threshold of 4,000 per mm3', 'AAP with CRP', 'CBC, urinalysis, blood culture, CRP'),
       'PECARN': (0.945, 0.499, 71, 2, 1649, 1674, 'Pooled validation cohorts: Velasco (35), Burstein/Montreal (9), Aronson (61-90 d) (38), Orfanos (39)', 'PECARN', 'CBC, urinalysis, blood culture, PCT'),
       'Step-by-Step': (0.917, 0.543, 78, 7, 1461, 1310, 'Pooled Velasco (35) and Eraslan (36)', 'Step-by-Step', 'CBC, urinalysis, blood culture, PCT, CRP'),
       'Rochester': (0.816, 0.445, 71, 16, 933, 1165, 'Single cohort, Gomez (6)', 'Rochester', 'CBC, urinalysis, blood culture')}
SETS = {'AAP+PCT': 'REVISE II 0.924 / 0.634 (97/105; 4,225/6,665); individual cohorts 0.877 / 0.467 (50/57; 704/1,507)', 'AAP+PCR': 'REVISE II 0.958 / 0.367 (113/118; 2,616/7,131); individual cohorts 0.987 / 0.507 (77/78; 989/1,949)'}
rows = []
for a in ['AAP+PCT', 'AAP+PCR', 'PECARN', 'Step-by-Step', 'Rochester']:
    se, sp, tp, fn, n1, n2, src, k, comp = ACC[a]
    n_ = tp + fn; lo, hi = wil(se * n_, n_); lo2, hi2 = wil(sp * (n1 + n2), n1 + n2)
    rows.append([EN[a], comp, f"{se+1e-9:.3f} [{lo:.3f}; {hi:.3f}]", f"{sp+1e-9:.3f} [{lo2:.3f}; {hi2:.3f}]", f"{n_:,} / {n1 + n2:,}", src, SETS.get(a, 'Same as pooled')])
rows.append(['Treat-all', 'CBC, urinalysis, blood culture; lumbar puncture, admission and antibiotics for every infant', '1.000 (by definition)', '0.000 (by definition)', '—', 'Reference strategy (upper bound of resource use)', '—'])
add(id='Table 1', panel='A. Strategies compared', title='Strategies, diagnostic accuracy and parameters of the budget impact analysis',
    csv='Table1A_strategies.csv', header=['Strategy', 'Laboratory components', 'Sensitivity [95% CI]', 'Specificity [95% CI]', 'Infants with / without IBI (n)', 'Accuracy source (pooled base case)', 'Alternative accuracy sets, Se / Sp (counts)'], rows=rows, widths=[.09, .15, .1, .1, .09, .22, .25],
    note='Accuracy refers to invasive bacterial infection (IBI) at the first visit. Point estimates are the pooled base-case values of the cost-utility model (22). Intervals are Wilson 95% intervals around those point estimates, using the pooled numbers of infants with and without IBI as sample size (the sample size of the Beta distributions of the probabilistic analysis); they do not reflect heterogeneity between studies, and they are not the intervals of the meta-analysis (33) [AUTHOR TO COMPLETE: meta-analysis intervals]. Sensitivity and specificity change together in the alternative accuracy sets (Table S12); the sets modify only AAP+PCT and AAP+CRP. The sensitivity of 77/78 for AAP+CRP in the individual-cohort set could not be traced to a published cohort (Table S12). The lifetime cost per infant of the cost-utility analysis is in Table S10. AAP, American Academy of Pediatrics 2021 pathway; CBC, complete blood count; CRP, C-reactive protein; PCT, procalcitonin; PECARN, Pediatric Emergency Care Applied Research Network rule; Se, sensitivity; Sp, specificity.')
P = [['Perspective', 'Third-party payer (Colombian health system, SGSSS)', 'Decision of the analysis'],
     ['Target population', 'Febrile infants aged 29-60 days without a source, well appearing, eligible for the AAP 2021 pathway', 'Same population as the cost-utility analysis (22)'],
     ['Cohort', '1,000 eligible infants entering each calendar year; results per 1,000 infants per annual cohort, cumulated over the horizon', 'Model convention; independent of national population'],
     ['National population', 'ASSUMPTION: 1,825 / 4,019 / 6,790 eligible infants per year (low / base / high), constant over the horizon', '453,901 births (2024) x assumed rate of emergency visits for fever at 29-60 days of 6 / 11.5 / 17 per 1,000 births (11.5 from a New York population study; no Colombian data) x assumed eligible fraction 0.67 / 0.77 / 0.88'],
     ['Comparator', 'Treat-all: every infant admitted and given antibiotics (h = 1,000 per 1,000; 0 false negatives)', 'Upper bound of resource use, not a description of current practice'],
     ['Alternatives', 'Rochester, Step-by-Step, PECARN, AAP+CRP, AAP+PCT', 'Each assessed against Treat-all'],
     ['Adoption of the alternative', 'Medium: 20 / 40 / 50 / 55 / 60% in years 1-5 (base case); slow: 10 / 20 / 30 / 35 / 40%; rapid: 40 / 60 / 70 / 75 / 80%; full: 100% (index year); remainder follows Treat-all', 'Protocol; year 4 interpolated'],
     ['Time horizon', '1, 3 (main) and 5 years (2027-2031)', 'Cumulative across annual cohorts'],
     ['Discounting; currency', 'None; US dollars, 2026 prices (costs in thousand US dollars)', 'Costs in thousand 2026 US dollars (COP 3,468.37 per US$); rate inherited from the cost-utility analysis (22) without a primary source'],
     ['Diagnostic-accuracy sets (sensitivity and specificity)', 'Pooled (base case); REVISE II 29-60 d; individual cohorts (Velasco for AAP+PCT, Montreal for AAP+CRP). Each set changes both sensitivity and specificity of AAP+PCT and AAP+CRP', 'Scenario analysis; values in Table S12'],
     ['IBI prevalence', '2.5% (27 of 1,082 infants aged 29-60 days), Beta(27, 1055); one-way range 1.5 to 4.0%', 'Velasco (35) via the cost-utility analysis (22); higher than the bacteremia estimates of refs. 1 and 2 (see Methods)'],
     ['Length of stay (base case)', 'False-positive admission 4 days (gamma, CV 0.375); bacteremia 7 days (uniform 6.5-10); meningitis 21 days with 1 intensive care day (uniform 14-28)', 'Table S10; Table S11'],
     ['Mortality scenario', 'Original: meningitis case fatality 7.08% (Beta(8, 105)); probability of death after delayed treatment of bacteremia (bdd) sampled as uniform 0 to 0.10 (mean 0.05) in the probabilistic analysis and fixed at 0 in the deterministic run; relative risk of delay 2.0 (log-normal, 95% range 1-4). Recalibrated: case fatality triangular 2.8-4-8%, bdd Beta with mean 0.5%', 'bdd is an assumption without a source and is the main driver of the probabilistic death estimate; its effect on deaths is shown in the one-way analysis (bdd 0, 0.005, 0.05 and 0.10). Recalibration applies to this analysis only'],
     ['PCT price', f"USD {M2.BASE['c_pct'] / TRM:.2f} per test; range +/-40% (USD {M2.BASE['c_pct'] * 0.6 / TRM:.2f}-{M2.BASE['c_pct'] * 1.4 / TRM:.2f})", 'Market price, inherited from the cost-utility analysis (22)'],
     ['Probabilistic analysis', '3,000 draws; seed 20261208 (20261209 for the recalibrated scenario); 95% interval = 2.5th-97.5th percentiles', 'Reflects clinical and economic input uncertainty of the cost-utility model (22) only; Beta sample sizes ignore heterogeneity between studies. Distributions in Table S11']]
add(id='Table 1', panel='B. Budget impact analysis parameters', title=None, csv='Table1B_parameters.csv', header=['Parameter', 'Value', 'Comment'], rows=P, widths=[.17, .53, .30],
    note='IBI, invasive bacterial infection; bdd, probability of death after delayed treatment of bacteremia; CRP, C-reactive protein; PCT, procalcitonin; PSA, probabilistic sensitivity analysis; SGSSS, Sistema General de Seguridad Social en Salud. The cost-utility model (22) is the model on which this analysis is built.')
# ---------------- Table 2
rows2 = []
NOTE_SIGN = 'Differences are Treat-all minus alternative. Positive cost and hospitalizations: the alternative spends and admits less than Treat-all. Negative false negatives and deaths: the alternative misses more invasive bacterial infections and produces more expected deaths from delayed treatment than Treat-all.'
for a in ALT:
    r = sel(a)
    rows2.append([EN[a], f"{fm(r[C] / K)} {ci(*[x / K for x in ic(r, C)])}", f"{fm(r[FN], 2)} {ci(*ic(r, FN), d=2)}", f"{fm(r[HO])} {ci(*ic(r, HO))}",
                  f"{fm(r[DE + '_PSA_mediana'], 3)} {ci(*ic(r, DE), d=3)}", fm(r[DE], 4)])
add(id='Table 2', panel=None, title='Budget impact and clinical consequences of each alternative compared with Treat-all, cumulative over 3 years, per 1,000 febrile infants without a source per annual cohort (medium adoption)', csv='Table2_central_3y.csv',
    group=('Alternative', DIFF), header=['Alternative', 'Cost, thousand 2026 USD [95% PSA interval]', 'False negatives, per 1,000 febrile infants without a source [95% PSA interval]', 'Hospitalizations at first visit [95% PSA interval]', 'Expected deaths from delayed treatment, median [95% PSA interval]', 'Expected deaths from delayed treatment, deterministic (bdd = 0)'], rows=rows2, widths=[.12, .18, .19, .17, .19, .15],
    note=NOTE_SIGN + ' Treat-all over the same horizon: 3,000 hospitalizations, 0 false negatives and USD ' + fm(sel('AAP+PCT')['costo_cop_TratarATodos'] / K) + ' thousand. Pooled accuracy estimates, original mortality scenario, three annual cohorts of 1,000 infants with medium adoption (20 / 40 / 50%). False negative: invasive bacterial infection classified as low risk at the first visit. Deaths are expected values from the model, not countable events; the median of the probabilistic analysis is the reported estimate. The deterministic value fixes bdd = 0, the lower end of the range sampled in the probabilistic analysis, and therefore lies outside the center of the interval. The cost difference is positive in every draw by construction, because Treat-all admits every infant. The model includes no harm from overtreatment, which favors Treat-all. Hospitalizations count the first visit only. bdd, probability of death from delayed treatment of bacteremia; PSA, probabilistic sensitivity analysis.')
# ---------------- Table 3
a = sel('AAP+PCT'); rows3 = []
for al in ALT:
    r = sel(al)
    rows3.append([EN[al], f"{fm(r['cop_evitado_por_falso_negativo_adicional'] / K)} {ci(r['cop_evitado_por_falso_negativo_adicional_IC95_PSA_p2_5'] / K, r['cop_evitado_por_falso_negativo_adicional_IC95_PSA_p97_5'] / K)}",
                  f"{fm(r['cop_evitado_por_muerte_tardio_adicional_PSA_mediana'] / K)} {ci(r['cop_evitado_por_muerte_tardio_adicional_IC95_PSA_p2_5'] / K, r['cop_evitado_por_muerte_tardio_adicional_IC95_PSA_p97_5'] / K)}",
                  (lambda iv: f"{fm(iv[0], 3)} {ci(iv[1], iv[2], 3)}")(R4.inv_draws(al)),
                  f"{fm(r['cop_evitado_por_muerte_tardio_adicional_PSA_mediana'] / LE0 / K)} {ci(r['cop_evitado_por_AVP_adicional_0pct_IC95_PSA_p2_5'] / K, r['cop_evitado_por_AVP_adicional_0pct_IC95_PSA_p97_5'] / K)}"])
add(id='Table 3', panel='A. Trade-off between cost avoided and additional consequences, compared with Treat-all (3 years, medium adoption)', title='Trade-off metrics and scenario analysis for AAP+PCT compared with Treat-all, per 1,000 febrile infants without a source per annual cohort', csv='Table3A_tradeoff.csv',
    header=['Alternative', 'Cost avoided per additional false negative, thousand 2026 USD [95% PSA interval]', 'Cost avoided per additional expected death, median, thousand 2026 USD [95% PSA interval]', 'Additional expected deaths per USD 288.3 thousand avoided, median [95% PSA interval]', 'Cost avoided per additional life-year lost (0% discount), median, thousand 2026 USD [95% PSA interval]'], rows=rows3, widths=[.12, .2, .22, .24, .22],
    note='Cost avoided is the cost difference Treat-all minus alternative divided by the corresponding additional consequence. The ratio per death is reported as a median because its denominator is close to zero; the inverse (deaths per USD 288.3 thousand avoided) is bounded and is the preferred metric. Ratios per death, their inverse and the life-year ratio are computed only in draws in which Treat-all has fewer expected deaths than the alternative (99.9% of draws for AAP+PCT); the inverse (deaths per USD 288.3 thousand avoided) uses all 3,000 draws, because the cost difference is positive in every draw and the ratio has no singularity (recomputed from the stored draws of the probabilistic analysis; it differs from the conditioned value by at most 0.001). The life-year ratio is the probabilistic median (the median ratio per death divided by 76.6 life-years per death, with the interval of the probabilistic analysis); the deterministic value with bdd = 0, USD ' + fm(sel('AAP+PCT')['cop_evitado_por_AVP_adicional_0pct'] / K) + ' thousand for AAP+PCT, is a high-end value and is not used. These are exchange rates, not willingness-to-pay thresholds. Life expectancy at entry 76.60 years (0%). Abbreviations as in Table 2.')
def srow(lab, r, med=True, cost=None):
    c = r[C] if cost is None else cost
    return [lab, fm(c / K), fm(r[FN], 2), fm(r[HO]), fm(r[DE], 4), fm(r[DE + '_PSA_mediana'], 3) if med and not pd.isna(r[DE + '_PSA_mediana']) else '—']
base = sel('AAP+PCT'); tor = pd.read_csv(os.path.join(B, 'bia_tornado.csv')); pr = tor[tor.parametro.str.startswith('Precio PCT +/-40')].iloc[0]
rows3b = [srow('Base case: medium adoption, 3 years, pooled accuracy estimates, original mortality', base),
          srow('Slow adoption, 3 years', sel('AAP+PCT', 'lenta')), srow('Rapid adoption, 3 years', sel('AAP+PCT', 'rapida')), srow('Full adoption (index year)', sel('AAP+PCT', 'plena', 'anio indice')),
          srow('Horizon 1 year', sel('AAP+PCT', hor='1')), srow('Horizon 5 years', sel('AAP+PCT', hor='5')),
          srow('Accuracy set: REVISE II 29-60 d (Se and Sp)', sel('AAP+PCT', spec='REVISE II 29-60 d')), srow('Accuracy set: individual cohorts (Se and Sp)', sel('AAP+PCT', spec='cohortes individuales (Velasco / Montreal)')),
          srow('Recalibrated mortality (case fatality 4%)', sel('AAP+PCT', mort=RECAL)),
          srow(f"PCT price 40% lower (USD {M2.BASE['c_pct'] * 0.6 / TRM:.2f})", base, cost=pr['ref_menos_alt_dcost_bajo']), srow(f"PCT price 40% higher (USD {M2.BASE['c_pct'] * 1.4 / TRM:.2f})", base, cost=pr['ref_menos_alt_dcost_alto'])]
add(id='Table 3', panel='B. Scenarios for AAP+PCT compared with Treat-all', title=None, csv='Table3B_scenarios.csv', group=('Scenario', DIFF),
    header=['Scenario', 'Cost, thousand 2026 USD', 'False negatives, per 1,000 febrile infants without a source', 'Hospitalizations at first visit', 'Expected deaths from delayed treatment, deterministic (bdd = 0)', 'Expected deaths from delayed treatment, probabilistic median'], rows=rows3b, widths=[.3, .12, .14, .13, .16, .15],
    note=NOTE_SIGN + ' Probabilistic medians are available only for pooled accuracy estimates; dashes indicate not computed. PCT price changes alter cost only; false negatives, hospitalizations and deaths do not depend on price. The deterministic death value fixes bdd = 0 (original scenario) or the recalibrated case fatality with bdd = 0. Break-even price against Treat-all: USD 383.15.')
# ---------------- Supplement S1
rs = []; SP = {COMB: 'Pooled', 'REVISE II 29-60 d': 'REVISE II', 'cohortes individuales (Velasco / Montreal)': 'Individual cohorts'}
for al in ALT:
    for ad, hs in [('lenta', ['1', '3', '5']), ('media', ['1', '3', '5']), ('rapida', ['1', '3', '5']), ('plena', ['anio indice'])]:
        for h in hs:
            r = sel(al, ad, h); adl = {'lenta': 'Slow', 'media': 'Medium', 'rapida': 'Rapid', 'plena': 'Full'}[ad]
            rs.append([EN[al], adl, 'Index year' if h == 'anio indice' else h, f"{fm(r[C] / K)} {ci(*[x / K for x in ic(r, C)])}", f"{fm(r[FN], 2)} {ci(*ic(r, FN), d=2)}", f"{fm(r[HO])} {ci(*ic(r, HO))}", fm(r[DE], 4), f"{fm(r[DE + '_PSA_mediana'], 3)} {ci(*ic(r, DE), d=3)}"])
add(id='Table S6', panel=None, title='Results for all alternatives by adoption scenario and time horizon, compared with Treat-all, per 1,000 febrile infants without a source per annual cohort (pooled accuracy estimates, original mortality)', csv='TableS6_adoption_horizon.csv', group=('Alternative', DIFF),
    header=['Alternative', 'Adoption', 'Horizon (years)', 'Cost, thousand 2026 USD [95% PSA interval]', 'False negatives [95% PSA interval]', 'Hospitalizations [95% PSA interval]', 'Expected deaths, deterministic (bdd = 0)', 'Expected deaths, median [95% PSA interval]'], rows=rs, widths=[.11, .08, .08, .17, .14, .14, .12, .16],
    note=NOTE_SIGN + ' Horizon in years: cumulative across annual cohorts of 1,000 infants; the index-year row is full adoption in a single year with no ramp. Abbreviations as in Table 2.')
# S2
rs = []
for sp_, lab in [('REVISE II 29-60 d', 'Accuracy set: REVISE II'), ('cohortes individuales (Velasco / Montreal)', 'Accuracy set: individual cohorts')]:
    for al in ['AAP+PCT', 'AAP+PCR']:
        r = sel(al, spec=sp_); rs.append([lab, EN[al], fm(r[C] / K), fm(r[FN], 2), fm(r[HO]), fm(r[DE], 4), '—'])
for _lab, _se in [('Accuracy set: individual cohorts, AAP+CRP sensitivity 38/38 (published Montreal count)', 38 / 38), ('Accuracy set: individual cohorts, AAP+CRP sensitivity 38/39 (continuity correction)', 38 / 39)]:
    _r = R4.diff('AAP+CRP', acc={'AAP con PCR': (_se, 989 / 1949)}); rs.append([_lab, 'AAP+CRP', fm(_r['cost'] / K), fm(_r['fn'], 2), fm(_r['hosp']), fm(_r['deaths'], 4), '—'])
for al in ALT:
    r = sel(al, mort=RECAL); rs.append(['Recalibrated mortality (case fatality 4%)', EN[al], f"{fm(r[C] / K)} {ci(*[x / K for x in ic(r, C)])}", fm(r[FN], 2), fm(r[HO]), fm(r[DE], 4), f"{fm(r[DE + '_PSA_mediana'], 3)} {ci(*ic(r, DE), d=3)}"])
add(id='Table S8', panel=None, title='Sensitivity to accuracy set and to recalibrated mortality, compared with Treat-all, 3 years, medium adoption, per 1,000 febrile infants without a source per annual cohort', csv='TableS8_specificity_mortality.csv', group=('Scenario', DIFF),
    header=['Scenario', 'Alternative', 'Cost, thousand 2026 USD', 'False negatives', 'Hospitalizations', 'Expected deaths, deterministic (bdd = 0)', 'Expected deaths, median [95% PSA interval]'], rows=rs, widths=[.22, .11, .17, .1, .11, .13, .16],
    note=NOTE_SIGN + ' Alternative accuracy sets modify only AAP+PCT and AAP+CRP (sensitivity and specificity together). The last two accuracy rows are sensitivity scenarios for AAP+CRP in the individual-cohort set, with the sensitivity of the published Montreal count (38/38) and with a continuity correction (38/39), keeping a specificity of 989/1,949; they are computed with the model function and do not replace the base value of 77/78. Probabilistic intervals were produced for pooled accuracy estimates only. Recalibrated scenario: case fatality triangular 2.8-4-8%, bdd mean 0.5%; the interval is its own probabilistic run.')
# S3 annual
an = pd.read_csv(os.path.join(B, 'bia_impacto_anual_TratarATodos_menos_alternativa.csv')); rs = []
for al in ALT:
    for _, r in an[an.alternativa == al].iterrows():
        rs.append([EN[al], str(int(r.anio)), fm(r[C] / K), fm(r[FN], 2), fm(r[HO]), fm(r[DE], 4)])
add(id='Table S5', panel=None, title='Annual budget impact and consequences by calendar year, compared with Treat-all, per 1,000 febrile infants without a source per annual cohort (medium adoption)', csv='TableS5_annual.csv', group=('Alternative', DIFF),
    header=['Alternative', 'Year', 'Cost, thousand 2026 USD', 'False negatives', 'Hospitalizations', 'Expected deaths, deterministic (bdd = 0)'], rows=rs, widths=[.15, .1, .2, .17, .18, .2],
    note=NOTE_SIGN + ' Annual values include the sequelae costs carried over from earlier cohorts within the horizon. Abbreviations as in Table 2.')
# S4 tornado
LAB = {'Especificidad AAP+PCT': 'AAP+PCT specificity', 'Sensibilidad AAP+PCT': 'AAP+PCT sensitivity', 'Precio PCT +/-40%': 'PCT price +/-40% (USD)', 'Estancia falso positivo': 'Length of stay, false-positive admission (days)', 'Estancia bacteriemia': 'Length of stay, bacteremia (days)',
       'Estancia meningitis': 'Length of stay, meningitis (days)', 'Prevalencia IBI': 'IBI prevalence', 'Letalidad meningitis': 'Meningitis case fatality', 'Secuelas post-meningitis': 'Sequelae after meningitis', 'Meningitis entre IBI': 'Meningitis among IBI',
       'RR de retraso': 'Relative risk of death and sequelae with delay', 'Costo anual de secuelas': 'Annual sequelae cost (multiplier)', 'Tarifa de cama': 'Bed tariff +/-25% (USD per day; range not from the cost-utility analysis)'}
def lab_of(p):
    for k, v in LAB.items():
        if p.startswith(k): return v
    return 'Break-even price (threshold, not an uncertainty range)'
rs = []
PM0, MT0, RR0 = 0.2029, 0.0708, 2.0
def d_of(fn, pm=PM0, mt=MT0, rr=RR0): return fn * pm * mt * (rr - 1)
assert abs(d_of(sel('AAP+PCT')[FN]) - sel('AAP+PCT')[DE]) < 1e-9   # la ecuacion de muertes del modelo reproduce el valor central (bdd = 0)
for _, r in tor.iterrows():
    lo, hi = r.valor_bajo, r.valor_alto; nm_ = r.parametro
    kw_lo = {}; kw_hi = {}
    if nm_.startswith('Letalidad'): kw_lo, kw_hi = {'mt': lo}, {'mt': hi}
    if nm_.startswith('Meningitis entre'): kw_lo, kw_hi = {'pm': lo}, {'pm': hi}
    if nm_.startswith('RR de retraso'): kw_lo, kw_hi = {'rr': lo}, {'rr': hi}
    f = (lambda x: fm(x, 3) if abs(x) < 1 else fm(x, 0) if abs(x) >= 1000 else fm(x, 2 if abs(x * 10 - round(x * 10)) > 1e-9 else 1))
    _px = nm_.startswith(('Precio PCT', 'Tarifa de cama'))   # COP absolutos -> USD con 2 decimales
    rs.append([lab_of(nm_), fm(lo / TRM, 2) if _px else f(lo), fm(hi / TRM, 2) if _px else f(hi), fm(r.ref_menos_alt_dcost_bajo / K), fm(r.ref_menos_alt_dcost_alto / K), fm(r.ref_menos_alt_d_falsos_negativos_bajo, 2), fm(r.ref_menos_alt_d_falsos_negativos_alto, 2), fm(r.ref_menos_alt_d_hospitalizaciones_bajo), fm(r.ref_menos_alt_d_hospitalizaciones_alto),
               fm(d_of(r.ref_menos_alt_d_falsos_negativos_bajo, **kw_lo), 4), fm(d_of(r.ref_menos_alt_d_falsos_negativos_alto, **kw_hi), 4)])
def _bd(x): return fm(R4.diff('AAP+PCT', p={'bact_delay_death': x})['deaths'], 4)
for _lab, _lo, _hi in [('Probability of death after delayed treatment of bacteremia, bdd (0 and upper end of the range sampled in the probabilistic analysis)', 0.0, 0.10), ('bdd (recalibrated mean 0.005 and mean of the original probabilistic range 0.05)', 0.005, 0.05)]:
    assert abs(R4.diff('AAP+PCT', p={'bact_delay_death': 0.0})['deaths'] - base[DE]) < 1e-9
    rs.append([_lab, fm(_lo, 3), fm(_hi, 3), fm(base[C] / K), fm(base[C] / K), fm(base[FN], 2), fm(base[FN], 2), fm(base[HO]), fm(base[HO]), _bd(_lo), _bd(_hi)])
add(id='Table S4', panel=None, title='One-way sensitivity analysis for AAP+PCT compared with Treat-all, 3 years, medium adoption, per 1,000 febrile infants without a source per annual cohort', csv='TableS4_one_way.csv', group=('Parameter', DIFF),
    header=['Parameter', 'Low value', 'High value', 'Cost at low, thousand 2026 USD', 'Cost at high, thousand 2026 USD', 'False negatives at low', 'False negatives at high', 'Hospitalizations at low', 'Hospitalizations at high', 'Expected deaths at low (bdd = 0)', 'Expected deaths at high (bdd = 0)'], rows=rs, widths=[.2, .07, .07, .08, .08, .08, .08, .09, .09, .08, .08],
    note=NOTE_SIGN + ' Base case: cost USD ' + fm(base[C] / K) + ' thousand, ' + fm(base[FN], 2) + ' false negatives, ' + fm(base[HO]) + ' hospitalizations, ' + fm(base[DE], 4) + ' expected deaths. Length of stay with bacteremia or meningitis has no effect (marked) because the number of infections is the same across strategies. Low and high refer to the first and second value of the range, not to the direction of the effect. Expected deaths are deterministic with bdd = 0 and are derived from the model equation (false negatives x proportion with meningitis x case fatality x (relative risk - 1)), which reproduces the central value; they change only with the false negatives, the meningitis proportion, the case fatality and the relative risk. The probability of death after delayed treatment of bacteremia (bdd), which dominates the probabilistic death estimate, enters the death equation as an additional term, false negatives x (1 - proportion with meningitis) x bdd, and does not change cost, false negatives or hospitalizations; the last two rows give the deaths at bdd of 0, 0.005, 0.05 and 0.10 computed with the model function without modifying it (they reproduce the central value at bdd = 0). At the mean of the original sampled range (0.05) bdd accounts for about 74% of the expected deaths of AAP+PCT. The ranges for specificity (0.388-0.706) and sensitivity (0.848-0.942) are those of the one-way analysis of the cost-utility model (22), without a documented primary source [AUTHOR TO COMPLETE]; they are about 30 times wider than the interval implied by the Beta distributions of the probabilistic analysis. IBI, invasive bacterial infection; PCT, procalcitonin.')
# S5 price
pp = pd.read_csv(os.path.join(B, 'bia_precio_pct_barrido.csv')); rs = []
for _, r in pp.iterrows():
    be = isinstance(r.nota, str)
    rs.append([fm(r.precio_pct_usd, 1), fm(r.ref_menos_alt_dcost_acum_3a_cop / K), '—' if be else fm(r.ref_menos_alt_d_falsos_negativos, 2), 'Break-even with Treat-all' if be else ''])
add(id='Table S7', panel=None, title='Effect of the procalcitonin price on the budget impact of AAP+PCT compared with Treat-all, 3 years, medium adoption, per 1,000 febrile infants without a source per annual cohort', csv='TableS7_pct_price.csv', group=('PCT price (USD)', DIFF),
    header=['PCT price (USD)', 'Cost, thousand 2026 USD', 'False negatives', 'Remark'], rows=rs, widths=[.2, .25, .25, .3],
    note=NOTE_SIGN + ' The price changes cost linearly and does not change clinical consequences. The sweep uses USD 46.7 as base price, so the base-case cost differs by USD ' + fm((pp[pp.precio_pct_usd == 46.7].ref_menos_alt_dcost_acum_3a_cop.iloc[0] - base[C]) / K, 4) + ' thousand from Table 2 through rounding of the price. USD 97.03 is the threshold of the cost-utility model against AAP+CRP and is not an uncertainty range. ' + FX)
# S6 national
na = pd.read_csv(os.path.join(B, 'bia_nacional_TratarATodos_menos_alternativa_SUPUESTO.csv'), dtype={'horizonte_anios': str}); rs = []
for al in ALT:
    r = na[(na.alternativa == al) & (na.adopcion == 'media') & (na.horizonte_anios == '3')].iloc[0]
    for s, sl in [('bajo', 'Low'), ('base', 'Base'), ('alto', 'High')]:
        rs.append([EN[al], sl, fm(r[f'N_{s}_por_anio'], 0), fm(r[f'costo_cop_millones_TratarATodos_menos_alternativa_{s}'] * 1e6 / K, 0), fm(r[f'falsos_negativos_TratarATodos_menos_alternativa_{s}'], 1), fm(r[f'hospitalizaciones_TratarATodos_menos_alternativa_{s}'], 0), fm(r[f'muertes_tardio_TratarATodos_menos_alternativa_{s}'], 2), fm(r[f'muertes_tardio_TratarATodos_menos_alternativa_{s}'] * (sel(al)[DE + '_PSA_mediana'] / sel(al)[DE]), 2)])
add(id='Table S9', panel=None, title='National totals over 3 years under an assumed eligible population (assumption, not observed data), compared with Treat-all, medium adoption', csv='TableS9_national_ASSUMPTION.csv', group=('Alternative', DIFF),
    header=['Alternative', 'Population scenario', 'Eligible infants per year (assumed)', 'Cost, thousand 2026 USD', 'False negatives (n)', 'Hospitalizations (n)', 'Expected deaths (deterministic, bdd = 0)', 'Expected deaths (probabilistic median, scaled)'], rows=rs, widths=[.12, .1, .14, .13, .12, .12, .13, .14],
    note=NOTE_SIGN + ' ASSUMPTION: eligible infants per year = 453,901 births (2024) x assumed rate of emergency visits for fever at 29-60 days of 6 / 11.5 / 17 per 1,000 births x assumed eligible fraction 0.67 / 0.77 / 0.88; no Colombian incidence data were available, and the number is held constant over the horizon, while Colombian births have been declining [AUTHOR TO COMPLETE: DANE birth series], so later years are overstated. Counts are national totals across 3 annual cohorts. The probabilistic median of deaths is the deterministic national value multiplied by the ratio of the probabilistic median to the deterministic value of the same alternative in Table 2 (scaled linearly with the number of infants).')
# S7 Rochester reference
rr = pd.read_csv(os.path.join(B, 'ref_Rochester', 'bia_Rochester_menos_alternativa.csv')); rs = []
for al, lab in [('AAP+PCT', 'AAP+PCT'), ('AAP+PCR', 'AAP+CRP'), ('PECARN', 'PECARN'), ('Step-by-Step', 'Step-by-Step'), ('Tratar a todos', 'Treat-all')]:
    r = rr[(rr.alternativa == al) & (rr.especificidad == COMB) & rr.escenario_mortalidad.str.startswith('MS2') & rr.escenario.str.contains('3 anios')].iloc[0]
    g = lambda c: (r['IC95_PSA_' + c + '_p2_5'], r['IC95_PSA_' + c + '_p97_5'])
    rs.append([lab, f"{fm(r.costo_cop_Rochester_menos_alternativa / K)} {ci(*[x / K for x in g('costo_cop_Rochester_menos_alternativa')])}", f"{fm(r.falsos_negativos_Rochester_menos_alternativa, 2)} {ci(*g('falsos_negativos_Rochester_menos_alternativa'), d=2)}",
               f"{fm(r.hospitalizaciones_Rochester_menos_alternativa)} {ci(*g('hospitalizaciones_Rochester_menos_alternativa'))}", fm(r.muertes_tardio_Rochester_menos_alternativa, 4), f"{fm(r.muertes_tardio_Rochester_menos_alternativa_PSA_mediana, 3)} {ci(*g('muertes_tardio_Rochester_menos_alternativa'), d=3)}"])
add(id='Table S3', panel=None, title='Scenario analysis with Rochester as the reference (assumed current practice), 3 years, medium adoption, per 1,000 febrile infants without a source per annual cohort', csv='TableS3_Rochester_reference.csv', group=('Alternative', 'Rochester minus alternative'),
    header=['Alternative', 'Cost, thousand 2026 USD [95% PSA interval]', 'False negatives [95% PSA interval]', 'Hospitalizations [95% PSA interval]', 'Expected deaths, deterministic (bdd = 0)', 'Expected deaths, median [95% PSA interval]'], rows=rs, widths=[.12, .2, .18, .18, .15, .17],
    note='Differences are Rochester minus alternative: positive values mean the alternative spends, misses or admits less than Rochester; negative values mean more. The premise that current practice approximates Rochester is an expert judgement that has not been validated. Each alternative is applied as a mixture with Rochester (adoption 20 / 40 / 50% in years 1-3). Pooled accuracy estimates and original mortality. The cost interval of AAP+PCT crosses zero, so the sign of the cost difference is not established in this scenario. Abbreviations as in Table 2.')
# S8 CHEERS
CH = [('1', 'Title', 'Title page; Abstract', 'Title identifies a budget impact analysis and the AAP+PCT pathway; the comparator (treat-all) is named in the Abstract and Methods'), ('2', 'Abstract', 'Abstract', 'Structured abstract'), ('3', 'Background and objectives', 'Introduction', ''), ('4', 'Health economic analysis plan', 'Methods: Design and reporting', 'Protocol dated 13 December 2026 [AUTHOR TO COMPLETE: protocol availability]'),
      ('5', 'Study population', 'Methods: Population', ''), ('6', 'Setting and location', 'Methods: Perspective, setting, horizon and currency', 'Colombia, SGSSS'), ('7', 'Comparators', 'Methods: Strategies, comparator and adoption', 'Treat-all as upper-bound comparator'), ('8', 'Perspective', 'Methods: Perspective, setting, horizon and currency', 'Third-party payer'),
      ('9', 'Time horizon', 'Methods: Perspective, setting, horizon and currency', '1, 3 and 5 years'), ('10', 'Discount rate', 'Methods: Perspective, setting, horizon and currency', 'No discounting (convention to be confirmed against the ISPOR report)'), ('11', 'Selection of outcomes', 'Methods: Outcomes', 'Cost, false negatives, hospitalizations, expected deaths'),
      ('12', 'Measurement of outcomes', 'Methods: Design and reporting; Outcomes', 'Model-based; no primary data'), ('13', 'Valuation of outcomes', 'Not applicable', 'No preference-based valuation in a budget impact analysis; life-years lost reported as exploratory'), ('14', 'Measurement and valuation of resources and costs', 'Methods: Costs and model inputs; Table S10; Table S11', 'Unit costs (SOAT 2026), episode costs and distributions are reported; SOAT codes [AUTHOR TO COMPLETE]'),
      ('15', 'Currency, price date and conversion', 'Methods: Costs and model inputs; Table 1', '2026 US dollars; costs in thousand 2026 US dollars (COP 3,468.37 per US$)'), ('16', 'Rationale and description of model', 'Methods: Model structure; Figure S2', 'Cohort calculator on the decision tree and Markov model of the cost-utility analysis (22); diagram in Figure S2'), ('17', 'Analytics and assumptions', 'Methods: Costs and model inputs; Discussion; Table S11', 'Assumptions listed with their distributions; overtreatment harm omitted; bdd and relative risk of delay are assumptions; population assumed'),
      ('18', 'Characterizing heterogeneity', 'Not assessed', 'Heterogeneity between subgroups was not assessed; accuracy sets and adoption scenarios address uncertainty, not heterogeneity'), ('19', 'Characterizing distributional effects', 'Not assessed', 'Stated as a limitation'), ('20', 'Characterizing uncertainty', 'Methods: Uncertainty and scenarios', 'PSA 3,000 draws, one-way, scenarios'),
      ('21', 'Approach to engagement with patients and others affected', 'Not applicable', 'Model-based study without participants'), ('22', 'Study parameters', 'Table 1; Table S10; Table S11; Table S12; Table S4', 'Unit costs, distributions, accuracy inputs and one-way ranges'), ('23', 'Summary of main results', 'Results: Main result; Table 2, Figure 1', ''), ('24', 'Effect of uncertainty', 'Results: Main result; What drives the cost reduction; Table 2, Table 3, Figure 3, Table S4', ''),
      ('25', 'Effect of engagement on findings', 'Not applicable', ''), ('26', 'Study findings, limitations, generalizability and current knowledge', 'Discussion', ''), ('27', 'Source of funding', 'Declarations', 'No funding'), ('28', 'Conflicts of interest', 'Declarations', '[AUTHOR TO CONFIRM]')]
add(id='Table S2', panel=None, title='CHEERS 2022 reporting checklist with location of each item in the manuscript', csv='TableS2_CHEERS_2022.csv', header=['Item', 'Topic', 'Location in manuscript', 'Comment'], rows=[list(x) for x in CH], widths=[.07, .38, .25, .30],
    note='Locations are the section headings of the manuscript. CHEERS, Consolidated Health Economic Evaluation Reporting Standards; SGSSS, Sistema General de Seguridad Social en Salud; SOAT, national tariff manual.')

# ================= v3: tablas suplementarias nuevas (S10 a S14), calculadas desde el codigo del modelo (sin modificarlo) =================
SO = M2.SOAT; usd_ = lambda x: fm(x / TRM, 2)
ITEMS = [('ed', 'Emergency department visit'), ('val', 'Clinical evaluation fee'), ('daily', 'Daily hospital care fee (per day)'), ('ic', 'Specialist consultation'), ('ward', 'Ward bed (per day)'), ('icu', 'Intensive care bed (per day)'),
         ('lp', 'Lumbar puncture'), ('bc', 'Blood culture'), ('cbc', 'Complete blood count'), ('crp', 'C-reactive protein'), ('ua', 'Urinalysis and urine culture'), ('us', 'Ultrasound'), ('eeg', 'Electroencephalogram'),
         ('abr', 'Auditory brainstem response'), ('th', 'Therapy session'), ('ped', 'Pediatric specialist visit'), ('fu', 'Follow-up visit'), ('aud', 'Audiology study'), ('imp', 'Hearing-device item')]
rsA = [[lab, usd_(SO[k])] for k, lab in ITEMS] + [['Procalcitonin test (market price, not SOAT)', usd_(M2.BASE['c_pct'])], ['Antibiotic vial (per vial; 3 vials per day)', usd_(M2.BASE['vial'])]]
add(id='Table S10', panel='A. Unit costs (national fee schedule SOAT 2026, 2026 USD)', title='Unit costs, episode costs and lifetime cost per infant used by the budget impact analysis (inherited from the cost-utility analysis)', csv='TableS10A_unit_costs.csv', header=['Item', '2026 USD'], rows=rsA, widths=[.7, .3],
    note='Unit costs are the values of the cost-utility model (22); item labels are descriptive and the SOAT codes were not stored with the model [AUTHOR TO COMPLETE: SOAT codes]. ' + FX)
BP = M2.BASE; sm = M2.SEQ_MED
rsB = [['False-positive episode: lumbar puncture, 4 days of admission and empirical antibiotics, blood count and CRP', f"{M2.ep_fp(BP['fp_days'], BP['vial']):,.0f}"],
       ['Bacteremia treated at the first visit: 7 days of admission, lumbar puncture, blood culture and repeated laboratory tests', f"{M2.ep_bact(BP['bact_days'], BP['vial']):,.0f}"],
       ['Meningitis episode: 21 days (1 intensive care day), 2 lumbar punctures, cultures, imaging and electrophysiology', f"{M2.ep_men(BP['men_los'], BP['men_icu'], BP['vial']):,.0f}"],
       ['Return visit of a false negative (emergency visit and repeated work-up)', f"{M2.ep_return():,.0f}"],
       ['Extra admission of a false negative (2 additional days, ward bed plus daily fee)', f"{2 * (SO['ward'] + SO['daily']):,.0f}"],
       ['Annual medical cost of sequelae, hearing loss', f"{sm['deaf']:,.0f}"], ['Annual medical cost of sequelae, mild', f"{sm['mild']:,.0f}"], ['Annual medical cost of sequelae, severe (non-medical component of USD ' + usd_(2093238) + ' excluded)', f"{sm['severe']:,.0f}"]]
rsB = [[r[0], usd_(float(r[1].replace(',', '')))] for r in rsB]
add(id='Table S10', panel='B. Episode costs at base-case length of stay (2026 USD, undiscounted)', title=None, csv='TableS10B_episode_costs.csv', header=['Episode or item', '2026 USD'], rows=rsB, widths=[.75, .25],
    note='Episode costs are built from the unit costs of panel A with the base-case lengths of stay (Table 1). Sequelae costs are annual medical costs, counted in the calendar years that fall within the horizon. The first-visit cost of each strategy is the emergency visit plus the strategy tests (Table 1). ' + FX)
names = {'AAP+PCT': 'AAP with PCT', 'AAP+PCR': 'AAP with CRP', 'PECARN': 'PECARN', 'Step-by-Step': 'Step-by-Step', 'Rochester': 'Rochester'}
rsC = [[EN[a], fm(ms2.loc[names[a], 'cost_usd'], 0)] for a in ['AAP+PCT', 'AAP+PCR', 'PECARN', 'Step-by-Step', 'Rochester']] + [['Treat-all', fm(ms2.loc['Treat all', 'cost_usd'], 0)]]
add(id='Table S10', panel='C. Lifetime cost per infant in the cost-utility analysis (discounted at 5%)', title=None, csv='TableS10C_lifetime_cost.csv', header=['Strategy', '2026 USD'], rows=rsC, widths=[.6, .4],
    note='Lifetime, discounted at 5%, 2026 prices, from the cost-utility model (22). Shown for orientation only: the budget impact analysis uses undiscounted annual costs. ' + FX)
# S11 parametros y distribuciones
PR = [['IBI prevalence, 29-60 days', '0.025', 'Beta(27, 1055)', 'Velasco (35): 27 of 1,082 infants aged 29-60 days, through the cost-utility analysis (22); one-way range 0.015-0.040 (range of the cost-utility analysis)'],
      ['Proportion of IBI with meningitis', '0.2029', 'Beta(71, 279)', 'Pruitt (3)'],
      ['Case fatality of promptly treated meningitis', '0.0708', 'Beta(8, 105)', 'Ouchenir (4), 8 of 113 (the percentage is calculated, not printed in the article)'],
      ['Case fatality, recalibrated scenario (this analysis only)', '0.04', 'Triangular(0.028, 0.04, 0.08)', 'Assumption of this analysis'],
      ['Major sequelae after meningitis', '0.11', 'Beta(34.3, 272.3)', 'Edmond (43), through the cost-utility analysis (22)'],
      ['Relative risk of death and sequelae with delayed treatment', '2.0', 'Log-normal, median 2.0, 95% range 1-4', 'Assumption of the cost-utility analysis (22); adult cohorts (44,45) are indirect context only'],
      ['Probability of death, bacteremia treated with delay (bdd)', '0 (deterministic)', 'Uniform(0, 0.10) in the PSA, mean 0.05', 'Assumption without a source (22). Recalibrated: Beta(0.82, 163.5), mean 0.005 (this analysis only)'],
      ['Sensitivity and specificity, by strategy', 'Table 1', 'Beta(Se x n_pos, (1 - Se) x n_pos) and Beta(Sp x n_neg, (1 - Sp) x n_neg), with the pooled counts of Table 1 as n', 'Pooled cohorts (Table 1); the counts ignore heterogeneity between studies'],
      ['PCT price (USD)', usd_(M2.BASE['c_pct']), 'Uniform, +/-40%', 'Market price in two laboratories (22)'],
      ['Length of stay, false-positive admission (days)', '4', 'Gamma, mean 4, CV 0.375', 'Cost-utility analysis (22)'],
      ['Length of stay, bacteremia (days)', '7', 'Uniform(6.5, 10)', 'Cost-utility analysis (22)'],
      ['Length of stay, meningitis (days); intensive care days', '21; 1', 'Uniform(14, 28); Uniform(0, 10), capped at the stay', 'Oliveira (42) and the cost-utility analysis (22)'],
      ['Multiplier of the annual cost of sequelae', '1.0', 'Uniform(0.75, 1.25)', 'Cost-utility analysis (22)'],
      ['Ward bed tariff (USD per day)', usd_(SO['ward']), 'Fixed in the PSA; +/-25% in the one-way analysis', 'Range specific to this analysis'],
      ['Utilities and willingness-to-pay threshold', 'Not used', 'Not applicable', 'The cost-utility outcomes (QALYs) are not part of the budget impact analysis'],
      ['Life expectancy at entry (years)', '76.6', 'Fixed (undiscounted); 29.5 at 3% and 19.5 at 5% discounting', 'Life table of the cost-utility analysis (22), calibrated to the 2025 life expectancy [AUTHOR TO COMPLETE: DANE citation]']]
add(id='Table S11', panel=None, title='Model parameters, probabilistic distributions and sources', csv='TableS11_parameters_distributions.csv', header=['Parameter', 'Base value', 'Distribution in the probabilistic analysis', 'Source or status'], rows=PR, widths=[.28, .12, .27, .33],
    note='The probabilistic analysis used 3,000 draws (seed 20261208; 20261209 for the recalibrated scenario) and the order of draws of the cost-utility analysis (22). IBI, invasive bacterial infection; PCT, procalcitonin; PSA, probabilistic sensitivity analysis; Se, sensitivity; Sp, specificity. ' + FX)
# S12 insumos de exactitud por conjunto y por cohorte
def ratio(a, b): return f"{a / b:.3f} ({a}/{b})"
AS = [['Pooled (base case)', 'AAP+PCT', '0.905 (pooled)', '0.552 (pooled)', 'Velasco (35), 8-60 d, with REVISE II (40), 29-60 d'], ['Pooled (base case)', 'AAP+CRP', '0.962 (pooled)', '0.436 (pooled)', 'Burstein (9), Montreal 8-60 d, with REVISE II (40), 29-60 d'],
      ['Pooled (base case)', 'PECARN', '0.945 (pooled)', '0.499 (pooled)', 'Velasco (35), Burstein (9), Aronson (38), Orfanos (39)'], ['Pooled (base case)', 'Step-by-Step', '0.917 (pooled)', '0.543 (pooled)', 'Velasco (35), Eraslan (36)'], ['Pooled (base case)', 'Rochester', '0.816 (pooled)', '0.445 (pooled)', 'Gomez (6), single cohort'],
      ['REVISE II 29-60 d', 'AAP+PCT', ratio(97, 105), ratio(4225, 6665), 'Yankova (40), PCT and neutrophil pathway'], ['REVISE II 29-60 d', 'AAP+CRP', ratio(113, 118), ratio(2616, 7131), 'Yankova (40), temperature, neutrophil (>4,000 per mm3) and CRP pathway'],
      ['Individual cohorts', 'AAP+PCT', ratio(50, 57), ratio(704, 1507), 'Velasco (35), counts as coded in the cost-utility model (22); not re-verified'], ['Individual cohorts', 'AAP+CRP', ratio(77, 78), ratio(989, 1949), 'Specificity: Montreal cohort (9), 50.7%. Sensitivity 77/78: origin not traceable (the Montreal cohort reports 38 of 38, sensitivity 100%); hard-coded in the cost-utility code and kept as the base value of this set pending a decision of the author'],
      ['Individual cohorts, sensitivity scenario', 'AAP+CRP', ratio(38, 38), ratio(989, 1949), 'Sensitivity scenario: published count of the Montreal cohort (9), 38 of 38 IBI detected; results in Table S8'],
      ['Individual cohorts, sensitivity scenario', 'AAP+CRP', ratio(38, 39), ratio(989, 1949), 'Sensitivity scenario: 38 of 38 with a continuity correction (one added false negative), 0.974; results in Table S8']]
add(id='Table S12', panel='A. Accuracy inputs by accuracy set (sensitivity and specificity for invasive bacterial infection)', title='Diagnostic-accuracy inputs by accuracy set and cohort characteristics', csv='TableS12A_accuracy_sets.csv', header=['Accuracy set', 'Strategy', 'Sensitivity (true positives / infants with IBI)', 'Specificity (true negatives / infants without IBI)', 'Source'], rows=AS, widths=[.15, .11, .2, .2, .34],
    note='In the alternative sets only AAP+PCT and AAP+CRP change; all other strategies keep the pooled values. Each alternative set changes the sensitivity and the specificity together, so differences in missed IBI between sets arise from sensitivity and differences in hospitalizations from specificity. The specificity counts of AAP+CRP in the REVISE II set are 2,616/7,131 (0.367; 7,249 infants and 118 with IBI in the source, specificity 36.7%; the source gives the percentage and the totals, and the count of true negatives is derived from them). The model code was run with 872/2,377 (the same point value), which is not the sample size of the source; the REVISE II scenarios report point values only, with no probabilistic interval, so no result of this manuscript depends on that sample size. The 38/38 and 38/39 rows are sensitivity scenarios for the individual-cohort set of AAP+CRP and do not replace the base value. The origin of the sensitivity of 77/78 assigned to AAP+CRP in the individual-cohort set could not be traced to a publication, to the data notes of this project or to the supplement of the cost-utility analysis [AUTHOR TO COMPLETE]. IBI, invasive bacterial infection.')
CO = [['Velasco (35)', '8-90 days (29-60 days analyzed)', '2,411', '76 (3.0%)', 'Step-by-Step; PECARN; AAP+PCT; prevalence', 'Per-cohort true positives, false negatives, true negatives and false positives [AUTHOR TO COMPLETE]'],
      ['Eraslan (36)', '28-90 days', '381', '9', 'Step-by-Step', '291 infants with procalcitonin [AUTHOR TO COMPLETE: counts]'],
      ['Burstein 2026 (37)', 'Up to 28 days', '[AUTHOR TO COMPLETE]', '[AUTHOR TO COMPLETE]', 'Not listed in the PECARN pool (outside the age range)', 'Sensitivity 94.2%, specificity 41.6% in the abstract'],
      ['Aronson 2025 (38)', '61-90 days', '4,952 (1,207 with PCT and ANC)', '100 (27 in the PECARN rule analysis)', 'PECARN pool', 'Outside the 29-60 day range; PECARN sensitivity 100%, specificity 49.7%; a sensitivity analysis without this cohort was not possible because per-cohort counts are not stored [AUTHOR TO COMPLETE]'],
      ['Orfanos (39)', 'Up to 60 days', '[AUTHOR TO COMPLETE]', '[AUTHOR TO COMPLETE]', 'PECARN pool', 'Sensitivity 96.6%, specificity 61.9% for serious bacterial infection in a Swedish subcohort'],
      ['Burstein 2025 (9), Montreal', '8-60 days', '1,987', '38 (1.9%)', 'AAP+CRP; PECARN pool', 'Neutrophil threshold up to 5,200 per mm3, no missed IBI, specificity 50.7%; the article studies pathways without procalcitonin, so its contribution to the PECARN pool [AUTHOR TO COMPLETE: explain]'],
      ['Yankova (40), REVISE II', '29-60 days', '6,770 and 7,249 in the two pathways', '105 (PCT pathway); 118 (CRP pathway)', 'AAP+PCT; AAP+CRP', 'CRP pathway: neutrophil threshold >4,000 per mm3; erratum PMID 40562411 not read [AUTHOR TO COMPLETE]'],
      ['Gomez (6)', 'Up to 90 days', '2,185', '87', 'Rochester', 'Step-by-Step validation cohort; Rochester sensitivity 0.816 comes from this single cohort']]
add(id='Table S12', panel='B. Cohorts contributing to the accuracy inputs', title=None, csv='TableS12B_cohorts.csv', header=['Cohort', 'Age range', 'Infants (n)', 'Infants with IBI (n)', 'Used for', 'Thresholds and per-cohort counts'], rows=CO, widths=[.13, .12, .1, .1, .17, .38],
    note='Figures come from the abstracts and, for refs. 38 and 40, from the full texts read during verification; per-cohort true positives, false negatives, true negatives and false positives were not stored in the project files and are marked for the author. IBI, invasive bacterial infection.')
# S13 desglose por categoria
BR = RP.breakdown(); KEY = {'AAP+PCT': 'AAP con PCT', 'AAP+PCR': 'AAP con PCR', 'PECARN': 'PECARN', 'Step-by-Step': 'Step-by-Step', 'Rochester': 'Rochester'}
CT = RP.CATS; rsb = []
for lab, k in [('Treat-all', 'Tratar a todos')] + [(EN[a], KEY[a]) for a in ['Rochester', 'Step-by-Step', 'PECARN', 'AAP+PCR', 'AAP+PCT']]:
    v = BR[k]; tot = sum(v.values()); rsb.append([lab] + [fm(v[c] / K) for c in CT] + [fm(tot / K), fm(100 * v[CT[1]] / tot, 0) + '%'])
d_ = {c: BR['Tratar a todos'][c] - BR['AAP con PCT'][c] for c in CT}; dt_ = sum(d_.values())
rsb.append(['Treat-all minus AAP+PCT'] + [fm(d_[c] / K) for c in CT] + [fm(dt_ / K), '—'])
add(id='Table S13', panel='A. Expected cost per 1,000 infants by category (full adoption, one annual cohort)', title='Expected cost by category and totals by scenario', csv='TableS13A_cost_by_category.csv', header=['Strategy'] + [c + ' (thousand 2026 USD)' for c in CT] + ['Total (thousand 2026 USD)', 'Share of bed-days'], rows=rsb, widths=[.14, .12, .11, .1, .1, .13, .11, .1, .09],
    note='Base-case deterministic values per 1,000 infants managed with each strategy, undiscounted, in thousand 2026 US dollars: costs of the first visit and its consequences plus the medical cost of sequelae over the first 5 years. The categories sum to the total of the model (checked against the model output). Bed-days include ward, intensive care and daily fees; the sequelae column is a 5-year flow and differs slightly from the flows counted within the BIA horizon. Antibiotics: 3 vials per day at USD ' + usd_(M2.BASE['vial']) + ' per vial. The last row is the difference counted in the full-adoption scenario (approximately USD ' + fm(sel('AAP+PCT', 'plena', 'anio indice')[C] / K, 1) + ' thousand in Table S6, which counts sequelae only within the horizon).')
tot_rows = []
for ad, adl in [('lenta', 'Slow'), ('media', 'Medium'), ('rapida', 'Rapid'), ('plena', 'Full')]:
    for h in (['1', '3', '5'] if ad != 'plena' else ['anio indice']):
        r = sel('AAP+PCT', ad, h)
        tot_rows.append([adl, 'Index year' if h == 'anio indice' else h, fm(r['costo_cop_TratarATodos'] / K), fm(r['costo_cop_escenario_con_alternativa'] / K), fm(r[C] / K)])
add(id='Table S13', panel='B. Total expenditure by adoption scenario and horizon, AAP+PCT (per annual cohorts of 1,000 infants, pooled accuracy estimates, original mortality)', title=None, csv='TableS13B_totals_AAP_PCT.csv', header=['Adoption', 'Horizon (years)', 'Treat-all total, thousand 2026 USD', 'With transition to AAP+PCT, thousand 2026 USD', 'Difference (Treat-all minus AAP+PCT), thousand 2026 USD'], rows=tot_rows, widths=[.18, .15, .22, .23, .22],
    note='Totals are cumulative across the annual cohorts of the horizon (3 cohorts at 3 years) and include sequelae costs falling within the horizon. The difference equals the cost column of Table S6.')
rows_t = []
for al in ALT:
    r = sel(al); rows_t.append([EN[al], fm(r['costo_cop_TratarATodos'] / K), fm(r['costo_cop_escenario_con_alternativa'] / K), fm(r[C] / K)])
add(id='Table S13', panel='C. Total expenditure by alternative, 3 years, medium adoption', title=None, csv='TableS13C_totals_alternatives.csv', header=['Alternative', 'Treat-all total, thousand 2026 USD', 'With transition to the alternative, thousand 2026 USD', 'Difference, thousand 2026 USD'], rows=rows_t, widths=[.25, .25, .27, .23],
    note='Pooled accuracy estimates, original mortality scenario, cumulative over three annual cohorts of 1,000 infants.')
# S1 busquedas PubMed (CSV generado desde el texto)
_s1 = pd.read_csv(os.path.join(H, 'searches_input.csv'), dtype=str, encoding='utf-8-sig').fillna('')
add(id='Table S1', panel=None, title='PubMed searches for budget impact analyses and cost studies of risk-stratification strategies, the AAP guideline or procalcitonin in febrile infants', csv='TableS1_pubmed_searches.csv', header=list(_s1.columns), rows=_s1.values.tolist(), widths=[.05, .45, .08, .42],
    note='Searches run on 14 December 2026 in PubMed without date or language limits. Records is the number of records returned. None of the records was a budget impact analysis of risk-stratification strategies, the AAP guideline or procalcitonin in febrile infants. AAP, American Academy of Pediatrics; CRP, C-reactive protein.')
SMAP = _json.load(open(os.path.join(H, 'supp_map.json')))   # etiqueta interna -> numero final por orden de primera aparicion
def _rn(x):
    if isinstance(x, str):
        x = _re.sub(r'(Table|Figure) S(\d+)', lambda m: m.group(1) + ' S' + str(SMAP[m.group(1) + ' S' + m.group(2)]), x)
        return _re.sub(r'^TableS(\d+)', lambda m: 'TableS' + str(SMAP['Table S' + m.group(1)]), x)
    if isinstance(x, list): return [_rn(y) for y in x]
    if isinstance(x, tuple): return tuple(_rn(y) for y in x)
    return x
for t in T:
    for k in ('id', 'title', 'panel', 'note', 'header', 'rows', 'csv', 'group'): t[k] = _rn(t.get(k))
_key = lambda t: (0, 0) if not t['id'].startswith('Table S') else (1, int(t['id'].split('S')[1]))
for t in T:
    if any('2026 USD' in h for h in t['header']) and FX not in t['note']: t['note'] = t['note'] + ' ' + FX
T.sort(key=_key)
# ---------------- salida CSV
for t in T:
    pd.DataFrame(t['rows'], columns=[(DIFF + ' | ' + h if t.get('group') and i >= 1 and h not in ('Adoption', 'Horizon (years)', 'Year', 'Alternative', 'Population scenario', 'Eligible infants per year (assumed)', 'Low value', 'High value', 'Remark') and not h.startswith('PCT price') else h) if t.get('group') and t['group'][1] == DIFF else h for i, h in enumerate(t['header'])]).to_csv(os.path.join(OUT, t['csv']), index=False, encoding='utf-8-sig')
# ---------------- DOCX
doc = Document(); sec = doc.sections[0]; sec.orientation = WD_ORIENT.LANDSCAPE; sec.page_width, sec.page_height = Inches(11), Inches(8.5)
for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'): setattr(sec, m, Inches(0.7))
st = doc.styles['Normal']; st.font.name = 'Times New Roman'; st.font.size = Pt(10); st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
def border(cell, **kw):
    tcPr = cell._tc.get_or_add_tcPr(); b = OxmlElement('w:tcBorders')
    for e, v in kw.items():
        x = OxmlElement('w:' + e); x.set(qn('w:val'), 'single'); x.set(qn('w:sz'), str(v)); x.set(qn('w:color'), '000000'); b.append(x)
    tcPr.append(b)
def para(txt, size, bold=False, italic=False, after=2):
    p = doc.add_paragraph(); r = p.add_run(txt); r.font.size = Pt(size); r.bold = bold; r.italic = italic; p.paragraph_format.space_after = Pt(after); p.paragraph_format.space_before = Pt(0); return p
seen = set(); first = True
for t in T:
    if t['id'] not in seen:
        if not first: doc.add_page_break()
        first = False; seen.add(t['id'])
        p = doc.add_paragraph(); r = p.add_run(t['id'] + '. '); r.bold = True; r.font.size = Pt(10); r2 = p.add_run(t['title']); r2.font.size = Pt(10); p.paragraph_format.space_after = Pt(4)
    if t.get('panel'): para(t['panel'], 9, bold=True, after=3)
    nc = len(t['header']); tb = doc.add_table(rows=0, cols=nc); tb.autofit = False; W = 9.6
    def addrow(vals, bold=False):
        cells = tb.add_row().cells
        for i, v in enumerate(vals):
            cells[i].width = Inches(W * t['widths'][i]); c = cells[i].paragraphs[0]; c.paragraph_format.space_after = Pt(0); r = c.add_run(v); r.font.size = Pt(8); r.bold = bold
        return cells
    if t.get('group'):
        g = t['group']; cells = tb.add_row().cells
        cells[0].paragraphs[0].add_run(g[0] if False else '').font.size = Pt(8)
        m = cells[1].merge(cells[nc - 1]) if nc > 2 else cells[1]
        if g[0] in ('Alternative', 'Scenario', 'Parameter', 'PCT price (USD)'): pass
        rr_ = m.paragraphs[0].add_run(g[1]); rr_.bold = True; rr_.font.size = Pt(8); m.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        for c in cells[1:]: border(c, bottom=4)
        for c in cells: border(c, top=12)
    hc = addrow(t['header'], True)
    for c in hc: border(c, bottom=6, **({} if t.get('group') else {'top': 12}))
    for r in t['rows']: addrow(r)
    for c in tb.rows[-1].cells: border(c, bottom=12)
    for i, col in enumerate(tb.columns): col.width = Inches(W * t['widths'][i])
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tb._tbl.tblPr.append(lay)
    para(t['note'] if True else '', 8, after=8).paragraph_format.space_before = Pt(3)
doc.save(os.path.join(H, 'ms4_tablas_v2.docx')); print('ok', len(T), 'tablas')

import json; json.dump(T, open(os.path.join(OUT, 'specs.json'), 'w'), ensure_ascii=False)
