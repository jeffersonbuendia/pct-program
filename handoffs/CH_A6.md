# CH_A6: charla v6 (Agente 2), aplica R3

Entregables: deck/v6/Charla_PCT_v6.pptx (20 diapositivas + 1 de respaldo), Charla_PCT_v6.pdf, guion_charla_v6.md (24,3 min + 2 de preguntas). Código: deck/v6/code/fig_v6.py, compose6.py, datos_*.csv. Renderizado y revisado: sin texto cortado ni solapes; cuerpo a 18 pt o más (tablas a 16 pt). COI (d2) y condiciones (d19) sin cambios. Sin git push.

## Orden v6 (entre paréntesis, v5)
1 título · 2 COI · 3 hilo · 4 PCT sola (4) · 5 tres reglas (5) · 6 puntos PECARN (6) · 7 forest (7) · 8 Rionegro (8) · 9 crecimiento (9) · 10 difusión, ahora con gráfico (10) · 11 FUSIÓN bronquiolitis/IRA baja + razón de recuentos (11+12) · 12 antecedentes (13) · 13 FUSIÓN tabla + figura MS2 (14+15) · 14 tres conjuntos de exactitud (16) · 15 especificidad (17) · 16 MS4 frente a tratar a todos (18) · 17 sensibilidad a la exactitud (19) · 18 Rochester (20) · 19 condiciones (21) · 20 conclusiones (22) · 21 respaldo edad (23).

## Cambios por hallazgo de R3
- M1/M2 (d18): Rochester con cuatro alternativas (incluye AAP con PCR: gasto -103 M, hospitalizaciones -14, 4,0 falsos negativos menos). Título neutro; viñeta: Rochester 0,816 viene de una cohorte, se invierte desde ~0,91, con 0,927 (Aronson) AAP con PCT tendría 0,55 más (umbral_Se_Rochester.csv). Falsos negativos mostrados como "evitados" en positivo; paneles con "(negativo = gasta más / más)". Sin afirmar superioridad. Cifras de la Tabla S6.
- M3 (d4): OR leídos como razones de odds: sensibilidad ~51 % a ~90 %, especificidad ~94 % a ~61 % (cálculo ilustrativo, declarado); desenlace rotulado como IBG.
- M4 (d8): título "antes de la difusión de la PCT"; recuadro "casi no aparecía (9, 60 y 63 recuentos en 2015-2017)"; [CONFIRMAR AUTOR] solo en el guion.
- M5 (d16, d20): una línea de muertes en texto, no en figura: 0,038 más con AAP con PCT en 3 años (mediana 0,131; 0,023 a 0,349), supuesto sin fuente directa. Notas: 0,038 es determinístico (cota inferior), 0,131 original, 0,034 recalibrada.
- M6 (d20): conclusiones incluyen el resultado frente a Rochester; "No se puede decir" reformulado ("que el gasto menor frente a tratar a todos sea el de la práctica real").
- Menores: 1 (d11: razón en dos barras por periodo, con n, sin barras de 2015-2016); 2 (bronquiolitis/IRA baja y J20-J22 en pie); 3-4 (d5: umbrales actualizados, subviñetas, definición de Rochester y tratar a todos); 5 (d13: dominada / dominancia extendida; la frontera usa IBI, la dominancia y múltiplos son por AVAC; etiquetas sin roce); 6 (d15: título "exactitud asumida", aclarado que el panel izquierdo es solo especificidad); 7 (d14: † unificado); 8 (d16 y d18: cifras en columna alineada a la derecha); 9 (d18: rótulos con signo); 10 (d10: gráfico por enfermedad, tasa 2024 y crecimiento anual; se dice que no es comparable con MS3); 11 (d4 remarcado en notas); 12 (85 % en texto y figura); 13 (notas d16 distinguen determinístico, original y recalibrada); 14 (d11: 33,5 % es 2015-2025 acumulado; 2025 solo = 35,95 %; aclarado en pie y nota).
- Tiempo: fusiones d14+d15 y d11+d12, d2 y d3 a 0:45.

## Figuras nuevas (fig_v6.py)
M3_F4_bronq_razon (S16, S4), M3_F5_difusion (extraccion_A1: tasa 2024 por 1.000: 164/88/19/8,6/1,6; crecimiento 34,1/55,6/69,3/65,4/87,5 %), M2_F2_costo_ibi (MS2 Tabla 2), M4_F5_vs_TaT (bia_TratarATodos), M4_F6_vs_Rochester (ref_Rochester).

## Para el autor
Confirmar disponibilidad de PCT en su centro en 2015-2017; la tabla MS2 de d13 omite la columna de ingresos por espacio (está en MS2 Tabla 2); pendientes sin cambio: Se/Sp del modelo frente a MS1 y origen de 77/78. La difusión (d10) toma las cifras de la extracción A1 del manuscrito en preparación; el gráfico por enfermedad usa esos valores, no un CSV.
