# Recalculo independiente (v3) de las celdas deterministas "Tratar a todos menos alternativa" para las cinco alternativas,
# adopcion media y plena, 1/3/5 anios, desde ms4/data/base_bia_per_infant.csv (costo por lactante del anio de la consulta y flujo de secuelas por anio).
import os, numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(H, '..', 'outputs', 'bia')
base = pd.read_csv(os.path.join(H, '..', 'data', 'base_bia_per_infant.csv'), index_col=0)
D = pd.read_csv(os.path.join(B, 'bia_TratarATodos_menos_alternativa.csv'), dtype={'horizonte_anios': str})
AD = {'media': [.2, .4, .5, .55, .6], 'plena': [1.0] * 5}; NAMES = {'Rochester': 'Rochester', 'Step-by-Step': 'Step-by-Step', 'PECARN': 'PECARN', 'AAP con PCR': 'AAP+PCR', 'AAP con PCT': 'AAP+PCT'}
def mine(alt, adop, H_):
    a = AD[adop]; cost = 0.0; fn = 0.0; hosp = 0.0; dth = 0.0
    for t in range(H_):          # cohorte que entra en el anio t
        for u in range(t, H_):   # anio calendario u dentro del horizonte
            j = u - t
            dc = 1000 * (base.loc[alt, f'seq_y{j}'] - base.loc['Tratar a todos', f'seq_y{j}'] + (base.loc[alt, 'cost_1y'] - base.loc['Tratar a todos', 'cost_1y'] if j == 0 else 0)) * a[t]
            cost += dc   # alt - TA
        fn += a[t] * (base.loc[alt, 'missed'] - base.loc['Tratar a todos', 'missed']); hosp += a[t] * (base.loc[alt, 'hosp'] - base.loc['Tratar a todos', 'hosp'])
        dth += a[t] * (base.loc[alt, 'deaths'] - base.loc['Tratar a todos', 'deaths'])
    return -cost, -fn, -hosp, -dth      # Tratar a todos menos alternativa
n = 0; worst = 0.0; rows = []
for alt, nm in NAMES.items():
    for adop, hs in (('media', ['1', '3', '5']), ('plena', ['anio indice'])):
        for h in hs:
            r = D[(D.alternativa == nm) & (D.especificidad == 'combinadas (MS2)') & D.escenario_mortalidad.str.startswith('MS2') & D.adopcion.str.startswith(adop) & (D.horizonte_anios == h)]
            assert len(r) == 1, (nm, adop, h); r = r.iloc[0]
            c, f, ho, d = mine(alt, adop, 1 if h == 'anio indice' else int(h))
            ref = [r['costo_cop_TratarATodos_menos_alternativa'], r['falsos_negativos_TratarATodos_menos_alternativa'], r['hospitalizaciones_TratarATodos_menos_alternativa'], r['muertes_tardio_TratarATodos_menos_alternativa']]
            for m_, e in zip([c, f, ho, d], ref):
                rel = abs(m_ - e) / max(1e-9, abs(e)); worst = max(worst, rel if abs(e) > 1e-9 else abs(m_)); n += 1
print(f'{n} cifras recalculadas (5 alternativas x [media 1/3/5 anios, plena] x costo/FN/hospitalizaciones/muertes): maxima diferencia relativa {worst:.2e}')
assert worst < 1e-6
