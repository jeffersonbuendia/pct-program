# Calculos de reporte v4 (sin modificar el modelo): escenarios deterministas Tratar a todos - alternativa con run_bia() y la agregacion de adopcion/horizonte del BIA.
import os, sys, numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'code'))
import ms2_model_bia as M
S = M.STRATS; NY = 5
ADOPT = {'media': [.2, .4, .5, .55, .6], 'plena': [1.0] * 5}
KEY = {'AAP+CRP': 'AAP con PCR', 'AAP+PCR': 'AAP con PCR', 'AAP+PCT': 'AAP con PCT', 'Rochester': 'Rochester', 'Step-by-Step': 'Step-by-Step', 'PECARN': 'PECARN'}
def diff(alt, p=None, acc=None, adop='media', hor=3):
    d = M.run_bia({**M.P, **(p or {})}, {**M.pooled, **(acc or {})}); a = ADOPT[adop]; ta = 'Tratar a todos'; k = KEY.get(alt, alt)
    cost = fn = hosp = dth = 0.0
    for t in range(hor):
        for u in range(t, hor):
            j = u - t
            cost += 1000 * (d.loc[ta, f'seq_y{j}'] - d.loc[k, f'seq_y{j}'] + ((d.loc[ta, 'cost_1y'] - d.loc[k, 'cost_1y']) if j == 0 else 0)) * a[t]
        fn += a[t] * (d.loc[ta, 'missed'] - d.loc[k, 'missed']); hosp += a[t] * (d.loc[ta, 'hosp'] - d.loc[k, 'hosp']); dth += a[t] * (d.loc[ta, 'deaths'] - d.loc[k, 'deaths'])
    return dict(cost=cost, fn=fn, hosp=hosp, deaths=dth)
if __name__ == '__main__':
    print(diff('AAP+PCT')); print(diff('AAP+CRP', acc={'AAP con PCR': (77/78, 989/1949)}))
    for se in (38/38, 38/39): print(se, diff('AAP+CRP', acc={'AAP con PCR': (se, 989/1949)}))
    for b in (0, .005, .02, .05, .10):
        print(b, [round(diff(a, p={'bact_delay_death': b})['deaths'], 4) for a in KEY], round(diff('AAP+PCT', p={'bact_delay_death': b})['cost']/1e6, 2))

def inv_draws(alt, hor=3, adop='media'):
    """Muertes adicionales por 1000 M COP evitados, con los 3000 sorteos de psa_bia_draws.csv (el costo evitado es > 0 en todos los sorteos, no hay singularidad)."""
    d = pd.read_csv(os.path.join(H, '..', 'data', 'psa_bia_draws.csv')); a = ADOPT[adop]; ta = 'Tratar a todos'; k = KEY[alt]
    cost = 0; dth = 0
    for t in range(hor):
        for u in range(t, hor):
            j = u - t
            cost = cost + 1000 * (d[f'seq_y{j}|{ta}'] - d[f'seq_y{j}|{k}'] + ((d[f'cost_1y|{ta}'] - d[f'cost_1y|{k}']) if j == 0 else 0)) * a[t]
        dth = dth + a[t] * (d[f'deaths|{ta}'] - d[f'deaths|{k}'])
    assert (cost > 0).all()
    r = (-dth) / (cost / 1e9)
    return float(np.median(r)), float(np.percentile(r, 2.5)), float(np.percentile(r, 97.5)), float(((-dth) > 0).mean())
