# Figuras MS4 redibujadas desde CSV de ms4/outputs/bia/. Requiere helpers sci-core-figure-style.
import glob as _glob, os, pathlib
_plugins = os.environ.get("CS_PLUGINS") or os.environ.get("HOME", "") + "/.claude/plugins/synced/*"
_hf = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-figure-style/kernel.py")]
exec(pathlib.Path(max(_hf, key=os.path.getctime)).read_text(encoding="utf-8"))
import matplotlib.ticker, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(H, '..', 'outputs', 'bia'); FIG = os.path.join(H, 'figuras')
import json
SMAP = json.load(open(os.path.join(H, 'supp_map.json')))   # etiqueta interna -> numero final (por orden de primera aparicion en el texto)
T4 = SMAP['Table S4']; FS1 = SMAP['Figure S1']; FS2 = SMAP['Figure S2']
apply_figure_style(); plt.rcParams['savefig.dpi'] = 300
D = pd.read_csv(os.path.join(B, 'bia_TratarATodos_menos_alternativa.csv'), dtype={'horizonte_anios': str})
ALT = ['Rochester', 'Step-by-Step', 'PECARN', 'AAP+PCR', 'AAP+PCT']; LAB = {'AAP+PCR': 'AAP+CRP'}; nm = lambda a: LAB.get(a, a)
C, FN, HO, DE = ['costo_cop', 'falsos_negativos', 'hospitalizaciones', 'muertes_tardio']; SUF = '_TratarATodos_menos_alternativa'
def sel(a, adop='media', hor='3', spec='combinadas (MS2)', mort='MS2 original'):
    m = D[(D.alternativa == a) & (D.especificidad == spec) & D.escenario_mortalidad.str.startswith(mort) & D.adopcion.str.startswith(adop) & (D.horizonte_anios == hor)]; assert len(m) == 1; return m.iloc[0]
K = 3468.37 * 1e3   # COP -> thousand USD (COP 3,468.37 per US$)
BLUE, ORG, GR = '#1f5a8a', '#d9822b', '#4d4d4d'
fmt = FuncFormatter(lambda v, p: f"{v:,.0f}" if abs(v) >= 100 else f"{v:,.1f}".replace('-', '−') if abs(v) >= 1 else f"{v:.2f}".replace('-', '−'))
def dot(ax, y, v, lo, hi, color=GR, marker='o', filled=True, ms=5):
    ax.plot([lo, hi], [y, y], color=color, lw=1.2, solid_capstyle='butt', zorder=2)
    ax.plot(v, y, marker=marker, color=color, ms=ms, mfc=color if filled else 'white', mew=1.2, zorder=3)
def panels(ax, ycat, scale, col, scale_x=1.0, d=None):
    pass
def fig_consequences(spec_rows, fname, deaths_extra=True, with_ic=True):
    fig, axs = plt.subplots(2, 2, figsize=(7.2, 5.6)); ys = np.arange(len(ALT))[::-1]
    spec = [('a', C, K, 'Cost: thousand 2026 USD (positive = alternative costs less)', 'Cost the payer does not spend'),
            ('b', FN, 1, 'False negatives per 1,000 febrile infants\nwithout a source (negative = more missed)', 'Invasive infections classified as low risk'),
            ('c', HO, 1, 'Hospitalizations at first visit\n(positive = fewer admissions)', 'Admissions avoided'),
            ('d', DE, 1, 'Expected deaths from delayed treatment per 1,000\n(negative = more deaths)', 'Expected deaths from delay')]
    for ax, (L, col, sc, xl, ttl) in zip(axs.flat, spec):
        for y, a in zip(ys, ALT):
            r = sel(a)
            if col != DE:
                dot(ax, y, r[col + SUF] / sc, r[col + SUF + '_IC95_PSA_p2_5'] / sc, r[col + SUF + '_IC95_PSA_p97_5'] / sc, 'black')
            else:
                dot(ax, y + .16, r[col + SUF + '_PSA_mediana'], r[col + SUF + '_IC95_PSA_p2_5'], r[col + SUF + '_IC95_PSA_p97_5'], 'black', ms=4.5)
                q = sel(a, mort='recalibrada'); dot(ax, y - .16, q[col + SUF + '_PSA_mediana'], q[col + SUF + '_IC95_PSA_p2_5'], q[col + SUF + '_IC95_PSA_p97_5'], ORG, marker='s', ms=4.5)
                ax.plot(r[col + SUF], y + .16, marker='D', ms=4, mfc='white', mec='black', mew=1, ls='', zorder=4)
        ax.axvline(0, color='#6B6B6B', lw=.8, ls=':'); ax.set_yticks(ys); ax.set_yticklabels([nm(a) for a in ALT]); ax.set_xlabel(xl); ax.set_title(ttl, loc='left'); ax.margins(x=.06, y=.08)
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: ("0" if v == 0 else f"{v:,.0f}" if abs(v) >= 10 else f"{v:,.2f}" if abs(v) < 1 else f"{v:,.1f}").replace('-', '−')))
        for t in ax.get_yticklabels():
            if t.get_text() == 'AAP+PCT': t.set_fontweight('bold')
        panel_letter(ax, L, dx=-0.2 if L in 'ac' else -0.12)
    # leyenda del panel d como texto directo
    fig.text(.5, .008, 'Panel d: black circle = median, original mortality; orange square = median, recalibrated mortality; open diamond = deterministic (bdd = 0). Bars: 95% PSA interval. All panels: Treat-all minus alternative.', fontsize=7, ha='center', va='bottom', color='#333333', wrap=True)
    fig.tight_layout(h_pad=1.4, w_pad=1.2, rect=[0, .05, 1, 1]); fig.savefig(os.path.join(FIG, fname)); return fig
fig = fig_consequences(None, 'Figure1_consequences_3y.png')
def check(fig, w=7.2):
    f = render_check(fig, final_width_in=w, min_pt=7); print({k: v for k, v in f.items() if v} or 'sin hallazgos')
check(fig); plt.close(fig)
# ---------------- Figure 2 annual
an = pd.read_csv(os.path.join(B, 'bia_impacto_anual_TratarATodos_menos_alternativa.csv'))
OI = {'Rochester': '#E69F00', 'Step-by-Step': '#56B4E9', 'PECARN': '#009E73', 'AAP+PCR': '#CC79A7', 'AAP+PCT': '#0072B2'}; MK = {'Rochester': 'o', 'Step-by-Step': 's', 'PECARN': '^', 'AAP+PCR': 'v', 'AAP+PCT': 'D'}
fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.2))
for ax, col, sc, yl, L in [(axs[0], C, K, 'Cost, thousand 2026 USD\n(Treat-all minus alternative)', 'a'), (axs[1], FN, 1, 'False negatives per 1,000\n(Treat-all minus alternative)', 'b')]:
    for a in ALT:
        g = an[an.alternativa == a].sort_values('anio'); ax.plot(g.anio, g[col + SUF] / sc, color=OI[a], marker=MK[a], ms=4, lw=2.2 if a == 'AAP+PCT' else 1.3, label=nm(a))
    ax.set_xticks(range(2027, 2032)); ax.set_xlabel('Calendar year'); ax.set_ylabel(yl); ax.margins(x=.05, y=.08); ax.axhline(0, color='#6B6B6B', lw=.6, ls=':'); panel_letter(ax, L, dx=-0.2)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:,.0f}" if abs(v) >= 10 else f"{v:.1f}".replace('-', '−')))
axs[0].set_title('Lower spending than Treat-all', loc='left'); axs[1].set_title('More invasive infections missed', loc='left')
h_, l_ = axs[0].get_legend_handles_labels(); fig.legend(h_, l_, loc='lower center', ncol=5, fontsize=7, handlelength=2.2)
fig.tight_layout(rect=[0, .08, 1, 1]); fig.savefig(os.path.join(FIG, 'Figure2_annual.png')); check(fig); plt.close(fig)
# ---------------- Figure 3 tornado + price
tor = pd.read_csv(os.path.join(B, 'bia_tornado.csv')); pp = pd.read_csv(os.path.join(B, 'bia_precio_pct_barrido.csv'))
EL = {'Especificidad AAP+PCT': 'Specificity (0.39-0.71)', 'Precio PCT +/-40%': 'PCT price ±40%', 'Estancia falso positivo': 'Stay, false positive (2-6 d)',
      'Tarifa de cama': 'Bed tariff ±25%', 'Prevalencia IBI': 'IBI prevalence (1.5-4%)', 'Sensibilidad AAP+PCT': 'Sensitivity (0.85-0.94)', 'Secuelas post-meningitis': 'Sequelae rate (5-20%)',
      'Meningitis entre IBI': 'Meningitis share (15-25%)', 'RR de retraso': 'Risk with delay (1-4)', 'Costo anual de secuelas': 'Sequelae cost (±25%)', 'Letalidad meningitis': 'Case fatality (3.5-14%)'}
t = tor[~tor.es_umbral & (tor.rango > 1e6)].copy(); base = t.ref_menos_alt_base_dcost_cop.iloc[0] / K
t['lab'] = [next(v for k, v in EL.items() if p.startswith(k)) for p in t.parametro]; t = t.sort_values('rango')
fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.6), gridspec_kw={'width_ratios': [1.35, 1]})
ax = axs[0]
for i, (_, r) in enumerate(t.iterrows()):
    lo, hi = sorted([r.ref_menos_alt_dcost_bajo / K, r.ref_menos_alt_dcost_alto / K]); ax.barh(i, hi - lo, left=lo, color=BLUE, height=.6)
    ax.text(hi + 25 / 3.46837, i, f"{lo:,.0f}–{hi:,.0f}", va='center', fontsize=7)
ax.axvline(base, color='black', lw=.9); ax.set_yticks(range(len(t))); ax.set_yticklabels(t.lab); ax.set_xlabel('Cost, thousand 2026 USD'); ax.set_xlim(500 / 3.46837, 2150 / 3.46837)
ax.set_title('Specificity and stay dominate cost', loc='left'); ax.text(base + 20 / 3.46837, len(t) - .45, f"Base {base:,.1f}", fontsize=7, va='bottom'); ax.set_ylim(-.6, len(t) + .1); panel_letter(ax, 'a', dx=-0.5)
fig.text(.02, .012, 'a: false negatives and admissions depend on sensitivity, specificity and prevalence only (Table S' + str(T4) + ').\nTreat-all minus AAP+PCT, 3 years, per 1,000 febrile infants without a source.', fontsize=7, ha='left', va='bottom', color='#333333')
ax = axs[1]; q = pp[pp.nota.isna()]; ax.plot(q.precio_pct_usd, q.ref_menos_alt_dcost_acum_3a_cop / K, color=BLUE, marker='o', ms=4, lw=1.5)
be = pp[pp.nota.notna()].iloc[0]; ax.plot([q.precio_pct_usd.iloc[-1], be.precio_pct_usd], [q.ref_menos_alt_dcost_acum_3a_cop.iloc[-1] / K, 0], color=BLUE, lw=1.5, ls='--'); ax.plot(be.precio_pct_usd, 0, marker='o', ms=5, mfc='white', color=BLUE)
ax.text(be.precio_pct_usd + 8, 200 / 3.46837, f"Break-even\nUSD {be.precio_pct_usd:,.0f}", ha='left', fontsize=7); ax.axvline(46.7, color='#6B6B6B', lw=.8, ls=':'); ax.text(52, 1430 / 3.46837, 'Base price USD 46.7', fontsize=7, va='top')
ax.set_xlabel('PCT price, USD'); ax.set_ylabel('Cost, thousand 2026 USD'); ax.set_ylim(-60 / 3.46837, 1450 / 3.46837); ax.set_xlim(0, 480); ax.set_title('Cost falls linearly with PCT price', loc='left'); ax.text(475, 700 / 3.46837, 'False negatives\nstay at −2.61', ha='right', fontsize=7)
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:,.0f}")); panel_letter(ax, 'b', dx=-0.2)
fig.tight_layout(rect=[0, .08, 1, 1]); fig.savefig(os.path.join(FIG, 'Figure3_tornado_price.png')); check(fig); plt.close(fig)
# ---------------- Figure S1 especificidad
SPECS = [('combinadas (MS2)', 'Pooled'), ('REVISE II 29-60 d', 'REVISE II'), ('cohortes individuales (Velasco / Montreal)', 'Individual cohorts')]
SL = {'Pooled': 'pooled (Se, Sp)', 'REVISE II': 'REVISE II (Se, Sp)', 'Individual cohorts': 'individual cohorts (Se, Sp)'}
import reporting_v4 as R4
SL = {'Pooled': 'pooled', 'REVISE II': 'REVISE II', 'Individual cohorts': 'indiv. cohorts', 'S3838': 'indiv., Se 38/38', 'S3839': 'indiv., Se 38/39'}
rows = [(a, s, l) for a in ['AAP+PCT', 'AAP+PCR'] for s, l in SPECS] + [('AAP+PCR', None, 'S3838'), ('AAP+PCR', None, 'S3839')]; ys = np.arange(len(rows))[::-1]
def _val(a, s, l, col):
    if s is None:
        d = R4.diff('AAP+CRP', acc={'AAP con PCR': ((1.0 if l == 'S3838' else 38 / 39), 989 / 1949)}); return {C: d['cost'], FN: d['fn'], HO: d['hosp'], DE: d['deaths']}[col]
    return sel(a, spec=s)[col + SUF]
plt.rcParams.update({'font.size': 8, 'xtick.labelsize': 8, 'ytick.labelsize': 8, 'axes.labelsize': 8})
fig, axs = plt.subplots(2, 2, figsize=(6.2, 5.4))
XL = [('a', C, K, 'Cost, thousand 2026 USD\n(positive = less spending)'), ('b', FN, 1, 'False negatives per 1,000\n(negative = more missed)'), ('c', HO, 1, 'Hospitalizations at first visit\n(positive = fewer)'), ('d', DE, 1, 'Expected deaths, bdd = 0\n(negative = more deaths)')]
for ax, (L, col, sc, xl) in zip(axs.flat, XL):
    for y, (a, s, l) in zip(ys, rows):
        v = _val(a, s, l, col) / sc; open_ = s is None
        ax.plot(v, y, 'o', color={'AAP+PCT': BLUE, 'AAP+PCR': ORG}[a], ms=6, mfc='white' if open_ else {'AAP+PCT': BLUE, 'AAP+PCR': ORG}[a], mew=1.2)
    ax.axvline(0, color='#6B6B6B', lw=.8, ls=':'); ax.set_yticks(ys); ax.set_yticklabels([f"{nm(a)}, {SL[l]}" for a, s, l in rows]); ax.set_xlabel(xl); ax.margins(x=.12, y=.1); panel_letter(ax, L, dx=-0.80 if L in 'ac' else -0.2)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: ("0" if v == 0 else f"{v:,.0f}" if abs(v) >= 10 else (f"{v:.3f}".rstrip("0") if abs(v) < 0.1 and round(v*100,6)!=round(v*100) else f"{v:.2f}") if abs(v) < 1 else f"{v:,.1f}").replace('-', '−')))
    ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(3))
    if L in 'bd': ax.set_yticklabels([])
fig.tight_layout(rect=[0, 0, 1, 1]); fig.savefig(os.path.join(FIG, f'FigureS{FS1}_accuracy_sets.png')); check(fig, 6.2); plt.close(fig)

# ---------------- Figure S2: estructura del modelo (arbol de decision + Markov), esquema sin datos
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
fig, (ax, ax2) = plt.subplots(2, 1, figsize=(7.2, 8.0), gridspec_kw={'height_ratios': [1.25, 0.75]})
def box(a, x, y, w, h, txt, fc='#eef3f8', fs=6.8, ec='#1f5a8a'):
    a.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.01,rounding_size=0.01', fc=fc, ec=ec, lw=0.9)); a.text(x + w / 2, y + h / 2, txt, ha='center', va='center', fontsize=fs, wrap=True)
def arr(a, x1, y1, x2, y2, txt=None, dy=0.012):
    a.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='-|>', mutation_scale=8, lw=0.9, color='#333333'))
    if txt: a.text((x1 + x2) / 2, (y1 + y2) / 2 + dy, txt, ha='center', va='bottom', fontsize=6.3, color='#333333')
ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
box(ax, 0.01, 0.43, 0.15, 0.14, 'Febrile infant\n29-60 days,\nwell appearing\n(1,000 per annual cohort)', '#fff6e5', ec='#d9822b')
box(ax, 0.21, 0.43, 0.15, 0.14, 'Strategy:\nTreat-all, Rochester,\nStep-by-Step, PECARN,\nAAP+CRP, AAP+PCT')
arr(ax, 0.16, 0.50, 0.21, 0.50)
box(ax, 0.42, 0.72, 0.16, 0.14, 'IBI present\nprevalence 2.5%')
box(ax, 0.42, 0.14, 0.16, 0.14, 'No IBI\n97.5%')
arr(ax, 0.36, 0.52, 0.42, 0.79); arr(ax, 0.36, 0.48, 0.42, 0.21)
box(ax, 0.63, 0.80, 0.17, 0.12, 'High risk (true positive)\nsensitivity', '#e8f3ea', ec='#2f7d32'); box(ax, 0.63, 0.62, 0.17, 0.12, 'Low risk (false negative)\n1 - sensitivity', '#fdeaea', ec='#b03030')
box(ax, 0.63, 0.30, 0.17, 0.12, 'High risk (false positive)\n1 - specificity', '#fdeaea', ec='#b03030'); box(ax, 0.63, 0.10, 0.17, 0.12, 'Low risk (true negative)\nspecificity', '#e8f3ea', ec='#2f7d32')
arr(ax, 0.58, 0.80, 0.63, 0.86); arr(ax, 0.58, 0.76, 0.63, 0.68); arr(ax, 0.58, 0.22, 0.63, 0.34); arr(ax, 0.58, 0.18, 0.63, 0.16)
box(ax, 0.84, 0.86, 0.15, 0.12, 'Bacteremia 79.7%:\n7 days, treated', fs=6.3); box(ax, 0.84, 0.70, 0.15, 0.14, 'Meningitis 20.3%:\n21 days; fatality 7.08%;\nsequelae 11%', fs=6.3)
box(ax, 0.84, 0.50, 0.15, 0.17, 'Return visit, +2 days;\ntreatment delayed:\nrelative risk 2.0 for\nmeningitis death and\nsequelae; bdd for\nbacteremia', '#fdeaea', fs=6.1, ec='#b03030')
box(ax, 0.84, 0.30, 0.15, 0.12, 'Lumbar puncture,\n4 days of admission\nand antibiotics', fs=6.3); box(ax, 0.84, 0.10, 0.15, 0.12, 'Discharge,\nreview at 24 h', fs=6.3)
arr(ax, 0.80, 0.86, 0.84, 0.92); arr(ax, 0.80, 0.84, 0.84, 0.78); arr(ax, 0.80, 0.68, 0.84, 0.60); arr(ax, 0.80, 0.36, 0.84, 0.36); arr(ax, 0.80, 0.16, 0.84, 0.16)
ax.text(0.01, 0.97, 'Costs: first-visit tests of the strategy; episode costs by outcome (Table S' + str(SMAP['Table S10']) + ').\nTreat-all classifies every infant as high risk (no false negatives).', fontsize=6.5, va='top'); panel_letter(ax, 'a', dx=0.0, dy=0.0) if False else None
ax.set_title('a. Decision tree at the first visit', loc='left', fontsize=8)
ax2.set_xlim(0, 1); ax2.set_ylim(0, 1); ax2.axis('off')
box(ax2, 0.03, 0.42, 0.17, 0.2, 'Meningitis survivor\n(annual cycles,\nhalf-cycle correction)'); box(ax2, 0.30, 0.74, 0.17, 0.18, 'Recovered'); box(ax2, 0.30, 0.42, 0.17, 0.2, 'Sequelae:\nhearing loss, mild\nor severe\n(equal thirds)'); box(ax2, 0.30, 0.10, 0.17, 0.18, 'Death', '#eeeeee', ec='#555555')
box(ax2, 0.62, 0.42, 0.17, 0.2, 'Annual medical cost\nof sequelae\n(counted by calendar\nyear within horizon)', '#fff6e5', ec='#d9822b'); box(ax2, 0.62, 0.10, 0.17, 0.18, 'Background mortality\n(Gompertz-Makeham,\nlife expectancy 76.6)', '#eeeeee', ec='#555555')
arr(ax2, 0.20, 0.55, 0.30, 0.82); arr(ax2, 0.20, 0.52, 0.30, 0.52); arr(ax2, 0.20, 0.48, 0.30, 0.20); arr(ax2, 0.47, 0.52, 0.62, 0.52); arr(ax2, 0.47, 0.19, 0.62, 0.19)
ax2.text(0.84, 0.52, 'QALYs and utilities of the\ncost-utility model are not\nused here; life-years lost\nuse life expectancy only', fontsize=6.3, va='center')
ax2.set_title('b. Long-term states after meningitis (Markov), used for sequelae costs and life-years', loc='left', fontsize=8)
fig.text(.02, .008, 'Schematic of the cost-utility model (22) as reused in this analysis. IBI, invasive bacterial infection; bdd, probability of death after delayed treatment of bacteremia.', fontsize=6.5, ha='left', va='bottom')
fig.tight_layout(rect=[0, .03, 1, 1]); fig.savefig(os.path.join(FIG, f'FigureS{FS2}_model_diagram.png')); plt.close(fig)
