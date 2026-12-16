# CH_A5: charla v5 (Agente 2)

Entregables: deck/v5/Charla_PCT_v5.pptx (22 diapositivas + 1 de respaldo), deck/v5/Charla_PCT_v5.pdf, deck/v5/guion_charla_v5.md. Código: deck/v5/code/fig_v5.py (figuras), compose.py (orden), datos_*.csv (valores tabulados de las figuras nuevas). Tiempo de exposición 27,5 min + 2 de preguntas.

## Orden v5 (entre paréntesis, diapositiva de v4)
1 Título (1) · 2 COI (2, sin cambios) · 3 Hilo (3) · 4 PCT sola (7; añade conclusión "dentro de una regla") · 5 NUEVA tres reglas · 6 Puntos 1.000 (5; rotulada como regla PECARN) · 7 Forest (6) · 8 Rionegro (4; "PCT aún no se usaba") · 9 Crecimiento (8) · 10 Difusión por enfermedad (20, ya no es respaldo) · 11 Bronquiolitis (9) · 12 NUEVA razón de recuentos · 13 Antecedentes (10) · 14 MS2 tabla (11) · 15 NUEVA figura costo-efectividad · 16 NUEVA exactitud de los tres conjuntos · 17 Especificidad (12, figura rehecha) · 18 MS4 frente a tratar a todos (13; 3 paneles) · 19 MS4 sensibilidad a la exactitud (14; falsos negativos, sin muertes) · 20 Rochester como comparador (16) · 21 Condiciones (17, sin cambios) · 22 Conclusiones (18 rehecha) · 23 Respaldo edad (19). Eliminada: frontera costo-muertes (15).

## Figuras nuevas o rehechas y fuentes
- R1_puntos: sin cambio de datos; se agregó el rótulo "Regla PECARN" (MS1 Tabla 2).
- R5_especificidad_ceac (d17): reemplaza el mapa de colores por una comparación de especificidades PCT/PCR en los tres conjuntos (MS4 Tabla S5A) + curva CEAC (ms2_outputs/fig3_ceac.csv).
- M2_F1_costo_efectividad (d15): costo frente a IBI sin detectar y costo por AVAC en veces del umbral (10,6; 13,7; 95,8). MS2 Tabla 2. No hay AVAC por estrategia en la tabla verificada, por eso no es el plano costo-AVAC; el autor puede pedirlo.
- M3_F3_razon_recuentos (d12): n_bronquiolitis / n_alta plausibilidad por año, de S4_rate_ratio_by_year_and_period.csv (numerador J20-J22). 2015-2021: 199/210 = 0,9; 2022-2024: 1.691/469 = 3,6. Por 1.000 atendidos: 21,2 frente a 3,5 (razón de tasas 0,1665 [0,150-0,185]); 2024: 26,3 frente a 4,4. La razón de recuentos es cálculo mío; el MS3 reporta la razón de tasas.
- M4_F1_vs_tratar_a_todos (d18): bia_TratarATodos_menos_alternativa.csv (combinadas, CENTRAL, media, 3 años, MS2 original). AAP con PCT: gasto 1.283,6 M [562,9; 2.318,5], hospitalizaciones 594,6 [582,1; 606,9], falsos negativos adicionales 2,61 [1,31; 4,40]. Sin muertes.
- M4_F2_sensibilidad_exactitud (d19): mismas métricas, tres conjuntos; sin muertes.
- M4_F4_vs_Rochester (d20): ref_Rochester/bia_Rochester_menos_alternativa.csv. Coincide con la Tabla S6 de MS4; no se calculó nada nuevo. AAP con PCT: gasto menor 110,2 M [-54,5; 343,7], P(menos costo) 0,874, hospitalizaciones evitadas 112,3 [86,4; 137,5], falsos negativos 2,45 menos [0,09; 5,61]. PECARN: -28,7 M [-147,1; 134,9], 54,4 [25,0; 83,4], 3,55 menos [0,91; 6,92]. Step-by-Step: 2,1 M [-157,4; 229,1], 102,3 [72,1; 133,0], 2,78 menos [0,16; 6,07]. AAP con PCR (no se muestra, se dice en notas): 103,1 M más que Rochester, 14,2 hospitalizaciones más.
- Diapositivas 5 y 16 (nativas): umbrales de reglas tomados de MS1 (descripción), MS2 Métodos y Orfanos (PECARN original PCT 1,71; actualizado 0,5). Combinadas: PCT 90,5/55,2, PCR 96,2/43,6; REVISE II 92,4/63,4 y 95,8/36,7; individuales 87,7/46,7 y 98,7/50,7 (MS4 Tabla S5/S5A).

## Para el autor / revisor
1. Confirmar umbrales de la diapositiva 5 y que PECARN se presente con los umbrales actualizados.
2. Muertes: ya no aparecen en pantalla. El manuscrito 4 exige nunca presentar gasto sin consecuencias; aquí se mantienen hospitalizaciones y falsos negativos, y las muertes están en notas y como límite en las conclusiones. Confirmar que acepta ese equilibrio.
3. Rochester: la ventaja de la ruta con PCT en falsos negativos depende de la sensibilidad de Rochester (0,816, una cohorte); está en la diapositiva. PECARN y Step-by-Step salen de la Tabla S6.
4. Respaldo: no tengo preferencia distinta; edad al final, tras conclusiones, rotulada "Respaldo".
5. Rionegro: "cuando la PCT aún no se usaba" se apoya en 9 recuentos nacionales (2015) y 60 (2016) y en que la cohorte midió PCR; el autor debe confirmar que lo respalda para su centro.
6. Densidad: 22 diapositivas principales en 27,5 min; las diapositivas 3 y 21 pueden acortarse si se necesita margen.
7. Pendientes del autor sin cambio: razón Se/Sp del modelo frente a MS1 (90,5/55,2 y 92,9/52,8) y origen de 77/78.
