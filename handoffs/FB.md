# FB: figuras F8, F9, F10, F13, F14, F15
Salida: /home/claude/pct-program/deck/figuras/ (F8_serie_anual_pct, F9_tasas_por_pertinencia, F10_uso_por_diagnostico, F13_modelos_previos, F14_caso_base_ms2, F15_especificidad_y_ceac). Scripts en deck/figuras/code/ (fbstyle.py comun).

## Verificacion
- F8: el CSV esta en /home/claude/results/rips_pct_long_v3.csv (no en ms/code). Suma de filas measure=personas, sin grupo R50, edad 0-17 (excluyendo "De 18 años"): 9, 229, 2018, 6998; total 13156; 2025 = 53,2%. COINCIDE con el texto. Advertencia: son sumas de celdas (grupo x edad x sexo x CUPS), no personas unicas; si se incluye la edad 18 salen 232/2039/7104/13350.
- F9, F10: cifras = table2_rates.csv, apc.csv, table1_by_group.csv, sin discrepancias. 53,4% en <1 año y 47,8 (2025): 47,8 coincide con table2_rates (47,824); 53,4% solo del texto MS3 (table1: 1394/4406 = 31,6% para bronquiolitis <1 año; NO coincide, [verificar]; 53,4% podria ser otra base).
- F10: la guia dice 5233 neumonia... coincide. Nota: grupos por pertinencia: neumonia/ITU intermedia, bronquiolitis valor bajo.
- F13: cifras de inventario (a),(b); sin IC 95%. Pendiente [verificar]: discrepancia de edad en Biomedica; frase "ambos usan casos correctamente diagnosticados" viene del guion.
- F14: coincide con table2_base_case.csv. Nota: el guion rotula "referencia" para AAP con PCT; en el CSV Step-by-Step y Rochester son dominadas (coincide).
- F15: mapa desde fig2_two_way_optimal_index.csv (codigos 0 Step-by-Step, 2 AAP PCT, 3 AAP PCR); CEAC: 81% a 1 PIB (0,812) y 39% a 3 PIB (0,385) coinciden; 36 escenarios, 32 con AAP PCT optima (tableS2) coincide. Discrepancia menor: CEAC a umbral USD 8654 da 85,6% (grilla) vs 85,2% del texto (psa_draws no recalculado). No dibuje 85,2%, 32/36 ni USD 97,03 (no estan en estos CSV, salvo 32/36 verificado por conteo).
- El mapa muestra frontera PCT vs PCR; no rotule "4-5 puntos" (no verificado numericamente en la figura).
