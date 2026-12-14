"""ms4_alias.py -- terminologia de salida del BIA (instruccion del usuario) y mapa de alias para no romper verify_*.py.
Nombres internos (codigo): missed / dmissed / dibi = falsos negativos por 1000 lactantes con fiebre sin foco (falso negativo = infeccion bacteriana
invasiva clasificada como bajo riesgo en la primera consulta); deaths / ddeaths = muertes. Salidas finales: 'd_falsos_negativos', y muertes POR TRATAMIENTO TARDIO
= (muertes de la estrategia - muertes de Tratar a todos) por 1000; la diferencia (AAP+PCT - comparador) es identica a ddeaths porque el termino de Tratar a todos se cancela.
install(OUT) intercepta DataFrame.to_csv hacia OUT y renombra columnas y textos; read_old(path) devuelve el CSV con los nombres internos."""
import os, re
import pandas as pd
RULES = [('dmissed', 'd_falsos_negativos'), ('dibi', 'd_falsos_negativos'), ('IBI_perdidas', 'falsos_negativos'), ('missed', 'falsos_negativos'), ('muertes_por_1000', 'muertes_tardio_por_1000'),
         ('P_menos_muertes', 'P_menos_muertes_tardio'), ('IC_muertes', 'IC_muertes_tardio'), ('cop_ahorrado_por_IBI_adicional', 'cop_ahorrado_por_falso_negativo_adicional'),
         ('muerte_adicional', 'muerte_tardio_adicional'), ('muerte_evitada', 'muerte_tardio_evitada'), ('davp', 'd_AVP_tardio'), ('c5_muertes_nacionales', 'c5_muertes_tardio_nacionales'),
         ('reduce_IBI_y_muertes', 'reduce_falsos_negativos_y_muertes_tardio')]
TXT = [('mas IBI y mas muertes', 'mas falsos negativos y mas muertes por tratamiento tardio'), ('muertes esperadas', 'muertes por tratamiento tardio esperadas'), ('Muertes esperadas', 'Muertes por tratamiento tardio esperadas'),
       ('dMuertes', 'dMuertes_tardio'), ('IBI perdidas', 'falsos negativos'), ('menos muertes', 'menos muertes por tratamiento tardio'), ('mas muertes', 'mas muertes por tratamiento tardio')]
def new_col(c, fname):
    suf = 'nuevo_menos_actual' if os.path.basename(fname).startswith('bia_') else 'PCT_menos_comparador'
    if 'ddeaths' in c: c = c.replace('ddeaths', f'd_muertes_tardio_{suf}')
    for a, b in RULES: c = c.replace(a, b)
    return c
def new_txt(v):
    if isinstance(v, str):
        for a, b in TXT:
            if 'por tratamiento tardio' in v and a in ('menos muertes', 'mas muertes', 'muertes esperadas', 'Muertes esperadas'): continue
            v = v.replace(a, b)
    return v
def install(OUT):
    orig = pd.DataFrame.to_csv
    def to_csv(self, path_or_buf=None, *a, **k):
        if isinstance(path_or_buf, str) and os.path.abspath(path_or_buf).startswith(os.path.abspath(OUT)) and path_or_buf.endswith('.csv'):
            d = self.copy(); d.columns = [new_col(c, path_or_buf) for c in d.columns]
            for c in d.columns:
                if d[c].dtype == object: d[c] = d[c].map(new_txt)
            return orig(d, path_or_buf, *a, **k)
        return orig(self, path_or_buf, *a, **k)
    pd.DataFrame.to_csv = to_csv
INV = [(r'd_muertes_tardio_(PCT_menos_comparador|nuevo_menos_actual)', 'ddeaths'), ('d_falsos_negativos', 'dmissed'), ('falsos_negativos_por_1000', 'IBI_perdidas_por_1000'), ('muertes_tardio_por_1000', 'muertes_por_1000'),
       ('P_menos_muertes_tardio', 'P_menos_muertes'), ('IC_muertes_tardio', 'IC_muertes'), ('cop_ahorrado_por_falso_negativo_adicional', 'cop_ahorrado_por_IBI_adicional'),
       ('muerte_tardio_adicional', 'muerte_adicional'), ('muerte_tardio_evitada', 'muerte_evitada'), ('d_AVP_tardio', 'davp')]
def read_old(path, **k):
    d = pd.read_csv(path, **k); cols = {}
    for c in d.columns:
        n = c
        for a, b in INV: n = re.sub(a, b, n)
        cols[c] = n
    d = d.rename(columns=cols)
    for c in [c for c in d.columns if c.startswith('dmissed') or 'dmissed' in c]: d[c.replace('dmissed', 'dibi')] = d[c]
    for c in d.select_dtypes('object').columns: d[c] = d[c].astype(str).str.replace('muertes por tratamiento tardio esperadas', 'muertes esperadas').str.replace('mas muertes por tratamiento tardio', 'mas muertes').str.replace('menos muertes por tratamiento tardio', 'menos muertes')
    return d
