"""
Manuscript 3 - v4: exploratory / sensitivity analyses requested in reviews R1 and R2.
v4 writes to ../outputs_v4/ (v3 outputs in ../outputs/ are untouched; ms3_sensitivity_v3.py is the v3 script).
R2 additions (sections S11-S16 and figure1_v4.png at the end): headline figures restricted to 2015-2024, R50 share in infants,
rate fold-changes by level 2021->2022, 7-group NB with level-specific 2022 step, encounters per person by age band, terminology
renamed to plausibility / potentially low value in all CSV files.
(Original docstring follows.) Manuscript 3 - exploratory / sensitivity analyses requested in review R1 (response to R1).
Reads the SAME embedded aggregated data as /home/claude/ms/code/ms3_rips_pct_analysis.py WITHOUT modifying or
running it: the data block (NUM, DEN, BRONCH_J21) is extracted from its source text and executed in isolation
(no side effects, no output written to the original folder).
No new data are used. All figures in manuscript v3 are taken from the CSV files written to ../outputs/.
Run: python3 ms3_sensitivity.py
"""
import io, os, warnings
import numpy as np, pandas as pd
import statsmodels.formula.api as smf
warnings.filterwarnings('ignore')

ORIG = '/home/claude/ms/code/ms3_rips_pct_analysis.py'
OUT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outputs_v4')); os.makedirs(OUT, exist_ok=True)
src = open(ORIG).read()
ns = {'pd': pd, 'io': io, 'np': np}
exec(src[src.index('NUM = pd.read_csv'):src.index('LEVEL = {')], ns)   # data block only
NUM_ALL, DEN_ALL, J21 = ns['NUM'], ns['DEN'], ns['BRONCH_J21']
LEVEL = {'Sepsis': 'High', 'Meningitis/CNS': 'High', 'Osteomyelitis': 'High', 'Septic arthritis': 'High',
         'Pneumonia': 'Intermediate', 'UTI': 'Intermediate', 'Bronchiolitis/lower ARI': 'Low value', 'COVID-19': 'Described separately'}
BR, R50, COV = 'Bronchiolitis/lower ARI', 'Unspecified fever (R50)', 'COVID-19'
HIGH = [k for k, v in LEVEL.items() if v == 'High']; INTER = [k for k, v in LEVEL.items() if v == 'Intermediate']
def _ren(v):
    if not isinstance(v, str): return v
    if v == 'High': return 'High plausibility'
    return (v.replace('Low value', 'Potentially low value').replace('High appropriateness', 'High plausibility')
             .replace('appropriateness levels', 'plausibility levels').replace('appropriateness', 'plausibility'))
def save(df, name, idx=False):
    df = df.copy()
    for c in df.columns:
        if not pd.api.types.is_numeric_dtype(df[c]) and not pd.api.types.is_bool_dtype(df[c]): df[c] = df[c].map(_ren)
    df.to_csv(os.path.join(OUT, name), index=idx); print(f'-> {name} ({len(df)} rows)')

num = NUM_ALL[NUM_ALL.age_band != '18']; den = DEN_ALL[DEN_ALL.age_band != '18']
P_all = num[num.measure == 'personas']                       # includes R50
P = P_all[P_all.group != R50]                                # analytic set (13 156)
pn = P.groupby(['group', 'year']).n.sum().unstack(0).fillna(0)
pn_lt1 = P[P.age_band == '<1'].groupby(['group', 'year']).n.sum().unstack(0).reindex(pn.index).fillna(0)
pn_ad = P[P.age_band == '1-17'].groupby(['group', 'year']).n.sum().unstack(0).reindex(pn.index).fillna(0)
dn = den.groupby(['group', 'year']).n.sum().unstack(0)
YEARS = list(range(2015, 2026)); Y24 = list(range(2015, 2025))
J21s = pd.Series(J21)

def lvl_counts(lv, p=pn):
    gs = HIGH if lv == 'High' else INTER if lv == 'Intermediate' else [lv]
    return p[gs].sum(axis=1)
def lvl_den(lv):
    gs = HIGH if lv == 'High' else INTER if lv == 'Intermediate' else [lv]
    return dn[gs].sum(axis=1)
def series(lv, numerator='all'):
    """year, y, den for a level/group. Low value uses J21 totals as denominator (no 2025)."""
    if lv == 'Low value' or lv == BR:
        p = {'all': pn, 'lt1': pn_lt1, 'adult': pn_ad}[numerator]
        y = p[BR].loc[2015:2024]; return pd.DataFrame({'year': y.index, 'y': y.values, 'den': [J21[t] for t in y.index]})
    y = lvl_counts(lv); d = lvl_den(lv); return pd.DataFrame({'year': y.index, 'y': y.values, 'den': d.values})

# ------------------------------------------------------------------------------------------------ S1
# Bronchiolitis rate range by numerator definition (main J20-J22 all ages; lower bound <1 year only); denominator J21 total
r = pd.DataFrame({'year': Y24})
r['n_all_J20_J22_0_17'] = [pn.loc[t, BR] for t in Y24]
r['n_lt1'] = [pn_lt1.loc[t, BR] for t in Y24]
r['n_1_17'] = [pn_ad.loc[t, BR] for t in Y24]
r['den_J21_0_17'] = [J21[t] for t in Y24]
r['rate_main_per1000'] = 1000 * r.n_all_J20_J22_0_17 / r.den_J21_0_17
r['rate_lower_bound_lt1_per1000'] = 1000 * r.n_lt1 / r.den_J21_0_17
r['rate_1_17_only_per1000'] = 1000 * r.n_1_17 / r.den_J21_0_17
r['rate_intermediate_per1000'] = [1000 * lvl_counts('Intermediate')[t] / lvl_den('Intermediate')[t] for t in Y24]
r['rate_high_per1000'] = [1000 * lvl_counts('High')[t] / lvl_den('High')[t] for t in Y24]
r['main_ge_intermediate'] = r.rate_main_per1000 >= r.rate_intermediate_per1000
r['lower_bound_ge_intermediate'] = r.rate_lower_bound_lt1_per1000 >= r.rate_intermediate_per1000
r['ratio_main_over_high'] = r.rate_main_per1000 / r.rate_high_per1000
r['ratio_lower_over_high'] = r.rate_lower_bound_lt1_per1000 / r.rate_high_per1000
save(r.round(4), 'S1_bronchiolitis_rate_by_numerator.csv')

# ------------------------------------------------------------------------------------------------ S2
# Sensitivity of the proportion of individuals with PCT attached to bronchiolitis / lower ARI
tot = P.n.sum(); br = pn[BR].sum(); cov = pn[COV].sum(); r50 = P_all[P_all.group == R50].n.sum()
br_lt1 = pn_lt1[BR].sum(); tot_1524 = pn.loc[2015:2024].sum().sum(); br_1524 = pn.loc[2015:2024, BR].sum()
br_lt1_1524 = pn_lt1.loc[2015:2024, BR].sum(); cov_1524 = pn.loc[2015:2024, COV].sum()
tot_2224 = pn.loc[2022:2024].sum().sum(); br_2224 = pn.loc[2022:2024, BR].sum()
tot_1521 = pn.loc[2015:2021].sum().sum(); br_1521 = pn.loc[2015:2021, BR].sum()
r50_1524 = P_all[(P_all.group == R50) & (P_all.year <= 2024)].n.sum()
rows = [
 ('Main (all years 2015-2025, R50 excluded, COVID-19 in denominator, J20-J22 all ages)', br, tot),
 ('COVID-19 removed from denominator', br, tot - cov),
 ('2015-2024 only (2025 excluded)', br_1524, tot_1524),
 ('R50 included in denominator', br, tot + r50),
 ('Bronchiolitis numerator restricted to <1 year', br_lt1, tot),
 ('2015-2024 only, COVID-19 removed', br_1524, tot_1524 - cov_1524),
 ('2015-2024 only, <1 year numerator, COVID-19 removed', br_lt1_1524, tot_1524 - cov_1524),
 ('2015-2024 only, R50 included', br_1524, tot_1524 + r50_1524),
 ('Most conservative: <1 year numerator, R50 included, all years', br_lt1, tot + r50),
 ('Period 2015-2021 (pooled)', br_1521, tot_1521),
 ('Period 2022-2024 (pooled)', br_2224, tot_2224),
]
s2 = pd.DataFrame(rows, columns=['specification', 'numerator', 'denominator']); s2['percent'] = 100 * s2.numerator / s2.denominator
s2['numerator'] = s2.numerator.astype(int); s2['denominator'] = s2.denominator.astype(int)
save(s2.round(2), 'S2_proportion_sensitivity.csv')

# ------------------------------------------------------------------------------------------------ S3
# Share by year (main spec) with counts, to report ranges and denominators of the proportion
s3 = pd.DataFrame({'year': YEARS, 'n_bronchiolitis': [pn.loc[t, BR] for t in YEARS], 'n_total_classified_plus_covid': [pn.loc[t].sum() for t in YEARS]})
s3['share_percent'] = 100 * s3.n_bronchiolitis / s3.n_total_classified_plus_covid
s3['n_bronchiolitis_lt1'] = [pn_lt1.loc[t, BR] for t in YEARS]
s3['share_lt1_numerator_percent'] = 100 * s3.n_bronchiolitis_lt1 / s3.n_total_classified_plus_covid
save(s3.round(2), 'S3_share_by_year.csv')

# ------------------------------------------------------------------------------------------------ S4
# Rate ratio (low value / high appropriateness): by year with approximate CI, and period-pooled
def rr_row(label, ys_lo, ds_lo, ys_hi, ds_hi):
    rl, rh = ys_lo / ds_lo, ys_hi / ds_hi; rr = rl / rh
    se = np.sqrt(1 / ys_lo + 1 / ys_hi) if ys_lo > 0 and ys_hi > 0 else np.nan
    return dict(period=label, n_low=ys_lo, den_low=ds_lo, rate_low_per1000=1000 * rl, n_high=ys_hi, den_high=ds_hi, rate_high_per1000=1000 * rh,
                rate_ratio=rr, ci_lo_approx=rr * np.exp(-1.96 * se), ci_hi_approx=rr * np.exp(1.96 * se))
hi_y, hi_d = lvl_counts('High'), lvl_den('High')
rows = []
for t in Y24:
    rows.append(rr_row(str(t), pn.loc[t, BR], J21[t], hi_y[t], hi_d[t]) | {'numerator_def': 'main J20-J22'})
    rows.append(rr_row(str(t), pn_lt1.loc[t, BR], J21[t], hi_y[t], hi_d[t]) | {'numerator_def': 'lower bound <1 year'})
for lab, yrs in [('2015-2021', range(2015, 2022)), ('2017-2021', range(2017, 2022)), ('2022-2024', range(2022, 2025)), ('2015-2024', Y24)]:
    yrs = list(yrs)
    rows.append(rr_row(lab, sum(pn.loc[t, BR] for t in yrs), sum(J21[t] for t in yrs), sum(hi_y[t] for t in yrs), sum(hi_d[t] for t in yrs)) | {'numerator_def': 'main J20-J22'})
    rows.append(rr_row(lab, sum(pn_lt1.loc[t, BR] for t in yrs), sum(J21[t] for t in yrs), sum(hi_y[t] for t in yrs), sum(hi_d[t] for t in yrs)) | {'numerator_def': 'lower bound <1 year'})
s4 = pd.DataFrame(rows)[['numerator_def', 'period', 'n_low', 'den_low', 'rate_low_per1000', 'n_high', 'den_high', 'rate_high_per1000', 'rate_ratio', 'ci_lo_approx', 'ci_hi_approx']]
s4['inverse_ratio_high_over_low'] = 1 / s4.rate_ratio
save(s4.round(4), 'S4_rate_ratio_by_year_and_period.csv')

# ------------------------------------------------------------------------------------------------ helpers for NB models
def nb_fit(d, formula):
    m = smf.negativebinomial(formula, data=d, offset=np.log(d.den)).fit(disp=0, maxiter=3000)
    return m
def diagnostics(m, d):
    X = m.model.exog; beta = m.params.values[:-1]; alpha = float(m.params['alpha'])
    mu = np.exp(X @ beta + np.log(d.den.values)); pr = (d.y.values - mu) / np.sqrt(mu + alpha * mu ** 2)
    out = d.assign(pr=pr)
    # residuals averaged over groups within year, ordered in time -> lag-1 autocorrelation and Durbin-Watson
    e = out.groupby('year').pr.mean().sort_index().values
    dw = np.sum(np.diff(e) ** 2) / np.sum(e ** 2) if len(e) > 2 else np.nan
    acf1 = np.sum((e[1:] - e.mean()) * (e[:-1] - e.mean())) / np.sum((e - e.mean()) ** 2) if len(e) > 2 else np.nan
    return alpha, dw, acf1, float(np.sum(pr ** 2) / max(len(d) - len(m.params) + 1, 1))
def apc_row(label, d, spec):
    d = d.copy(); d['t'] = d.year - 2015
    try:
        m = nb_fit(d, 'y ~ t'); alpha, dw, acf1, disp = diagnostics(m, d)
        ci = m.conf_int().loc['t']
        return dict(series=label, specification=spec, years=f'{d.year.min()}-{d.year.max()}', n_years=len(d), apc=(np.exp(m.params['t']) - 1) * 100,
                    lo=(np.exp(ci[0]) - 1) * 100, hi=(np.exp(ci[1]) - 1) * 100, alpha=alpha, durbin_watson=dw, acf_lag1=acf1, pearson_chi2_per_df=disp)
    except Exception as ex:
        return dict(series=label, specification=spec, years=f'{d.year.min()}-{d.year.max()}', n_years=len(d), apc=np.nan, note=str(ex)[:60])

# ------------------------------------------------------------------------------------------------ S5
SERIES = ['High', 'Intermediate', 'Low value', 'UTI', 'Septic arthritis', 'Pneumonia', 'Osteomyelitis', 'Meningitis/CNS', 'Sepsis']
rows = []
for lv in SERIES:
    s = series(lv)
    rows.append(apc_row(lv, s[s.year <= 2024], 'A. 2015-2024 (as in v2 main analysis)'))
    rows.append(apc_row(lv, s[(s.year >= 2017) & (s.year <= 2024)], 'B. 2017-2024 (excludes 2015-2016, minimal counts)'))
    rows.append(apc_row(lv, s[(s.year <= 2024) & (s.year != 2019)], 'C. 2015-2024 excluding 2019'))
    rows.append(apc_row(lv, s[(s.year >= 2017) & (s.year <= 2024) & (s.year != 2019)], 'D. 2017-2024 excluding 2019'))
    if lv != 'Low value': rows.append(apc_row(lv, s, 'E. 2015-2025 (2025 included)'))
    rows.append(apc_row(lv, s[s.year <= 2021], 'F. 2015-2021 (pre-step period)'))
    rows.append(apc_row(lv, s[(s.year >= 2017) & (s.year <= 2021)], 'F2. 2017-2021 (pre-step period, minimal-count years excluded)'))
    rows.append(apc_row(lv, s[(s.year >= 2022) & (s.year <= 2024)], 'G. 2022-2024 (post-step, 3 points; imprecise)'))
s_lt1 = series('Low value', 'lt1')
rows.append(apc_row('Low value, lower-bound numerator (<1 year)', s_lt1, 'A. 2015-2024 (as in v2 main analysis)'))
rows.append(apc_row('Low value, lower-bound numerator (<1 year)', s_lt1[s_lt1.year >= 2017], 'B. 2017-2024 (excludes 2015-2016, minimal counts)'))
s5 = pd.DataFrame(rows); save(s5.round(4), 'S5_apc_sensitivity_and_diagnostics.csv')

# interaction (growth ratio low vs high) - sensitivity
rows = []
def interaction(lo_series, label, yr0, yr1):
    d2 = pd.concat([series('High').assign(lev='a_high'), lo_series.assign(lev='b_low')]); d2 = d2[(d2.year >= yr0) & (d2.year <= yr1)]; d2['t'] = d2.year - 2015
    m = nb_fit(d2, 'y ~ lev * t'); k = 'lev[T.b_low]:t'; ci = m.conf_int().loc[k]
    return dict(specification=label, years=f'{yr0}-{yr1}', ratio_of_annual_rate_ratios=np.exp(m.params[k]), lo=np.exp(ci[0]), hi=np.exp(ci[1]), alpha=float(m.params['alpha']))
for lab, ls in [('main numerator J20-J22', series('Low value')), ('lower-bound numerator <1 year', series('Low value', 'lt1'))]:
    for y0 in (2015, 2017): rows.append(interaction(ls, lab, y0, 2024))
save(pd.DataFrame(rows).round(4), 'S5b_growth_ratio_low_vs_high.csv')

# ------------------------------------------------------------------------------------------------ S6
# Segmented regression (pooled six groups with RIPS denominators, group fixed effects); cut at 2020 (as v2) and at 2022 (post hoc, exploratory)
def seg_data(y0=2015):
    rows = [series(g).assign(grp=g) for g in ['Sepsis', 'Meningitis/CNS', 'Osteomyelitis', 'Septic arthritis', 'Pneumonia', 'UTI']]
    sg = pd.concat(rows); sg = sg[(sg.year <= 2024) & (sg.year >= y0)].copy(); sg['t'] = sg.year - 2015; return sg
rows = []; diag = []
for cut, y0, spec, formula_extra in [(2020, 2015, 'cut 2020 (a priori in v2), common slopes', ''), (2022, 2015, 'cut 2022 (post hoc, exploratory), common slopes', ''),
                                      (2022, 2017, 'cut 2022 (post hoc, exploratory), 2017-2024', ''), (2021, 2015, 'cut 2021 (post hoc, exploratory)', ''),
                                      (2022, 2015, 'cut 2022 (post hoc, exploratory), group-specific slopes', ' + grp:t')]:
    sg = seg_data(y0); sg['post'] = (sg.year >= cut).astype(int); sg['t_post'] = (sg.year - cut).clip(lower=0)
    m = nb_fit(sg, 'y ~ grp + t + post + t_post' + formula_extra)
    alpha, dw, acf1, disp = diagnostics(m, sg)
    for k, lab in [('t', 'pre-cut annual trend (rate ratio per year)'), ('post', 'level change at cut (rate ratio)'), ('t_post', 'slope change after cut (rate ratio per year)')]:
        ci = m.conf_int().loc[k]
        rows.append(dict(specification=spec, years=f'{y0}-2024', term=lab, rate_ratio=np.exp(m.params[k]), lo=np.exp(ci[0]), hi=np.exp(ci[1]), p=m.pvalues[k], alpha=alpha, durbin_watson=dw, acf_lag1=acf1, pearson_chi2_per_df=disp, aic=m.aic))
save(pd.DataFrame(rows).round(4), 'S6_segmented_regression.csv')

# ------------------------------------------------------------------------------------------------ S7
# Where is the 2022 step? Counts by age band (individual-cell counts), per group, plus R50 (excluded group)
rows = []
for grp in [BR, 'Pneumonia', 'UTI'] + HIGH + [COV, R50, 'ALL classified (excl. R50)']:
    for ab in ['<1', '1-17', 'both']:
        base = P_all if grp != 'ALL classified (excl. R50)' else P
        d = base if grp.startswith('ALL') else base[base.group == grp]
        if ab != 'both': d = d[d.age_band == ab]
        c = d.groupby('year').n.sum().reindex(YEARS).fillna(0)
        pre = c.loc[2019:2021].mean(); post = c.loc[2022:2024].mean()
        rows.append(dict(group=grp, age_band=ab, **{f'n_{t}': int(c[t]) for t in YEARS}, mean_2019_2021=pre, mean_2022_2024=post,
                         fold_2022_vs_2021=(c[2022] / c[2021]) if c[2021] > 0 else np.nan, fold_mean_2022_24_vs_2019_21=(post / pre) if pre > 0 else np.nan))
s7 = pd.DataFrame(rows); save(s7.round(3), 'S7_counts_by_age_band_and_step_2022.csv')

# ------------------------------------------------------------------------------------------------ S8
# Denominator behaviour (all ages 0-17): year-on-year ratios, flags for 2019 and 2025
dd = dn[['Sepsis', 'Meningitis/CNS', 'Osteomyelitis', 'Septic arthritis', 'Pneumonia', 'UTI']].copy(); dd['J21_bronchiolitis'] = pd.Series(J21)
yoy = (dd / dd.shift(1)); yoy.columns = [f'yoy_{c}' for c in yoy.columns]
s8 = pd.concat([dd.add_prefix('den_'), yoy], axis=1).reset_index().rename(columns={'index': 'year'}); save(s8.round(3), 'S8_denominators_and_yoy.csv')

# ------------------------------------------------------------------------------------------------ S9
# Data flow (cell-sum counts; individual-cell counts, not de-duplicated)
allp = NUM_ALL[NUM_ALL.measure == 'personas']
flow = [('All individual-cell counts in the extract (all bands, incl. R50, incl. COVID-19)', allp.n.sum()),
        ('Excluded: age band "18"', allp[allp.age_band == '18'].n.sum()),
        ('Remaining aged 0-17', allp[allp.age_band != '18'].n.sum()),
        ('Excluded: unspecified fever (R50), aged 0-17', excluded := allp[(allp.age_band != '18') & (allp.group == R50)].n.sum()),
        ('Analytic set (classified groups + COVID-19)', tot),
        ('  of which COVID-19 (described separately)', cov),
        ('  of which classified in the three plausibility levels', tot - cov),
        ('    High plausibility', pn[HIGH].sum().sum()), ('    Intermediate', pn[INTER].sum().sum()), ('    Bronchiolitis / lower ARI', br),
        ('Sex "U" (unknown) within analytic set', P[P.sex == 'U'].n.sum()),
        ('Procedures setting within analytic set', P[P.setting == 'procedures'].n.sum()),
        ('Automated assay within analytic set', P[P.assay == 'automated'].n.sum())]
s9 = pd.DataFrame(flow, columns=['step', 'count']); s9['count'] = s9['count'].astype(int)
s9['percent_of_analytic_set'] = [np.nan] * 10 + [100 * v / tot for v in s9['count'].iloc[10:]]; save(s9.round(2), 'S9_flow_counts.csv')

# ------------------------------------------------------------------------------------------------ S10
# Miscellaneous figures cited in text
ci_ = lambda lv, t: 1000 * lvl_counts(lv)[t] / lvl_den(lv)[t]
misc = {
 'high_rate_2024_per1000': ci_('High', 2024), 'one_in_X_children_high_2024': 1000 / ci_('High', 2024), 'high_rate_2025_per1000_provisional': ci_('High', 2025),
 'sepsis_rate_2024_per1000': ci_('Sepsis', 2024) if False else 1000 * pn.loc[2024, 'Sepsis'] / dn.loc[2024, 'Sepsis'],
 'sepsis_rate_2025_per1000_provisional': 1000 * pn.loc[2025, 'Sepsis'] / dn.loc[2025, 'Sepsis'],
 'meningitis_rate_2024_per1000': 1000 * pn.loc[2024, 'Meningitis/CNS'] / dn.loc[2024, 'Meningitis/CNS'],
 'intermediate_rate_2024_per1000': ci_('Intermediate', 2024),
 'bronchiolitis_numerator_age_1_17_share_percent': 100 * pn_ad[BR].sum() / br, 'bronchiolitis_numerator_age_1_17_n': pn_ad[BR].sum(),
 'bronchiolitis_lt1_share_of_all_lt1_percent': 100 * pn_lt1[BR].sum() / pn_lt1.sum().sum(),
 'bronchiolitis_n_min_2015_2021': pn.loc[2015:2021, BR].min(), 'bronchiolitis_n_max_2015_2021': pn.loc[2015:2021, BR].max(),
 'share_min_2015_2021_percent': s3.set_index('year').loc[2015:2021, 'share_percent'].min(), 'share_max_2015_2021_percent': s3.set_index('year').loc[2015:2021, 'share_percent'].max(),
 'share_min_2022_2024_percent': s3.set_index('year').loc[2022:2024, 'share_percent'].min(), 'share_max_2022_2024_percent': s3.set_index('year').loc[2022:2024, 'share_percent'].max(),
 'total_n_min_2015_2021': pn.loc[2015:2021].sum(axis=1).min(), 'total_n_max_2015_2021': pn.loc[2015:2021].sum(axis=1).max(),
 'total_n_2015_2024': pn.loc[2015:2024].sum().sum(), 'n_2024_total': pn.loc[2024].sum(), 'n_2019_total': pn.loc[2019].sum(), 'n_2015_total': pn.loc[2015].sum(), 'n_2025_total': pn.loc[2025].sum(),
 'share_2025_percent': 100 * pn.loc[2025].sum() / tot,
 'rate_ratio_2016': s4[(s4.period == '2016') & (s4.numerator_def == 'main J20-J22')].rate_ratio.iloc[0],
 'high_n_2015_2024': pn.loc[2015:2024, HIGH].sum().sum(), 'high_n_per_year_2024': pn.loc[2024, HIGH].sum(), 'J21_n_2024': J21[2024],
 'encounters_per_person_bronchiolitis_lt1': NUM_ALL[(NUM_ALL.measure == 'atenciones') & (NUM_ALL.group == BR) & (NUM_ALL.age_band == '<1')].n.sum() / pn_lt1[BR].sum(),
 'encounters_per_person_bronchiolitis_1_17': NUM_ALL[(NUM_ALL.measure == 'atenciones') & (NUM_ALL.group == BR) & (NUM_ALL.age_band == '1-17')].n.sum() / pn_ad[BR].sum(),
}
save(pd.DataFrame({'quantity': list(misc.keys()), 'value': [float(v) for v in misc.values()]}).round(4), 'S10_misc_figures.csv')

# ================================================================================================ R2 additions
# S11 - headline figures restricted to 2015-2024 (R2 A10, A12): five specifications + infants
p24 = pn.loc[2015:2024]; l24 = pn_lt1.loc[2015:2024]
t24 = p24.sum().sum(); b24 = p24[BR].sum(); c24 = p24[COV].sum(); r24 = r50_1524; b24l = l24[BR].sum()
rows = [('2015-2024, main (R50 excluded, COVID-19 in denominator)', b24, t24), ('2015-2024, COVID-19 removed from denominator', b24, t24 - c24),
        ('2015-2024, numerator <1 year only', b24l, t24), ('2015-2024, R50 included in denominator', b24, t24 + r24),
        ('2015-2024, most conservative (numerator <1 year, R50 included)', b24l, t24 + r24)]
s11 = pd.DataFrame(rows, columns=['specification', 'numerator', 'denominator']); s11['percent'] = 100 * s11.numerator / s11.denominator
inf_all = pn_lt1.loc[2015:2024].sum().sum(); inf_br = pn_lt1.loc[2015:2024, BR].sum()
s11 = pd.concat([s11, pd.DataFrame([dict(specification='2015-2024, share of bronchiolitis/other LRI among all counts in infants <1 year', numerator=inf_br, denominator=inf_all, percent=100 * inf_br / inf_all)])])
s11['numerator'] = s11.numerator.astype(int); s11['denominator'] = s11.denominator.astype(int)
save(s11.round(2), 'S11_headline_2015_2024.csv')

# S12 - R50 (unspecified fever) share of counts in infants <1 year, by year (R2 B1); R50 is outside the analytic set
r50_lt1 = P_all[(P_all.group == R50) & (P_all.age_band == '<1')].groupby('year').n.sum().reindex(YEARS).fillna(0)
cl_lt1 = pn_lt1.sum(axis=1).reindex(YEARS)
s12 = pd.DataFrame({'year': YEARS, 'n_R50_lt1': r50_lt1.values.astype(int), 'n_classified_lt1': cl_lt1.values.astype(int)})
s12['r50_share_of_counts_lt1_percent'] = 100 * s12.n_R50_lt1 / (s12.n_R50_lt1 + s12.n_classified_lt1)
save(s12.round(2), 'S12_R50_share_infants.csv')

# S13 - rates by level, 2021 -> 2022 and 2022 -> 2024 (simple ratios, no CI) (R2 A2, A4)
def rate_lv(lv, t, num='all'):
    sdf = series(lv, num); r_ = sdf[sdf.year == t].iloc[0]; return 1000 * r_.y / r_.den
rows = []
for lv, lab in [('High', 'High plausibility'), ('Intermediate', 'Intermediate'), ('Low value', 'Potentially low value (main numerator)')]:
    r21, r22, r24_ = rate_lv(lv, 2021), rate_lv(lv, 2022), rate_lv(lv, 2024)
    c21 = series(lv).set_index('year').y[2021]; c22 = series(lv).set_index('year').y[2022]
    rows.append(dict(level=lab, rate_2021=r21, rate_2022=r22, rate_2024=r24_, fold_rate_2022_vs_2021=r22 / r21, fold_rate_2024_vs_2022=r24_ / r22, n_2021=c21, n_2022=c22, fold_count_2022_vs_2021=c22 / c21))
save(pd.DataFrame(rows).round(3), 'S13_rate_step_by_level.csv')

# S14 - 7 groups (bronchiolitis added, J21 denominator), negative binomial, 2015-2024 (R2 A2). EXPLORATORY.
def seg7():
    rows_ = [series(g).assign(grp=g) for g in ['Sepsis', 'Meningitis/CNS', 'Osteomyelitis', 'Septic arthritis', 'Pneumonia', 'UTI', BR]]
    sg = pd.concat(rows_); sg = sg[(sg.year <= 2024)].copy(); sg['t'] = sg.year - 2015; sg['post'] = (sg.year >= 2022).astype(int)
    sg['lev'] = sg.grp.map(lambda g: 'a_High' if g in HIGH else 'b_Intermediate' if g in INTER else 'c_PotLowValue'); return sg
sg7 = seg7(); rows = []
m = nb_fit(sg7, 'y ~ grp + grp:t + post'); ci_ = m.conf_int().loc['post']; al, dw_, ac_, ds_ = diagnostics(m, sg7)
rows.append(dict(specification='7 groups, group-specific trends, common 2022 step', term='2022 level step (rate ratio)', rate_ratio=np.exp(m.params['post']), lo=np.exp(ci_[0]), hi=np.exp(ci_[1]), p=m.pvalues['post'], alpha=al, pearson_chi2_per_df=ds_))
m = nb_fit(sg7, 'y ~ grp + grp:t + C(lev):post'); al, dw_, ac_, ds_ = diagnostics(m, sg7)
for k in [k for k in m.params.index if 'post' in k]:
    lab = {'C(lev)[a_High]:post': 'High plausibility', 'C(lev)[b_Intermediate]:post': 'Intermediate', 'C(lev)[c_PotLowValue]:post': 'Potentially low value'}[k]; c_ = m.conf_int().loc[k]
    rows.append(dict(specification='7 groups, group-specific trends, level-specific 2022 step', term=f'2022 level step, {lab} (rate ratio)', rate_ratio=np.exp(m.params[k]), lo=np.exp(c_[0]), hi=np.exp(c_[1]), p=m.pvalues[k], alpha=al, pearson_chi2_per_df=ds_))
save(pd.DataFrame(rows).round(4), 'S14_step_by_level_7groups.csv')

# S15 - encounters per individual by group and age band (R2 B4)
att = NUM_ALL[NUM_ALL.measure == 'atenciones']; att = att[att.age_band.isin(['<1', '1-17']) & (att.group != R50)]
rows = []
for gname in [BR, 'Pneumonia', 'UTI', 'Sepsis', 'Meningitis/CNS', 'Osteomyelitis', 'Septic arthritis']:
    for ab in ['<1', '1-17', 'both']:
        pp = P[(P.group == gname)] if ab == 'both' else P[(P.group == gname) & (P.age_band == ab)]
        aa = att[att.group == gname] if ab == 'both' else att[(att.group == gname) & (att.age_band == ab)]
        rows.append(dict(group=gname, age_band=ab, individual_cell_counts=int(pp.n.sum()), encounters=int(aa.n.sum()), encounters_per_individual=aa.n.sum() / pp.n.sum() if pp.n.sum() else np.nan))
save(pd.DataFrame(rows).round(3), 'S15_encounters_per_individual_by_age.csv')

# S16 - table 1 with renamed terminology (the original table1_by_group.csv keeps the old 'appropriateness' column and is not modified)
t1o = pd.read_csv('/home/claude/ms/code/ms3_outputs/table1_by_group.csv'); t1o = t1o.rename(columns={'appropriateness': 'plausibility'})
t1o = t1o.replace({'Low value': 'Potentially low value', 'High': 'High plausibility'}); save(t1o, 'S16_table1_by_group_plausibility.csv')

# ------------------------------------------------------------------------------------------------ Figure 1 (v4)
try:
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 3, figsize=(10.6, 3.4), gridspec_kw={'wspace': 0.42})
    yrs = r.year.values
    ax[0].plot(range(2015, 2026), [1000 * lvl_counts('High')[t] / lvl_den('High')[t] for t in range(2015, 2026)], marker='o', ms=3, color='#1b6ca8', label='High plausibility')
    ax[0].plot(range(2015, 2026), [1000 * lvl_counts('Intermediate')[t] / lvl_den('Intermediate')[t] for t in range(2015, 2026)], marker='o', ms=3, color='#e08a00', label='Intermediate')
    lo_ = r.rate_lower_bound_lt1_per1000.replace(0, np.nan)
    ax[0].fill_between(yrs, lo_, r.rate_main_per1000, color='#c0392b', alpha=0.25, lw=0)
    ax[0].plot(yrs, r.rate_main_per1000, color='#c0392b', marker='o', ms=3, label='Potentially low value\n(band: <1 y numerator to main)')
    ax[0].set_yscale('log'); ax[0].set_xlabel('Year'); ax[0].set_ylabel('Counts with PCT per 1000\nindividuals seen'); ax[0].set_title('Rate of use', loc='left', fontsize=9)
    ax[0].axvspan(2024.5, 2025.5, color='grey', alpha=0.12); ax[0].set_ylim(0.01, 400)
    ax[0].legend(fontsize=5.5, frameon=False, loc='upper left', ncol=1)
    q = s4[s4.period.isin([str(t) for t in range(2016, 2025)])]
    for nd, c, lab in [('main J20-J22', '#c0392b', 'main numerator'), ('lower bound <1 year', '#7b241c', 'lower bound (<1 y)')]:
        z = q[q.numerator_def == nd]; z = z[z.rate_ratio > 0]
        ax[1].plot(z.period.astype(int), z.rate_ratio, marker='o', ms=3, color=c, label=lab)
        ax[1].fill_between(z.period.astype(int), z.ci_lo_approx, z.ci_hi_approx, color=c, alpha=0.12, lw=0)
    ax[1].set_yscale('log'); ax[1].set_xlabel('Year (2015 omitted)'); ax[1].set_ylabel('Rate ratio, potentially low value /\nhigh plausibility'); ax[1].set_title('Primary indicator', loc='left', fontsize=9)
    ax[1].legend(fontsize=6, frameon=False, loc='lower right')
    sh = s3.set_index('year').share_percent; nn = s3.set_index('year').n_total_classified_plus_covid
    ax[2].bar(sh.index, sh.values, color=['#c0392b' if t < 2025 else '#e6b0aa' for t in sh.index], width=0.7)
    for t in sh.index: ax[2].text(t, sh[t] + 1, f'n={int(nn[t])}', ha='center', fontsize=4.6, rotation=90)
    ax[2].set_xlabel('Year'); ax[2].set_ylabel('% of counts with PCT'); ax[2].set_title('Share (secondary; 2025 provisional)', loc='left', fontsize=9); ax[2].set_ylim(0, 60)
    for a_, l in zip(ax, 'abc'):
        a_.spines[['top', 'right']].set_visible(False); a_.text(-0.2, 1.05, l, transform=a_.transAxes, fontweight='bold', fontsize=10); a_.set_xticks(range(2015, 2026, 2))
    fig.savefig(os.path.join(OUT, 'figure1_v4.png'), dpi=300, bbox_inches='tight'); plt.close(fig); print('-> figure1_v4.png')
except ImportError:
    print('matplotlib missing')
print('done')
