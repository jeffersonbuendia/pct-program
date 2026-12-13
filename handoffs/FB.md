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

## Actualizacion v4 (F10 rehecha, F9 ajustada, F15 corregida)
Fuentes: ms3/outputs_v4/ (rutas relativas a /home/claude/pct-program).
- F10 izq.: conteos por celda 2015-2025 de S16_table1_by_group_plausibility.csv (5233, 4406, 1697, 611, 387, 238, 153); rotulo "una misma persona puede contarse mas de una vez".
- F10 der.: tasas 2024 de S1_bronchiolitis_rate_by_numerator.csv: alta 26,2894 (26,3), intermedia 2,4134 (2,4), bronquiolitis/IRA baja 2,5309 (solo <1 año) a 4,3705 (principal) -> 2,5-4,4. Razon de tasas 0,1662 (0,17) y 0,0963 (0,10 solo <1 año): S4_rate_ratio_by_year_and_period.csv, fila 2024.
- F10 "14-32%": CONFIRMADO en S11_headline_2015_2024.csv: 14,08% (mas conservadora) a 32,49% (sin COVID en denominador), 5 especificaciones. (48,4% de las PCT en <1 año es otra cosa y no se dibujo.)
- Aclaracion: el "53,4% en <1 año" de la version anterior ya no es valido; v4 da 48,4% (S11). Ya no figura en F10. Mi calculo previo con table1 era erroneo (usé la fila equivocada); 2880/4406 = 65,4% no es la misma base.
- F9: escalones 2022 vs 2021 de S13_rate_step_by_level.csv: alta x2,72 (x2,7), intermedia x5,92 (x5,9), bronquiolitis/IRA baja x5,57 (x5,6). Tasas anuales de ms3_outputs/table2_rates.csv (identicas a S1/S13). Se quitaron las lineas de APC de las etiquetas para despejar; APC sigue en ms3_outputs/apc.csv. Etiqueta "potencialmente de bajo valor", nunca "bajo valor" a secas.
- F15: etiqueta 39% movida a la derecha del punto; ticks CEAC con coma (0,0 ... 3,0) y xlim 3,5; mapa solo tiene ticks enteros (40, 50...), sin decimales.
