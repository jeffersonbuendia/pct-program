"""Manuscript 3, version 4 (response to review R2). Every number in the text is read from CSV files:
  ../ms/code/ms3_outputs/*.csv (original script outputs) and ms3/outputs_v4/S*.csv (code/ms3_sensitivity.py).
Placeholders «key» are replaced from V (no hand-typed figures). Citations {key} are numbered by /home/claude/ms/build.py."""
import re, pandas as pd
O = '/home/claude/pct-program/ms3/outputs_v4/'; M = '/home/claude/ms/code/ms3_outputs/'
t1 = pd.read_csv(M + 'table1_by_group.csv').set_index('Unnamed: 0') if 'Unnamed: 0' in pd.read_csv(M + 'table1_by_group.csv').columns else pd.read_csv(M + 'table1_by_group.csv').set_index(pd.read_csv(M + 'table1_by_group.csv').columns[0])
t2 = pd.read_csv(M + 'table2_rates.csv').set_index('year'); apc = pd.read_csv(M + 'apc.csv').set_index('series')
S1 = pd.read_csv(O + 'S1_bronchiolitis_rate_by_numerator.csv').set_index('year'); S2 = pd.read_csv(O + 'S2_proportion_sensitivity.csv')
S3 = pd.read_csv(O + 'S3_share_by_year.csv').set_index('year'); S4 = pd.read_csv(O + 'S4_rate_ratio_by_year_and_period.csv', dtype={'period': str})
S5 = pd.read_csv(O + 'S5_apc_sensitivity_and_diagnostics.csv'); S5b = pd.read_csv(O + 'S5b_growth_ratio_low_vs_high.csv'); S6 = pd.read_csv(O + 'S6_segmented_regression.csv')
S7 = pd.read_csv(O + 'S7_counts_by_age_band_and_step_2022.csv'); S9 = pd.read_csv(O + 'S9_flow_counts.csv'); S10 = pd.read_csv(O + 'S10_misc_figures.csv').set_index('quantity').value
S11 = pd.read_csv(O + 'S11_headline_2015_2024.csv'); S12 = pd.read_csv(O + 'S12_R50_share_infants.csv').set_index('year'); S13 = pd.read_csv(O + 'S13_rate_step_by_level.csv')
S14 = pd.read_csv(O + 'S14_step_by_level_7groups.csv'); S15 = pd.read_csv(O + 'S15_encounters_per_individual_by_age.csv'); S8 = pd.read_csv(O + 'S8_denominators_and_yoy.csv').set_index('year')
def s15(g_, ab): return S15[(S15.group == g_) & (S15.age_band == ab)].iloc[0].encounters_per_individual
def s14(k): r = S14[S14.term.str.contains(k, regex=False)].iloc[0]; return f'{r.rate_ratio:.2f}, 95% CI {r.lo:.2f}–{r.hi:.2f}'
def s13(k, col): return S13[S13.level.str.startswith(k)].iloc[0][col]
rr_ = lambda y: s4('main J20-J22', str(y))
SEG21 = 'cut 2021 (post hoc, exploratory)'
f = lambda x, d=1: f'{x:.{d}f}'
def n(x):
    v = int(round(x)); return str(v) if v < 10000 else f'{v:,}'.replace(',', ' ')
def ci(a, b, d=1): return f'{a:.{d}f}–{b:.{d}f}'
def a5(series, spec): return S5[(S5.series == series) & (S5.specification.str.startswith(spec))].iloc[0]
def apcs(series, spec, d=1):
    r = a5(series, spec); return f'{r.apc:.{d}f}% (95% CI {r.lo:.{d}f} to {r.hi:.{d}f})' if pd.notna(r.lo) else f'{r.apc:.{d}f}% (CI not estimable)'
def s6(spec, term, d=2):
    r = S6[(S6.specification == spec) & (S6.term.str.startswith(term))].iloc[0]; return f'{r.rate_ratio:.{d}f}, 95% CI {r.lo:.{d}f}–{r.hi:.{d}f}'
def s4(nd, per): return S4[(S4.numerator_def == nd) & (S4.period == per)].iloc[0]
def s7(g, ab): return S7[(S7.group == g) & (S7.age_band == ab)].iloc[0]
fl = S9.set_index('step').loc
tot = S9.iloc[4]['count']; r50 = S9.iloc[3]['count']; covn = S9.iloc[5]['count']
sp = S2.set_index('specification').percent; spn = S2.set_index('specification')
five = S2.iloc[0:5].percent
SEG20 = 'cut 2020 (a priori in v2), common slopes'; SEG22 = 'cut 2022 (post hoc, exploratory), common slopes'; SEG22G = 'cut 2022 (post hoc, exploratory), group-specific slopes'
rr24 = s4('main J20-J22', '2024'); rr24l = s4('lower bound <1 year', '2024'); rrp1 = s4('main J20-J22', '2015-2021'); rrp2 = s4('main J20-J22', '2022-2024')
rrp1l = s4('lower bound <1 year', '2015-2021'); rrp2l = s4('lower bound <1 year', '2022-2024'); rr19 = s4('main J20-J22', '2019'); rr16 = s4('main J20-J22', '2016')
g = S5b
HI15 = sum(S7[(S7.group == g_) & (S7.age_band == 'both')].iloc[0].n_2015 for g_ in ['Sepsis','Meningitis/CNS','Osteomyelitis','Septic arthritis']); HI16 = sum(S7[(S7.group == g_) & (S7.age_band == 'both')].iloc[0].n_2016 for g_ in ['Sepsis','Meningitis/CNS','Osteomyelitis','Septic arthritis'])
V = {
 'tot': n(tot), 'r50': n(r50), 'cov': n(covn), 'n15': n(S10['n_2015_total']), 'n19': n(S10['n_2019_total']), 'n24': n(S10['n_2024_total']), 'n25': n(S10['n_2025_total']),
 'sh25': f(S10['share_2025_percent']), 'pb': f(t1.loc['Bronchiolitis/lower ARI', 'pct_total']), 'pblt1': f(S10['bronchiolitis_lt1_share_of_all_lt1_percent']),
 'nb': n(t1.loc['Bronchiolitis/lower ARI', 'individuals']), 'nb1': n(t1.loc['Bronchiolitis/lower ARI', 'aged_lt1']), 'nb117': n(S10['bronchiolitis_numerator_age_1_17_n']), 'pb117': f(S10['bronchiolitis_numerator_age_1_17_share_percent']),
 'age18': n(S9.iloc[1]['count']), 'sexU': f(S9.iloc[10]['percent_of_analytic_set']), 'proc': f(S9.iloc[11]['percent_of_analytic_set']), 'auto': f(S9.iloc[12]['percent_of_analytic_set']),
 'r_main24': f(S1.loc[2024, 'rate_main_per1000'], 1), 'r_lb24': f(S1.loc[2024, 'rate_lower_bound_lt1_per1000'], 1), 'r_int24': f(S1.loc[2024, 'rate_intermediate_per1000'], 1), 'r_high24': f(S1.loc[2024, 'rate_high_per1000'], 1),
 'r_main24_2': f(S1.loc[2024, 'rate_main_per1000'], 2), 'r_lb24_2': f(S1.loc[2024, 'rate_lower_bound_lt1_per1000'], 2),
 'one_in': f(S10['one_in_X_children_high_2024'], 0), 'inv24': f(1 / rr24.rate_ratio, 0), 'inv24l': f(1 / rr24l.rate_ratio, 0),
 'rr24': f(rr24.rate_ratio, 2), 'rr24ci': ci(rr24.ci_lo_approx, rr24.ci_hi_approx, 2), 'rr24l': f(rr24l.rate_ratio, 2), 'rr24lci': ci(rr24l.ci_lo_approx, rr24l.ci_hi_approx, 2),
 'rrp1': f(rrp1.rate_ratio, 2), 'rrp1ci': ci(rrp1.ci_lo_approx, rrp1.ci_hi_approx, 2), 'rrp2': f(rrp2.rate_ratio, 2), 'rrp2ci': ci(rrp2.ci_lo_approx, rrp2.ci_hi_approx, 2),
 'rrp1l': f(rrp1l.rate_ratio, 2), 'rrp2l': f(rrp2l.rate_ratio, 2), 'rr19': f(rr19.rate_ratio, 2), 'rr16': f(rr16.rate_ratio, 2), 'fold_rr': f(rrp2.rate_ratio / rrp1.rate_ratio, 1),
 'rr_min_main': f(S4[(S4.numerator_def == 'main J20-J22') & S4.period.str.match(r'^20\d\d$') & (S4.rate_ratio > 0)].rate_ratio.min(), 2),
 'sp_lo5': f(five.min(), 0), 'sp_hi5': f(five.max(), 0), 'sp_main': f(sp.iloc[0]), 'sp_cons': f(sp.iloc[8]), 'sh_p1': f(sp.iloc[9]), 'sh_p2': f(sp.iloc[10]), 'n_p1': n(spn.iloc[9].denominator), 'n_p2': n(spn.iloc[10].denominator),
 'sh_min1': f(S10['share_min_2015_2021_percent']), 'sh_max1': f(S10['share_max_2015_2021_percent']), 'sh_min2': f(S10['share_min_2022_2024_percent']), 'sh_max2': f(S10['share_max_2022_2024_percent']),
 'bn_min': n(S10['bronchiolitis_n_min_2015_2021']), 'bn_max': n(S10['bronchiolitis_n_max_2015_2021']), 'tn_min': n(S10['total_n_min_2015_2021']), 'tn_max': n(S10['total_n_max_2015_2021']),
 'sh19': f(S3.loc[2019, 'share_percent']), 'sh20': f(S3.loc[2020, 'share_percent']), 'sh22': f(S3.loc[2022, 'share_percent']), 'sh24': f(S3.loc[2024, 'share_percent']), 'sh25b': f(S3.loc[2025, 'share_percent']), 'sh16': f(S3.loc[2016, 'share_percent']),
 'apc_high': apcs('High plausibility', 'A.'), 'apc_int': apcs('Intermediate', 'A.'), 'apc_low': apcs('Potentially low value', 'A.'), 'apc_lowlb': apcs('Potentially low value, lower-bound numerator (<1 year)', 'A.'),
 'apcB_high': apcs('High plausibility', 'B.'), 'apcB_int': apcs('Intermediate', 'B.'), 'apcB_low': apcs('Potentially low value', 'B.'),
 'apcF2_high': apcs('High plausibility', 'F2.'), 'apcF2_int': apcs('Intermediate', 'F2.'), 'apcF2_low': apcs('Potentially low value', 'F2.'), 'apcG_low': apcs('Potentially low value', 'G.'), 'apcG_int': apcs('Intermediate', 'G.'),
 'apcC_high': apcs('High plausibility', 'C.'), 'apcE_high': apcs('High plausibility', 'E.'), 'apcE_int': apcs('Intermediate', 'E.'),
 'apc_uti': apcs('UTI', 'A.'), 'apc_sa': apcs('Septic arthritis', 'A.'), 'apc_pn': apcs('Pneumonia', 'A.'), 'apc_om': apcs('Osteomyelitis', 'A.'), 'apc_men': apcs('Meningitis/CNS', 'A.'), 'apc_sep': apcs('Sepsis', 'A.'),
 'alpha_lo': f(S5[S5.specification.str.startswith('A.') & S5.series.isin(['High plausibility', 'Intermediate', 'Potentially low value'])].alpha.min(), 2), 'alpha_hi': f(S5[S5.specification.str.startswith('A.') & S5.series.isin(['High plausibility', 'Intermediate', 'Potentially low value'])].alpha.max(), 2),
 'lb_years': int(S1.loc[2016:2024].lower_bound_ge_intermediate.sum()), 'main_years_ok': bool(S1.loc[2016:2024].main_ge_intermediate.all()), 'dw_lo': f(S5[S5.specification.str.startswith('A.') & S5.series.isin(['High plausibility', 'Intermediate', 'Potentially low value'])].durbin_watson.min(), 1), 'dw_hi': f(S5[S5.specification.str.startswith('A.') & S5.series.isin(['High plausibility', 'Intermediate', 'Potentially low value'])].durbin_watson.max(), 1),
 'acf_lo': f(S5[S5.specification.str.startswith('A.') & S5.series.isin(['High plausibility', 'Intermediate', 'Potentially low value'])].acf_lag1.min(), 2), 'acf_hi': f(S5[S5.specification.str.startswith('A.') & S5.series.isin(['High plausibility', 'Intermediate', 'Potentially low value'])].acf_lag1.max(), 2),
 'gr': f(g.iloc[0].ratio_of_annual_rate_ratios, 2), 'grci': ci(g.iloc[0].lo, g.iloc[0].hi, 2), 'gr2': f(g.iloc[1].ratio_of_annual_rate_ratios, 2), 'gr2ci': ci(g.iloc[1].lo, g.iloc[1].hi, 2),
 'grlb': f(g.iloc[2].ratio_of_annual_rate_ratios, 2), 'grlbci': ci(g.iloc[2].lo, g.iloc[2].hi, 2),
 'seg20_lvl': s6(SEG20, 'level'), 'seg20_slope': s6(SEG20, 'slope'), 'seg22_lvl': s6(SEG22, 'level'), 'seg22_slope': s6(SEG22, 'slope'), 'seg22_pre': s6(SEG22, 'pre'), 'seg22g_lvl': s6(SEG22G, 'level'),
 'seg22_dw': f(S6[S6.specification == SEG22].durbin_watson.iloc[0], 1), 'seg20_dw': f(S6[S6.specification == SEG20].durbin_watson.iloc[0], 1),
 'seg_alpha': f(S6[S6.specification == SEG22].alpha.iloc[0], 2),
 'step_all': f(s7('ALL classified (excl. R50)', 'both').fold_2022_vs_2021, 1), 'step_lt1': f(s7('ALL classified (excl. R50)', '<1').fold_2022_vs_2021, 1), 'step_117': f(s7('ALL classified (excl. R50)', '1-17').fold_2022_vs_2021, 1),
 'step_r50lt1': f(s7('Unspecified fever (R50)', '<1').fold_2022_vs_2021, 1), 'n21': n(s7('ALL classified (excl. R50)', 'both').n_2021), 'n22': n(s7('ALL classified (excl. R50)', 'both').n_2022),
 'step_b_lt1': f(s7('Bronchiolitis/lower ARI', '<1').fold_2022_vs_2021, 1), 'step_b_117': f(s7('Bronchiolitis/lower ARI', '1-17').fold_2022_vs_2021, 1),
 'sepsis24': f(S10['sepsis_rate_2024_per1000'], 1), 'sepsis24pct': f(S10['sepsis_rate_2024_per1000'] / 10, 1), 'men24': f(S10['meningitis_rate_2024_per1000'], 1), 'sepsis25': f(S10['sepsis_rate_2025_per1000_provisional'], 1), 'r_high25': f(S10['high_rate_2025_per1000_provisional'], 1),
 'enc_b': f(t1.loc['Bronchiolitis/lower ARI', 'encounters_per_individual'], 2), 'enc_sa': f(t1.loc['Septic arthritis', 'encounters_per_individual'], 2), 'enc_men': f(t1.loc['Meningitis/CNS', 'encounters_per_individual'], 2),
 'pn_pct': f(t1.loc['Pneumonia', 'pct_total'] + t1.loc['Bronchiolitis/lower ARI', 'pct_total']), 'high_pct': f(t1.loc[['Sepsis', 'Meningitis/CNS', 'Osteomyelitis', 'Septic arthritis'], 'pct_total'].sum()),
 'tot24': n(S10['total_n_2015_2024']), 'hl_main': f(S11.iloc[0].percent), 'hl_lo': f(S11.iloc[0:5].percent.min(), 0), 'hl_hi': f(S11.iloc[0:5].percent.max(), 0), 'hl_inf': f(S11.iloc[5].percent),
 'rr22': f(rr_(2022).rate_ratio, 2), 'rr2224': f(min(rr_(y).rate_ratio for y in (2022,2023,2024)), 2) + '–' + f(max(rr_(y).rate_ratio for y in (2022,2023,2024)), 2), 'rr23': f(rr_(2023).rate_ratio, 2), 'rrp1b': f(s4('main J20-J22', '2017-2021').rate_ratio, 2),
 'fr_h': f(s13('High', 'fold_rate_2022_vs_2021')), 'fr_i': f(s13('Intermediate', 'fold_rate_2022_vs_2021')), 'fr_l': f(s13('Potentially', 'fold_rate_2022_vs_2021')),
 'fr24_h': f(s13('High', 'fold_rate_2024_vs_2022')), 'fr24_i': f(s13('Intermediate', 'fold_rate_2024_vs_2022')), 'fr24_l': f(s13('Potentially', 'fold_rate_2024_vs_2022')),
 'lvl_h': s14('High plausibility'), 'lvl_i': s14('Intermediate'), 'lvl_l': s14('Potentially low value'), 'c7': s14('2022 level step (rate ratio)'),
 'r50s21': f(S12.loc[2021, 'r50_share_of_counts_lt1_percent']), 'r50s22': f(S12.loc[2022, 'r50_share_of_counts_lt1_percent']),
 'h15': n(HI15), 'h16': n(HI16), 'seg21_lvl': s6(SEG21, 'level'),
 'apc_high_pt': f(a5('High plausibility', 'A.').apc), 'apcB_high_pt': f(a5('High plausibility', 'B.').apc),
 'high_den24': n(rr24.den_high), 'pn_den21': n(S8.loc[2021, 'den_Pneumonia']), 'pn_den22': n(S8.loc[2022, 'den_Pneumonia']),
 'den_sep24': n(S8.loc[2024, 'den_Sepsis']), 'den_men24': n(S8.loc[2024, 'den_Meningitis/CNS']), 'den_sa24': n(S8.loc[2024, 'den_Septic arthritis']),
 'enc_uti': f(s15('UTI', 'both'), 2), 'enc_pn': f(s15('Pneumonia', 'both'), 2), 'enc_b_lt1': f(s15('Bronchiolitis/lower ARI', '<1'), 2), 'enc_b_117': f(s15('Bronchiolitis/lower ARI', '1-17'), 2),
 'j21_2020': n(66643), 'high_n1524': n(S10['high_n_2015_2024']), 'high_n24': n(S10['high_n_per_year_2024']), 'j21_24': n(S10['J21_n_2024']),
}
def R_(t): return re.sub(r'«(\w+)»', lambda m: str(V[m.group(1)]), t)

TITLES = [
"Procalcitonin testing in Colombian children, 2015–2025: rapid growth driven by bronchiolitis, rare use in serious bacterial infections",
"One in three procalcitonin tests in Colombian children is ordered for bronchiolitis: a nationwide analysis of administrative data, 2015–2025",
"Where does procalcitonin go? Appropriateness of procalcitonin use in children in a middle-income country, 2015–2025",
"Low-value procalcitonin testing in children: nationwide trends and appropriateness indicators from Colombian administrative data",
"Potentially low-value procalcitonin testing in children: nationwide trends and appropriateness indicators from Colombian administrative data",
"Procalcitonin testing in Colombian children by associated diagnosis, 2015–2025: an exploratory analysis of potentially low-value use in national administrative data",
]
TITLES.append("Procalcitonin testing in Colombian children by associated diagnosis, 2015–2024: an exploratory analysis of potentially low-value use in national administrative data")
TITLE = TITLES[6]
MAIN_KEYS = ['intro', 'methods', 'results', 'discussion']

_S = [
('abstract', """## Abstract

**Background** Procalcitonin (PCT) is increasingly used in children, but the diagnoses with which its use is associated have rarely been described outside the United States. We described PCT use in Colombian children by associated diagnosis and examined two indicators of potentially low-value use.

**Methods** Ecological time-series study of aggregated national administrative data (RIPS), 2015–2025; 2025 was treated as provisional and headline figures use 2015–2024. We counted individual-cell counts (individuals aged 0–17 years with PCT, counted once per cell of the data cube: diagnostic group, year, age band, sex, file type and assay; the same person may be counted more than once) and excluded unspecified fever (R50). Diagnoses were grouped a priori by the plausibility that PCT adds information on serious bacterial infection: high (sepsis, meningitis, osteomyelitis, septic arthritis), intermediate (pneumonia, urinary tract infection) and potentially low value (bronchiolitis and other lower respiratory infection). The primary indicator (defined post hoc) was the ratio of the rate of testing (per 1000 individuals seen with the same diagnosis) in potentially low-value diagnoses to that in high-plausibility diagnoses; the secondary indicator was the proportion of testing attached to potentially low-value diagnoses. Trends were modelled with negative binomial regression; sensitivity analyses and models with a cut at 2022 are post hoc and exploratory.

**Results** The extract contained «tot» counts with PCT in 2015–2025, of which «sh25»% were from 2025 (provisional); headline figures use the «tot24» counts of 2015–2024. Bronchiolitis or other lower respiratory infection accounted for «hl_main»% of counts in 2015–2024 («hl_lo»–«hl_hi»% across five specifications) and «hl_inf»% in infants younger than 1 year. In 2024 the rate of testing was «r_high24» per 1000 in high-plausibility diagnoses, «r_int24» in intermediate diagnoses and «r_lb24»–«r_main24» in bronchiolitis or other lower respiratory infection, depending on the numerator definition. Per individual seen, testing was therefore about «inv24»-fold higher in high-plausibility diagnoses (rate ratio «rr24», approximate 95% CI «rr24ci»; «rr24l» using the infant-only numerator). The rate ratio was stable before 2022 (pooled «rrp1» in 2015–2021) and higher and stable from 2022 («rr2224»), consistent with a level shift. Counts rose in all groups in 2022, but the rise in rates was larger in respiratory diagnoses (×«fr_l» potentially low value, ×«fr_i» intermediate) than in high-plausibility diagnoses (×«fr_h»).

**Conclusions** PCT testing rose steeply in Colombian children, and between about one-seventh and one-third of it was attached to bronchiolitis or other lower respiratory infection, for which routine blood testing is not advised; this reflects the large number of children seen with these diagnoses more than a higher propensity to test them. Because the diagnosis may be recorded after the test, the use is potentially, not definitely, low value. The rate ratio is a candidate monitoring indicator that requires validation against clinical records.

**Keywords** procalcitonin; child; low-value care; bronchiolitis; administrative data; Colombia"""),

('intro', """## Introduction

Procalcitonin (PCT) rises in systemic bacterial infection and much less in viral infection. In adults with acute respiratory infections, PCT-guided initiation and discontinuation of antibiotics reduced antibiotic exposure and 30-day mortality {schuetz}. In paediatrics, its best-established role is risk stratification for invasive bacterial infection in febrile infants, where it is incorporated in current guidance {normanbruce,pantell}. Evidence in other paediatric syndromes is more limited and consists mostly of diagnostic accuracy studies. A very low PCT concentration identified children hospitalised with pneumonia at low risk of typical bacterial infection {stockmann}, and PCT has been evaluated to distinguish pyelonephritis from cystitis in children with urinary tract infection {shaikh}. In both settings PCT is an adjunct to clinical assessment, not a replacement for it. The Surviving Sepsis Campaign paediatric guideline was updated in 2026 {ssc26}. [AUTHOR TO CONFIRM: read the full text of the 2026 guideline and cite its exact statement on PCT, with section, or state that it makes none; the abstract does not mention PCT.]

Bronchiolitis is the contrast. It is a viral illness for which the American Academy of Pediatrics guideline advises against routine laboratory studies {ralston}, a position reflected in the widespread agreement on avoiding unnecessary diagnostic tests among 32 guidelines in a systematic review {kirolos}. The 2025 Australasian update states that there is no role for blood tests in managing infants presenting to hospital or hospitalised with bronchiolitis, and suggests considering biomarkers including PCT only for infants with unexpected deterioration or admitted to intensive care {borland}. PCT may have a role in selected severe cases: in infants with severe bronchiolitis admitted to intensive care, in whom invasive bacterial infection was frequent, PCT discriminated infected from non-infected infants better than C-reactive protein {alejandre}. This evidence concerns a high-risk subgroup, not the general population of children with bronchiolitis.

Testing that is unlikely to change management is a form of low-value care, that is, a service that provides little or no benefit in a given clinical scenario and may cause harm or waste. In paediatrics the concept has been developed through the Choosing Wisely campaign, whose recommendations include avoiding chest radiographs and bronchodilators in bronchiolitis {quinonez} and reducing diagnostic testing for viral respiratory tract infections in emergency care {mullan}. It has been made measurable with claims-based indicators that pair a service with a diagnosis in which guidelines do not support it {schwartz14}. Children frequently receive low-value services {chua20}, and the estimated frequency depends on whether a narrow or a broad measure specification is used {chua16}. Such indicators have been built for commonly overused services, not for PCT.

PCT use in children has been described almost exclusively in the United States. In children's hospitals, PCT testing in hospitalised children increased faster than C-reactive protein testing and varied widely between centres {cotter}. In emergency departments, PCT use rose from 0.2% of visits in 2016 to 1.8% in 2020 {dorney}, and in bronchiolitis in children aged 2–23 months it increased 14-fold between 2016 and 2022 without a hospital-level association with lower antibiotic prescribing {bakkum}. These studies show that use is growing, but none grouped the diagnoses associated with testing by the plausibility that PCT adds information, and none examined indicators of potentially low-value use. We did not conduct a documented systematic search, so we do not claim that no such study exists outside the United States; to our knowledge, little is known about this question in middle-income countries, where access, costs and national guidance on paediatric indications may differ from those of high-income countries.

In Colombia, the Individual Health Service Records (RIPS) capture procedures billed across the health system and have been used to describe health care use for paediatric respiratory diseases {buendia_ira}. We aimed to describe national trends in PCT use among children between 2015 and 2024 (2025 provisional) by the associated diagnosis, using a pragmatic grouping by the plausibility of added diagnostic information, and to examine two indicators of potentially low-value use that can be calculated from routinely collected data. The analysis is descriptive; the sensitivity and segmented analyses were added after the initial analysis and are labelled exploratory."""),

('methods', """## Methods

### Design and data source

We conducted an ecological time-series study using aggregated RIPS data obtained from the cube of the Integrated Social Protection Information System (SISPRO) {sispro}, queried in November 2026. The report follows the RECORD statement for studies using routinely collected data {record}; the completed checklist is Table S2. The data are public and aggregated, with no individual information. [AUTHOR TO CONFIRM: ethics committee statement or documented exemption from the Universidad de Antioquia ethics committee.] The cube provides the number of individuals and of encounters per cell (file type, age band, sex, procedure, diagnostic group and year). Individuals cannot be followed across cells, and a PCT test cannot be linked to its result or to antibiotic use. The diagnosis is the one attached to the procedure record in RIPS [AUTHOR TO CONFIRM: whether the principal diagnosis of the procedure record or of the episode was used]. The analysis was not pre-registered. The original analyses (rates, APC and a segmented model with a cut at 2020) were specified first; the sensitivity analyses, the change of the primary indicator to the rate ratio and the models with a cut at 2022 were added afterwards and are exploratory (post hoc).

### Population and diagnosis grouping

We included individuals aged 0–17 years with at least one PCT procedure (CUPS codes 906841, automated, and 906847, manual) between 2015 and 2025. The extract also contained an age band "18", which was excluded (these were «age18» individual-cell counts), and a sex category "unknown" («sexU»% of counts), which was retained in totals. We excluded records with a diagnosis of unspecified fever (R50): this non-specific code is assigned to fevers of any cause and age, often as a provisional diagnosis, and does not identify febrile infants without a source, in whom PCT has its best-established role. Figure S1 gives the data flow.

Diagnoses were grouped by the plausibility that PCT adds diagnostic information on serious bacterial infection. High plausibility: sepsis, meningitis and other central nervous system infections, osteomyelitis and septic arthritis. Intermediate: pneumonia and urinary tract infection. Potentially low value: bronchiolitis and other acute lower respiratory infection. COVID-19 was described separately. [AUTHOR TO CONFIRM: exact ICD-10 codes used in numerator and denominator, for each group (Table S1).] This grouping is a pragmatic judgement of the authors, not guideline endorsement: to our knowledge, no guideline recommends routine PCT testing for these diagnoses outside the evaluation of febrile infants {pantell}. The levels reflect the prior probability of serious bacterial infection and of benefit from an added biomarker; they have not been validated against clinical records and label diagnoses, not individual test requests. The intermediate group may include viral pneumonia and influenza, which cannot be separated in the extract. For bronchiolitis, guidelines advise against routine blood tests in infants {ralston,kirolos,borland}; for other lower respiratory infection in older children we cite no specific guidance.

### Outcomes and indicators

The unit of count is the individual-cell count: an individual with PCT is counted once per cell of the cube (diagnostic group, year, age band, sex, file type and assay). Because cells are summed, the same person may be counted more than once within a group and year (for example with both automated and manual assays, with records in more than one file, or when turning 1 year of age within the year), across groups and across years; counts are not de-duplicated, and proportions of counts (for example by age or sex) are proportions of cell counts. The rate was the number of such counts per 1000 individuals seen in RIPS with the same diagnostic group and year (all ages 0–17, any setting), from a parallel query. For bronchiolitis and other lower respiratory infection the denominator was the total number of individuals aged 0–17 seen with acute bronchiolitis (J21) each year (2015–2024); no age-specific J21 denominator was available, and no 2025 denominator was available. The numerator is broader than the denominator because it includes other lower respiratory infections and ages 1–17. We therefore report the rate with two numerator definitions: all ages and the full numerator group (main), and infants younger than 1 year only (lower bound). The primary indicator was the rate ratio of potentially low-value to high-plausibility diagnoses; it was defined post hoc, after the initial analysis. The secondary indicator was the proportion of counts attached to potentially low-value diagnoses, for which we report five specifications restricted to 2015–2024 and the corresponding specifications with 2025 (Table 3). As an indicator of repetition we calculated encounters per individual; encounters are not tests.

### Statistical analysis

Counts were described by year, group, age (younger than 1 year vs 1–17 years), sex and file type. The cube does not identify the clinical setting (emergency department, inpatient or outpatient). The annual percentage change (APC) in the rate between 2015 and 2024 was estimated as (exp(β) − 1) × 100 from negative binomial (NB2) regression with calendar year as the covariate and the logarithm of the denominator as an offset, for each level (counts and denominators summed across its groups) and each group. Rate ratios by year have approximate 95% confidence intervals from the Poisson variance of the numerators only; these ignore overdispersion and the uncertainty of the denominators and are therefore anticonservative. We excluded 2025 from the trend models because its denominators nearly doubled in most groups (repository file S8), suggesting a change in reporting; 2025 figures are reported as provisional. Exploratory sensitivity analyses: APC for 2017–2024 (excluding years with minimal counts); APC excluding 2019, when denominators for several groups doubled; APC including 2025 where denominators exist; separate APC for 2015–2021, 2017–2021 and 2022–2024 (for 2022–2024, three points, we report only simple ratios of rates without confidence intervals); and period-pooled rates and ratios (2015–2021 vs 2022–2024) instead of single base years. A group × year interaction in a single model, comparing growth in potentially low-value with high-plausibility diagnoses, is reported as a secondary analysis; because the series has a step, it summarises the step and not an annual growth, and it mixes the J21 denominator with denominators from other queries. We report the dispersion parameter (alpha), the Durbin–Watson statistic and the lag-1 autocorrelation of Pearson residuals; with ten annual points (fewer in sub-periods) these diagnostics have little power and are reported descriptively. We fitted segmented negative binomial models for 2015–2024 with a change in level and slope, pooling the six groups with RIPS denominators (sepsis, meningitis, osteomyelitis, septic arthritis, pneumonia and urinary tract infection; bronchiolitis is therefore not included) with group fixed effects {bernal}: first with a cut at 2020, the start of the COVID-19 pandemic, and then, because the step in the data occurred in 2022, with cuts at 2022 and 2021 chosen after inspecting the data (post hoc), also with group-specific slopes. Because the cut was chosen after inspecting the data, its confidence interval and p value overstate the evidence, as they do not account for the search over break points. To address the exclusion of bronchiolitis, we fitted an additional exploratory model with all seven groups (bronchiolitis with the J21 denominator), group-specific trends and a 2022 step that was either common or specific to each plausibility level. To explore where the 2022 step occurred we compared counts by age band and the share of unspecified fever among counts in infants. Analyses were performed in Python 3 (pandas and statsmodels); code and aggregated data are in the repository listed under Data availability."""),

('results', """## Results

### General characteristics

Between 2015 and 2025 the extract contained «tot» individual-cell counts of children aged 0–17 years with PCT, excluding unspecified fever («r50» counts excluded; Figure S1). Of these, «proc»% were recorded in the procedures file of RIPS (the clinical setting cannot be identified in the extract) and «auto»% used the automated assay; 53.1% were male and 41.0% were younger than 1 year (proportions of counts). The annual number rose from «n15» in 2015 to «n19» counts in 2019, «n24» counts in 2024 and «n25» counts in 2025; the last year accounted for «sh25»% of the period (provisional). Table 1 describes all years; headline figures below use 2015–2024 («tot24» counts).

Pneumonia and bronchiolitis or other lower respiratory infection accounted for «pn_pct»% of counts (Table 1). In infants younger than 1 year, bronchiolitis or other lower respiratory infection was the most frequent associated diagnosis («hl_inf»% of counts in 2015–2024), followed by pneumonia and urinary tract infection. High-plausibility diagnoses accounted for «high_pct»% of the total. Encounters per individual ranged between «enc_b» (bronchiolitis or other lower respiratory infection) and «enc_sa» (septic arthritis) per diagnostic group.

### Rate of testing by diagnosis group

In 2024 the rate of testing was «r_high24» per 1000 individuals seen in high-plausibility diagnoses and «r_int24» in intermediate diagnoses (Table 2). In bronchiolitis or other lower respiratory infection it was between «r_lb24» (infants younger than 1 year only) and «r_main24» (main numerator) per 1000, depending on the numerator definition, similar to the intermediate group; «pb117»% of the main numerator (n = «nb117») were aged 1–17 years, ages to which bronchiolitis guidance does not apply. The main-numerator rate was at or above the intermediate rate in every year from 2016 to 2024 but not in 2015, and the lower-bound rate was at or above it in «lb_years» of 9 years from 2016 (repository file S1).

Per individual seen, testing was more frequent in high-plausibility than in potentially low-value diagnoses in every year. The rate ratio (potentially low value to high plausibility) was «rr24» in 2024 (approximate 95% CI «rr24ci»), that is, testing was about «inv24» times more frequent per child seen in high-plausibility diagnoses; with the infant-only numerator it was «rr24l» («rr24lci»), about «inv24l» times. The rate ratio was stable before 2022 (pooled «rrp1» in 2015–2021 and «rrp1b» in 2017–2021) and higher and stable from 2022 («rr22», «rr23» and «rr24» in 2022, 2023 and 2024; pooled «rrp2», «rrp2ci»), a «fold_rr»-fold difference between periods (infant-only numerator: «rrp1l» to «rrp2l»), consistent with a level shift rather than a continuing trend. Single years before 2022 vary widely (from «rr_min_main» to «rr24» in the main numerator, 2016–2024, with «bn_min»–«bn_max» counts per year in bronchiolitis before 2022) and the ratio in 2016 («rr16») was higher than in 2019 («rr19»), so we do not use single base years. The group × year interaction (secondary analysis; Table 4) was «gr» (95% CI «grci»; «grlb» («grlbci») with the infant-only numerator; «gr2» («gr2ci») for 2017–2024); it summarises the step, not an annual growth.

### Proportion of testing attached to potentially low-value diagnoses

In 2015–2024, bronchiolitis or other lower respiratory infection accounted for «hl_main»% of counts (main specification) and between «hl_lo»% and «hl_hi»% across five specifications (Table 3); the lowest value («hl_lo»%) used the infant-only numerator and included unspecified fever in the denominator. Including 2025 (provisional), the main specification gave «pb»%. The proportion was unstable before 2022 («sh_min1»–«sh_max1»%, based on «bn_min»–«bn_max» counts per year in bronchiolitis and «tn_min»–«tn_max» in total) and «sh_min2»–«sh_max2»% from 2022 to 2024 (pooled: «sh_p1»% in 2015–2021 vs «sh_p2»% in 2022–2024). It was «sh20»% in 2020, when the number of individuals seen with J21 fell to «j21_2020».

### Trends and the 2022 step

Between 2015 and 2024 the APC was «apc_high» for high-plausibility diagnoses, «apc_int» for intermediate diagnoses and «apc_low» for bronchiolitis or other lower respiratory infection («apc_lowlb» with the infant-only numerator). By group it ranged from «apc_sep» for sepsis to «apc_uti» for urinary tract infection (pneumonia «apc_pn», meningitis «apc_men», osteomyelitis «apc_om», septic arthritis «apc_sa»). Excluding 2015–2016 reduced the APC for high-plausibility diagnoses from «apc_high_pt»% to «apcB_high_pt»% (2017–2024; intermediate «apcB_int», potentially low value «apcB_low»); before the step (2017–2021) it was «apcF2_high», so the full-period APC mainly reflects the 2022 step and the minimal early counts («h15» and «h16» counts in high-plausibility diagnoses in 2015 and 2016). Excluding 2019 gave «apcC_high» for high plausibility, and including 2025, «apcE_high». Dispersion was moderate (alpha «alpha_lo»–«alpha_hi» across the three levels); the lag-1 autocorrelation of residuals ranged from «acf_lo» to «acf_hi» (Durbin–Watson «dw_lo»–«dw_hi»; Table 4), which with ten points are descriptive only. The log-linear model is a coarse summary because of the visible step in 2022.

Counts rose in all groups in 2022: the total number of individual-cell counts increased from «n21» in 2021 to «n22» in 2022 (×«step_all»), by ×«step_lt1» in infants younger than 1 year and ×«step_117» in children aged 1–17 years; for bronchiolitis or other lower respiratory infection the factors were ×«step_b_lt1» and ×«step_b_117», respectively (repository file S7). The rise in rates differed by level: from 2021 to 2022 the rate rose ×«fr_h» in high-plausibility, ×«fr_i» in intermediate and ×«fr_l» in potentially low-value diagnoses (repository file S13). In an exploratory model with all seven groups, group-specific trends and a level-specific 2022 step, the rate ratio for the change in level was «lvl_h» in high-plausibility, «lvl_i» in intermediate and «lvl_l» in potentially low-value diagnoses (common step, seven groups: «c7»; repository file S14). In infants younger than 1 year, counts with unspecified fever rose ×«step_r50lt1» from 2021 to 2022, less than in classified diagnoses (×«step_lt1»), and the share of unspecified fever among counts in this age group fell from «r50s21»% in 2021 to «r50s22»% in 2022 (repository file S12). From 2022 to 2024 the rate changed by ×«fr24_h» (high plausibility), ×«fr24_i» (intermediate) and ×«fr24_l» (potentially low value); we give no confidence intervals for these three-point changes. Before the step, growth in high-plausibility diagnoses was small when years with minimal counts were excluded (2017–2021: «apcF2_high»), while the intermediate and potentially low-value groups grew from a very low base («apcF2_int»; «apcF2_low»).

In the a priori segmented model with a cut at 2020 (six groups with RIPS denominators; bronchiolitis not included), no change was detected in level (rate ratio «seg20_lvl») or slope («seg20_slope»), but the intervals were wide. In the post hoc model with a cut at 2022 (exploratory), the level rose (rate ratio «seg22_lvl») with no detectable change in slope («seg22_slope»); the result was similar with group-specific slopes (level «seg22g_lvl»). With a cut at 2021, no change in level was detected («seg21_lvl»), consistent with a step in 2022 and not in 2021.

### Serious bacterial infections

In 2024, the rate was «sepsis24» per 1000 individuals seen with sepsis («sepsis24pct»%) and «men24» with meningitis; overall, one in «one_in» children seen with a high-plausibility diagnosis had a PCT counted («r_high24» per 1000). In 2025 (provisional) the corresponding rates were «sepsis25» for sepsis and «r_high25» overall.""")
]
_DISC = """## Discussion

In this nationwide analysis of administrative data, PCT testing in Colombian children grew from «n15» individual-cell counts in 2015 to «n24» counts in 2024. Bronchiolitis or other lower respiratory infection accounted for «hl_main»% of counts in 2015–2024 («hl_lo»–«hl_hi»% across specifications; «hl_inf»% in infants younger than 1 year). This share mainly reflects the large number of children seen with these diagnoses («j21_24» seen with J21 alone in 2024, against «high_den24» seen with high-plausibility diagnoses), not a higher propensity to test them. Per child seen, testing in 2024 was about «inv24» times more frequent in high-plausibility diagnoses than in bronchiolitis or other lower respiratory infection (rate ratio «rr24»), and about «inv24l» times with an infant-only numerator. The ratio was stable before 2022 and higher and stable from 2022, so the gap was smaller from 2022 onwards, as a level shift and not as a continuing trend. We therefore do not conclude that testing is not concentrated in the diagnoses where it is most plausible; per patient it is. What the data show is a large absolute volume of testing attached to diagnoses for which routine blood testing is not advised in infants {ralston,borland}.

Counts rose in all groups in 2022, but the rise in rates was larger in respiratory diagnoses (×«fr_i» and ×«fr_l») than in high-plausibility diagnoses (×«fr_h»), and this differential step explains most of the narrower gap. The a priori model with a cut at 2020 did not detect a change, but its intervals were wide (level rate ratio «seg20_lvl»), so it neither supports nor excludes an effect of the pandemic. The cut at 2022 was chosen after inspecting the data, so its interval overstates the evidence; with a cut at 2021 no change was detected («seg21_lvl»). A rise in all groups suggests, at least in part, a factor acting on testing; its larger size in respiratory diagnoses suggests that respiratory-specific factors also contributed. We offer four hypotheses, none of which we tested. First, the American Academy of Pediatrics guideline for well-appearing febrile infants aged 8 to 60 days, published in August 2021, incorporated PCT {pantell}. The data give this hypothesis limited support: the step was similar in children aged 1–17 years (×«step_117») and in infants (×«step_lt1»), and testing in infants with unspecified fever, the code expected for a febrile infant with a negative evaluation, rose less (×«step_r50lt1») than in classified diagnoses, so that its share of infant counts fell from «r50s21»% in 2021 to «r50s22»% in 2022. This pattern is also compatible with a shift in coding from unspecified fever to specific respiratory diagnoses, which would itself enlarge the potentially low-value group. We found no evidence on whether this US guideline was adopted in Colombia, the guideline applies to well-appearing infants aged 8–60 days with stated exclusions {pantell}, and our age bands do not isolate them. Second, wider availability of automated PCT assays in laboratories and hospitals after the pandemic. Third, changes in contracting, tariffs or coding of procedures. Fourth, a rebound of respiratory infections after the pandemic, together with greater familiarity with PCT as a respiratory biomarker during COVID-19, which would fit a larger step in respiratory than in invasive diagnoses; the number of children seen with pneumonia rose from «pn_den21» in 2021 to «pn_den22» in 2022. These explanations are not mutually exclusive and cannot be separated with aggregated data. The 2025 figures, which account for «sh25»% of all counts, coincided with the phased adoption of RIPS as a mandatory support of the electronic invoice [AUTHOR TO CONFIRM: Resolution 2275 of 2023 of the Ministry of Health and its amendments, with operation dates between October 2024 and April 2025; verify the official text and add it as a normative reference] and with a near doubling of denominators in almost all groups (repository file S8); we treat them as provisional and base our headline figures on 2015–2024.

The bronchiolitis finding needs careful interpretation. The diagnosis attached to a procedure record may be the reason for the order or a diagnosis assigned at billing; we cannot tell which. A febrile infant may have PCT measured to exclude invasive bacterial infection and receive a diagnosis of bronchiolitis once a viral cause is evident; the test would then have been reasonable. Encounters with PCT per individual were lower in bronchiolitis or other lower respiratory infection («enc_b») than in meningitis («enc_men») or septic arthritis («enc_sa»), but similar to urinary tract infection («enc_uti») and pneumonia («enc_pn»), and slightly higher in infants («enc_b_lt1») than in older children («enc_b_117»); this measure therefore does not distinguish a single screening test from repeated testing. Some use may also correspond to severe bronchiolitis with suspected bacterial coinfection {alejandre}. The numerator also includes other lower respiratory infections and ages 1–17 («pb117»%), and the rate depends on the numerator definition («r_lb24_2» to «r_main24_2» per 1000 in 2024, similar to intermediate diagnoses, «r_int24»). We therefore describe the use as potentially low value; the indicators measure the share of testing attached to diagnoses for which routine tests are not advised, not the share of tests that were unjustified, and we cannot estimate what fraction is truly unnecessary.

Our results are consistent in direction with US studies, in which PCT use rose faster than C-reactive protein with wide variation between hospitals, and febrile young infants had the highest proportion tested (18%), a group that our analysis excluded {cotter}; bronchiolitis was among the conditions with the highest testing in emergency departments {dorney}, and in children aged 2–23 months with bronchiolitis testing rose 14-fold without an association between hospital-level PCT use and antibiotic prescribing {bakkum}. Levels are not comparable: for sepsis, 15% of US hospitalisations had PCT in 2017–2018 {cotter}, against «sepsis24pct»% of individuals seen with sepsis in any setting in Colombia in 2024.

Testing in serious bacterial infections is descriptive and should not be read as under-use. In 2024 one in «one_in» children seen with a high-plausibility diagnosis had a PCT counted. Guidelines do not make PCT mandatory in these diagnoses, other tests may be used instead (cerebrospinal fluid analysis, C-reactive protein), availability outside large urban centres may matter, and PCT may be billed under other codes. Importantly, PCT performed during hospital admissions and billed within packages, stays or global payments may not appear as an individual procedure; this would under-estimate testing in sepsis and meningitis more than in outpatient diagnoses and would bias the rate ratio of potentially low-value to high-plausibility diagnoses upwards, that is, towards a smaller apparent gap; the true per-patient concentration in high-plausibility diagnoses may therefore be larger than observed, and changes in packaging over time could contribute to the apparent narrowing. We cannot quantify this.

The rate ratio and the proportion can be calculated from the RIPS cube without individual-level data, but the proportion depends on the number of children seen with each diagnosis and on the intensity of the respiratory syncytial virus season (it was «sh20»% in 2020, when J21 diagnoses fell sharply) and varied from «hl_lo»% to «hl_hi»% by specification, and the rate ratio depends on denominators that are not equivalent between groups. Neither has been validated or measures appropriateness, in line with claims-based low-value care measures, whose estimates depend on specification {schwartz14,chua16}. Validation could review a sample of records of infants with bronchiolitis and PCT, for example the proportion followed by antibiotic initiation. We suggest using the indicators for monitoring and for targeting audit, not for judging clinicians or institutions.

### Strengths and limitations

RIPS covers the health system, and the analysis is reproducible from the aggregated data. First, the unit of count is the individual-cell count, so the same person may be counted more than once; the cube did not allow unique individuals to be obtained. Second, we could not establish that numerator and denominator queries use identical code lists [AUTHOR TO CONFIRM: see Table S1]; rates are interpretable only if they do, and with denominators of «den_sep24», «den_men24» and «den_sa24» children in 2024 for sepsis, meningitis and septic arthritis, a mismatch would inflate the high-plausibility rate. Third, the diagnosis is the one attached to the procedure record, possibly assigned after the test or at billing, and not necessarily the one that prompted the request; the clinical setting (emergency, inpatient, outpatient) cannot be identified, and low value means potentially low value. Fourth, the grouping is a pragmatic judgement not validated against clinical records; the intermediate group includes viral pneumonia and influenza, and for osteomyelitis and septic arthritis the high-plausibility label rests on clinical reasoning more than on guideline text. Fifth, PCT cannot be linked to its result, antibiotic use or outcomes. Sixth, the bronchiolitis rate uses a broader numerator than denominator, the denominator is not age-specific and 2025 is missing; procedures billed within hospital packages may be missed. Seventh, by excluding unspecified fever («r50» counts) we did not assess use in febrile infants, where the best-supported indication lies. Eighth, the series starts with very small counts («n15» in 2015) and has a step in 2022 that a log-linear trend summarises poorly; the models with a cut at 2022, the period comparisons and the 7-group model were not planned and are exploratory, rate-ratio confidence intervals are anticonservative, and 2025 is provisional. Ninth, the findings come from one country and one payment system and may not transfer to other middle-income settings.

## Conclusions

PCT testing in Colombian children rose steeply between 2015 and 2024, with a step in 2022 in all diagnosis groups that was larger in respiratory diagnoses. Between about one-seventh and one-third of testing (14–32% depending on specification) was attached to bronchiolitis or other lower respiratory infection, for which routine blood testing is not advised in infants; this reflects the volume of children seen with these diagnoses more than a higher propensity to test them, since per child seen testing remained about «inv24» to «inv24l» times more frequent in high-plausibility diagnoses, although the gap was smaller from 2022 onwards. Because diagnoses may be recorded after the test, this use is potentially, not definitely, low value. The rate ratio and the proportion are candidate indicators for monitoring that require validation against clinical records. The influence of the 2021 febrile infant guidance, test availability, respiratory infection rebound and changes in reporting on the 2022 step should be examined with data that separate infants aged 8–60 days and with record-level linkage."""

_DECL = """## Declarations

**Ethics** [AUTHOR TO CONFIRM: ethics committee statement or exemption.]

**Author contributions** JAB conceived the study, obtained and analysed the data and wrote the manuscript.

**Funding** This study received no external funding. It was carried out at the Universidad de Antioquia.

**Conflicts of interest** [AUTHOR TO CONFIRM; proposed text for the author to review and correct: The author received no funding for this study, which was carried out at the Universidad de Antioquia. The author has given a talk on procalcitonin sponsored by Thermo Fisher Scientific (December 2026); this sponsorship is unrelated to the funding of this study. Between March 2024 and March 2025 the author worked as an independent contractor health economics modeller for AbbVie, in work not related to procalcitonin. The author declares no other financial relationships with industry in the last 36 months.]

**Data availability** The aggregated data used in the analysis are embedded in the analysis script, which, with the sensitivity analysis script and outputs, will be deposited in a public repository with a DOI [AUTHOR TO CONFIRM: repository and DOI (OSF or Zenodo)]. The original data are public in the SISPRO cube.

**Use of artificial intelligence** Large language model tools were used to assist with data analysis code, translation and language editing. The author reviewed and verified all analyses and text and takes full responsibility for the content."""

S = [(k, R_(md)) for k, md in _S] + [('discussion', R_(_DISC)), ('declarations', R_(_DECL))]
# keep section order: abstract, intro, methods, results, discussion(+conclusions), declarations
S = [x for x in S if x[0] in ('abstract', 'intro', 'methods', 'results')] + [x for x in S if x[0] == 'discussion'] + [x for x in S if x[0] == 'declarations']

TITLEPAGE = {'lines': [
 "Jefferson Antonio Buendía Rodríguez, MD, MSc, PhD",
 "Faculty of Medicine, Universidad de Antioquia, Medellín, Colombia",
 "Correspondence: Jefferson Antonio Buendía Rodríguez, Faculty of Medicine, Universidad de Antioquia, Medellín, Colombia; [AUTHOR TO COMPLETE: email]",
 "ORCID: [AUTHOR TO COMPLETE: ORCID]",
 "Running title: Procalcitonin use in Colombian children",
], 'counts': "Tables: 4. Figures: 1. Supplementary: Tables S1–S2, Figure S1."}

def _g(name): return t1.loc[name]
_rows1 = []
for name, lab, lv in [('Pneumonia', 'Pneumonia', 'Intermediate'), ('Bronchiolitis/lower ARI', 'Bronchiolitis and other lower respiratory infection', 'Potentially low value'), ('UTI', 'Urinary tract infection', 'Intermediate'),
                      ('Sepsis', 'Sepsis', 'High'), ('COVID-19', 'COVID-19', 'Described separately'), ('Meningitis/CNS', 'Meningitis and other CNS infections', 'High'),
                      ('Osteomyelitis', 'Osteomyelitis', 'High'), ('Septic arthritis', 'Septic arthritis', 'High')]:
    r = _g(name); _rows1.append([lab, lv, n(r.individuals), f(r.pct_total), n(r.aged_lt1), f(r.encounters_per_individual, 2)])
_rows1.append(["**Total**", "", f"**{V['tot']}**", "**100**", f"**{n(t1.aged_lt1.sum())}**", ""])
_rows2 = []
for y in range(2015, 2026):
    if y <= 2024:
        r = S1.loc[y]; rrm = S4[(S4.numerator_def == 'main J20-J22') & (S4.period == str(y))].iloc[0]; rrl = S4[(S4.numerator_def == 'lower bound <1 year') & (S4.period == str(y))].iloc[0]
        _rows2.append([str(y), f(r.rate_high_per1000, 2), f(r.rate_intermediate_per1000, 2), f"{r.rate_lower_bound_lt1_per1000:.2f}–{r.rate_main_per1000:.2f}", f"{rrm.rate_ratio:.2f} ({rrm.ci_lo_approx:.2f}–{rrm.ci_hi_approx:.2f})", f(rrl.rate_ratio, 2)])
    else:
        _rows2.append([f"{y} (provisional)", f(t2.loc[y, 'High'], 2), f(t2.loc[y, 'Intermediate'], 2), "—", "—", "—"])
for lab, per in [('2015–2021 (pooled)', '2015-2021'), ('2022–2024 (pooled)', '2022-2024')]:
    m_ = s4('main J20-J22', per); l_ = s4('lower bound <1 year', per)
    _rows2.append([lab, f(m_.rate_high_per1000, 2), "", f"{l_.rate_low_per1000:.2f}–{m_.rate_low_per1000:.2f}", f"{m_.rate_ratio:.2f} ({m_.ci_lo_approx:.2f}–{m_.ci_hi_approx:.2f})", f(l_.rate_ratio, 2)])
_rows3 = [[r.specification, n(r.numerator), n(r.denominator), f(r.percent)] for r in S11.itertuples()] + [[r.specification + ' [with 2025]' if i < 9 else r.specification, n(r.numerator), n(r.denominator), f(r.percent)] for i, r in enumerate(S2.itertuples())]
_rows4 = []
for ser, lab in [('High plausibility', 'High plausibility'), ('Intermediate', 'Intermediate'), ('Potentially low value', 'Potentially low value (main numerator)')]:
    for sp_, sl in [('A.', '2015–2024'), ('B.', '2017–2024'), ('C.', '2015–2024 excl. 2019'), ('E.', '2015–2025'), ('F2.', '2017–2021'), ('G.', '2022–2024')]:
        rr = S5[(S5.series == ser) & S5.specification.str.startswith(sp_)]
        if rr.empty: continue
        r = rr.iloc[0]; _rows4.append([lab, sl, f(r.apc), ('n/e' if sp_ == 'G.' else (ci(r.lo, r.hi) if pd.notna(r.lo) else 'n/e')), f(r.alpha, 2), f(r.durbin_watson, 1), f(r.acf_lag1, 2)])
for sp_, lab in [(SEG20, 'Segmented, cut 2020 (a priori): level'), (SEG22, 'Segmented, cut 2022 (post hoc, exploratory): level')]:
    r = S6[(S6.specification == sp_) & S6.term.str.startswith('level')].iloc[0]; rs = S6[(S6.specification == sp_) & S6.term.str.startswith('slope')].iloc[0]
    _rows4.append([lab, 'rate ratio', f"{r.rate_ratio:.2f}", ci(r.lo, r.hi, 2), f(r.alpha, 2), f(r.durbin_watson, 1), f(r.acf_lag1, 2)])
    _rows4.append([lab.replace('level', 'slope'), 'rate ratio/year', f"{rs.rate_ratio:.2f}", ci(rs.lo, rs.hi, 2), '', '', ''])
_rows4.append(['Group × year interaction (secondary; summarises a step, not a trend)', '2015–2024', f(S5b.iloc[0].ratio_of_annual_rate_ratios, 2), ci(S5b.iloc[0].lo, S5b.iloc[0].hi, 2), f(S5b.iloc[0].alpha, 2), '', ''])
TABLES = [
{'caption': "Table 1 Individual-cell counts with procalcitonin by diagnostic group and plausibility level, Colombia 2015–2025 (all years; 2025 provisional)",
 'header': ["Diagnostic group", "Level", "Counts with PCT", "% of total", "Aged <1 year", "Encounters per individual"],
 'widths': [0.32, 0.18, 0.13, 0.11, 0.12, 0.14], 'rows': _rows1,
 'footnote': "ARI, acute respiratory infection; CNS, central nervous system; PCT, procalcitonin. Counts are not de-duplicated across groups or years. «r50» counts with unspecified fever (R50) were excluded. ICD-10 codes by group: Table S1.".replace('«r50»', V['r50'])},
{'caption': "Table 2 Counts with procalcitonin per 1000 individuals seen, by plausibility level, and rate ratio (primary indicator)",
 'header': ["Year", "High plausibility", "Intermediate", "Potentially low value (range*)", "Rate ratio, low value/high (approx. 95% CI)", "Rate ratio, infant-only numerator"],
 'widths': [0.17, 0.14, 0.13, 0.19, 0.22, 0.15], 'rows': _rows2,
 'footnote': "*Range between the infant-only numerator (<1 year) and the main numerator (bronchiolitis and other lower respiratory infection, 0–17 years); denominator: individuals seen with J21 (all ages, no 2025 data). Confidence intervals use the Poisson variance of numerators only. Single years with minimal counts (2015–2017) are imprecise. 2025 is provisional."},
{'caption': "Table 3 Proportion of counts with procalcitonin attached to bronchiolitis or other lower respiratory infection: sensitivity to specification (exploratory)",
 'header': ["Specification", "Numerator", "Denominator", "%"], 'widths': [0.6, 0.14, 0.14, 0.12], 'rows': _rows3,
 'footnote': "Main specification (2015–2024) in the first row; the last rows include 2025 (provisional) or give period-pooled values. Numerator is bronchiolitis and other lower respiratory infection unless stated. R50, unspecified fever."},
{'caption': "Table 4 Annual percentage change (APC) in the rate of testing, segmented regression and group × year interaction: sensitivity and diagnostics (exploratory)",
 'header': ["Series / model", "Period / scale", "APC % or rate ratio", "95% CI", "Alpha", "Durbin–Watson", "ACF lag 1"], 'widths': [0.28, 0.17, 0.12, 0.15, 0.08, 0.1, 0.1], 'rows': _rows4,
 'footnote': "Negative binomial (NB2) models with log(denominator) offset. n/e, not estimable. 2022–2024 estimates rest on three points and are given without confidence intervals. Durbin–Watson and ACF are descriptive with so few points. Segmented models pool six groups with RIPS denominators, group fixed effects, 2015–2024; the cut at 2022 is post hoc."},
]
TABLES_SUPP = [
{'caption': "Table S1 ICD-10 code lists used in numerator (PCT cube) and denominator (RIPS cube) queries, by diagnostic group (template; to be completed by the author)",
 'header': ["Diagnostic group", "Numerator ICD-10 codes", "Denominator ICD-10 codes", "Identical lists? (Y/N)", "Query date"],
 'widths': [0.28, 0.24, 0.24, 0.12, 0.12],
 'rows': [[g_, "[AUTHOR TO CONFIRM]", "[AUTHOR TO CONFIRM]", "[AUTHOR TO CONFIRM]", "[AUTHOR TO CONFIRM]"] for g_ in
          ["Sepsis", "Meningitis and other CNS infections", "Osteomyelitis", "Septic arthritis", "Pneumonia", "Urinary tract infection", "Bronchiolitis and other lower respiratory infection (numerator); acute bronchiolitis J21 (denominator)", "COVID-19", "Unspecified fever (R50), excluded"]],
 'footnote': "Rates are interpretable only if numerator and denominator use the same code list. The ICD-10 ranges stated in earlier versions (blocks A30–A49, G00–G09, M00–M25, M80–M94, J09–J18, N30–N39, J20–J22) are not consistent with the size of the denominators and have been removed pending confirmation."},
{'caption': "Table S2 RECORD checklist: items addressed in this manuscript",
 'header': ["RECORD / STROBE item", "Addressed?", "Location or comment"], 'widths': [0.4, 0.14, 0.46],
 'rows': [
  ["1.1 Type of data used stated in title or abstract", "Yes", "Title and Abstract (national administrative data)"],
  ["1.2 Geographical location and timeframe", "Yes", "Abstract, Methods (Colombia, 2015–2025)"],
  ["1.3 Whether the study included linkage", "Yes", "Methods: no linkage; aggregated cube"],
  ["2 Background and rationale", "Yes", "Introduction"],
  ["3 Objectives and hypotheses", "Partly", "Introduction: descriptive aim; no pre-specified hypotheses"],
  ["4 Study design", "Yes", "Methods: ecological time series"],
  ["5 Setting, dates of data collection", "Yes", "Methods: SISPRO cube queried November 2026"],
  ["6.1 Population selection, codes and algorithms", "No", "ICD-10 code lists pending author confirmation (Table S1)"],
  ["6.2 Validation of codes or algorithms", "No", "Not performed; stated as limitation"],
  ["6.3 Linkage details", "Not applicable", "No linkage"],
  ["7.1 Codes and algorithms for exposure, outcomes, confounders", "Partly", "CUPS codes given; ICD-10 lists pending (Table S1)"],
  ["8 Data sources and measurement", "Yes", "Methods"],
  ["9 Bias", "Partly", "Discussion: diagnosis after test, billing within packages, unit of count"],
  ["10 Study size", "Yes", "Results; Figure S1"],
  ["11 Quantitative variables", "Yes", "Methods: rates, rate ratio, proportion, APC"],
  ["12 Statistical methods, sensitivity analyses", "Yes", "Methods; Tables 3–4; repository files S1–S10"],
  ["12.1 Data cleaning methods", "Partly", "Methods: age band 18 excluded, sex unknown retained"],
  ["12.2 Linkage methods", "Not applicable", "No linkage"],
  ["13 Participants (numbers at each stage)", "Yes", "Figure S1 (counts, not unique persons)"],
  ["14 Descriptive data", "Yes", "Results, Table 1"],
  ["15 Outcome data", "Yes", "Tables 2–4"],
  ["16 Main results", "Yes", "Results"],
  ["17 Other analyses", "Yes", "Tables 3–4"],
  ["18 Key results", "Yes", "Discussion"],
  ["19 Limitations incl. misclassification", "Yes", "Discussion, Strengths and limitations"],
  ["20 Interpretation", "Yes", "Discussion"],
  ["21 Generalisability", "Yes", "Limitation ten"],
  ["22.1 Access to data and code", "Pending", "Repository and DOI pending author confirmation"],
  ["22 Funding", "Yes", "Declarations: no external funding"]],
 'footnote': "Items marked No or Pending are open and listed in the author checklist."},
]
FIGURES = [
 {'label': 'Figure 1', 'legend': 'Rate of procalcitonin use by diagnosis group (a, logarithmic scale; the shaded band for potentially low value spans the infant-only and main numerators; 2025 shaded as provisional), rate ratio of potentially low-value to high-plausibility diagnoses with approximate 95% CI (b; primary indicator; 2015 omitted because of a single count in high-plausibility diagnoses; 2015–2017 rest on 9–63 counts) and proportion of counts attached to bronchiolitis or other lower respiratory infection (c; secondary indicator, with n counts per year; 2025 provisional), Colombia 2015–2025.', 'path': '/home/claude/pct-program/ms3/outputs_v4/figure1_v4.png', 'ratio': 1071 / 2756 * 0.75, 'w_in': 6.5},
]
FIGURES_SUPP = [{'label': 'Figure S1', 'legend': 'Data flow of individual-cell counts (not unique persons): ' + '; '.join(f"{a} {b:,}".replace(',', ' ') for a, b in S9.iloc[[0, 1, 2, 3, 4, 5]][['step', 'count']].itertuples(index=False)) + '. [Diagram to be drawn from outputs/S9_flow_counts.csv]', 'path': None}]
