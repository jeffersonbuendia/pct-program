# MS4. Analisis de impacto presupuestal (BIA) de la via AAP-2021 con procalcitonina (PCT), lactantes febriles de 29-60 dias, Colombia

Perspectiva: pagador SGSSS. Sin descuento. COP 2026. Construido sobre el modelo de costo-utilidad MS2 (sin modificarlo).
REFERENCIA (practica actual): TRATAR A TODOS. La version previa, con Rochester como referencia, esta en `ref_Rochester/` (VERSION PREVIA; no mezclar con esta).

## Guia de lectura clinica (todas las diferencias son "Tratar a todos - alternativa")
1. Costo y hospitalizaciones POSITIVOS: la alternativa gasta / hospitaliza menos que tratar a todos.
2. Falsos negativos NEGATIVOS: la alternativa deja pasar mas lactantes con infeccion bacteriana invasiva (IBI) clasificados como bajo riesgo en la primera consulta.
3. Muertes por tratamiento tardio NEGATIVAS: la alternativa produce mas muertes esperadas por ese retraso.
4. Un menor gasto NUNCA es un ahorro neto por si solo: se compra con falsos negativos y muertes esperadas. Costo y consecuencias se leen siempre juntos.
5. Las muertes son esperadas por el modelo, nunca contables en un caso real.
6. Premisa: practica actual = tratar a todos (todos hospitalizados con antibiotico, 0 falsos negativos). Si la practica real es menos agresiva (Rochester u otra), los ahorros son MENORES.

Definiciones. Falso negativo = IBI clasificada como bajo riesgo en la primera consulta (por 1000 lactantes con fiebre sin foco). Muertes por tratamiento tardio = muertes de la estrategia menos muertes de Tratar a todos (>= 0 en cada estrategia salvo en los sorteos PSA con RRd < 1, 0,1 % del PSA original y 1,0 % del recalibrado, donde el retraso protege; la diferencia TA - alternativa es <= 0). Hospitalizaciones por 1000 lactantes elegibles.

Tabla de lectura clinica (ejemplo AAP+PCT, adopcion media, 3 anios, por 1000, combinadas, mortalidad original):
| Columna | Valor | Lectura |
|---|---|---|
| Costo | +1.283,6 M COP | AAP+PCT gasta 1.284 millones menos que tratar a todos |
| Falsos negativos | -2,61 | deja pasar 2,6 IBI mas por 1000 |
| Hospitalizaciones | +594,6 | hospitaliza 595 lactantes menos por 1000 |
| Muertes por tratamiento tardio | -0,0375 (punto, bdd = 0; mediana PSA -0,131) | 0,04 a 0,13 muertes esperadas mas por 1000 |

## Premisa de referencia
Tratar a todos es la cota superior de hospitalizacion (h = 1000 por 1000). La ausencia de dano por sobretratamiento en el modelo FAVORECE a Tratar a todos (la referencia): subestima su costo clinico y, por tanto, el valor de las alternativas. Rionegro incluyo solo lactantes hospitalizados (no mide a quienes no ingresaron). El anclaje de Rionegro (85 % hospitalizado con antibiotico) es solo PARCIAL, por seleccion. Es una premisa de la decision del usuario, no un hallazgo.

## Resultado central
Combinadas (MS2), mortalidad original (7,08 %, bdd 0), adopcion media (20/40/50/55/60 %), 3 anios acumulados, cohortes anuales de 1000. IC95 % PSA (3000 sorteos, semilla 20261208) entre corchetes.
| Alternativa | Costo (M COP) | Falsos negativos | Hospitalizaciones | Muertes tardio (punto, bdd = 0) [IC] | Muertes: mediana PSA |
|---|---|---|---|---|---|
| Rochester | +1.173,4 [592,9; 2.020,9] | -5,06 [-8,49; -2,72] | +482,3 [459,2; 505,9] | -0,0727 [-0,663; -0,047] | -0,258 |
| Step-by-Step | +1.175,6 [467,5; 2.217,9] | -2,28 [-4,40; -0,87] | +584,7 [563,7; 604,9] | -0,0328 [-0,324; -0,018] | -0,109 |
| PECARN | +1.144,7 [495,3; 2.087,9] | -1,51 [-3,52; -0,36] | +536,7 [517,5; 555,2] | -0,0217 [-0,240; -0,009] | -0,069 |
| AAP+PCR | +1.070,3 [507,4; 1.901,3] | -1,05 [-2,17; -0,35] | +468,1 [456,6; 479,9] | -0,0150 [-0,161; -0,008] | -0,049 |
| AAP+PCT | +1.283,6 [562,9; 2.318,5] | -2,61 [-4,40; -1,31] | +594,6 [582,1; 606,9] | -0,0375 [-0,349; -0,023] | -0,131 |

Muertes: el punto de la tabla fija bdd = 0 (retraso bacteriano sin muerte adicional), que es el EXTREMO INFERIOR del rango del PSA (bdd ~ U(0;0,10), media 0,05). Por eso el punto no es el centro del IC: cae en el percentil ~89-94 de la distribucion PSA en las cinco alternativas (AAP+PCT: punto -0,0375, mediana PSA -0,131; con bdd = 0,05 el determinista daria ~-0,142, casi la media PSA -0,145). Punto e IC describen modelos distintos; la cifra a reportar para muertes es la MEDIANA PSA con su IC. Medianas PSA (original, TA - alternativa): Rochester -0,258; Step-by-Step -0,109; PECARN -0,069; AAP+PCR -0,049; AAP+PCT -0,131.
P(costo TA - alternativa > 0) = 1,0 en las cinco: es ESTRUCTURAL (Tratar a todos hospitaliza al 100 % y cada alternativa evita episodios de falso positivo; costo minimo PSA +209 M), no un hallazgo ni una probabilidad de ahorro.
Escenario recalibrado (mortalidad triangular 2,8-4-8 %; bdd ~ Beta de media 0,5 %, p97,5 ~ 2 %; semilla 20261209): medianas PSA de muertes Rochester -0,065; Step-by-Step -0,028; PECARN -0,017; AAP+PCR -0,012; AAP+PCT -0,034 (rango 0,01-0,07 en magnitud); IC en el CSV y en el panel de muertes de la figura (naranja).
`hospitalizaciones` cuenta solo la hospitalizacion de la primera consulta (no reingresos ni estancias posteriores).

Indice de adopcion plena (anio indice, por 1000): Rochester +1.067,2 / -4,60 / +438,5 / -0,0661; Step-by-Step +1.068,9 / -2,075 / +531,5 / -0,0298; PECARN +1.040,8 / -1,375 / +487,9 / -0,0198; AAP+PCR +973,1 / -0,950 / +425,6 / -0,0136; AAP+PCT +1.167,2 / -2,375 / +540,6 / -0,0341.

## Costo evitado por consecuencia adicional (metricas de intercambio)
AAP+PCT frente a tratar a todos (3 anios, media). La razon COP por muerte tiene denominador cercano a 0 y el punto (bdd = 0) esta en el percentil ~93: se reporta primero la MEDIANA PSA y la inversa.
- Costo evitado por muerte tardia adicional: mediana PSA 9,4 mil M COP [IC95 % 2,8 mil M; 57,9 mil M] (punto con bdd = 0: 34,2 mil M). Rochester 4,5 mil M (punto 16,1); Step-by-Step 10,3 (35,9); PECARN 16,2 (52,7); AAP+PCR 21,2 (71,3).
- Inversa (metrica principal, denominador = costo evitado, acotado lejos de 0). Criterio: se calcula solo en los sorteos con muertes TA - alternativa < 0 (igual que la razon); se excluyen 0,1 % de los sorteos en el PSA original y 1,0 % en el recalibrado (RRd < 1: el retraso protege), ver `prop_PSA_con_razon_definida_muerte`. Muertes tardias adicionales por cada 1.000 M COP evitados: AAP+PCT mediana 0,106 [0,017; 0,357] (punto 0,029); Rochester 0,222 [0,039; 0,707]; Step-by-Step 0,097; PECARN 0,062; AAP+PCR 0,047. Razon por muerte definida en 99,9 % de los sorteos (`prop_PSA_con_razon_definida_muerte`).
- Costo evitado por falso negativo adicional: 491 M COP [196; 1.254] (Rochester 231,9 M; AAP+PCR 1.024 M); columna `prop_PSA_con_razon_definida_falso_negativo`.
- Anios de vida perdidos (0 / 3 / 5 %) en el CSV; con 0 %: -2,875 por 1000, 446,5 M COP por anio de vida adicional perdido (5 %: -0,731 anios; 1.756 M).
Esperanza de vida 76,60 / 29,46 / 19,48 anios (0 / 3 / 5 %).

## Motor y escenarios
- Motor: cohortes anuales de 1000 elegibles; costos por anio calendario; secuelas medicas t..H sin descuento y truncadas. mezcla = a_t * nueva + (1 - a_t) * actual; aqui actual = residual puro Tratar a todos (f = 1).
- Adopcion: media 20/40/50/55/60; lenta 10/20/30/35/40; rapida 40/60/70/75/80; plena 100 (anio indice). Horizontes 1 / 3 / 5 anios.
- Especificidades: combinadas (MS2) = central; REVISE II (PCT 97/105, 4225/6665; PCR 113/118, 872/2377) y cohortes individuales (PCT 50/57, 704/1507; PCR 77/78, 989/1949) = sensibilidad.
- Mortalidad: original = central; recalibrada (4 %, triangular 2,8-4-8 %) = sensibilidad (solo en la BIA).
- Archivo principal: `bia_TratarATodos_menos_alternativa.csv` (columnas absolutas, diferencias `*_TratarATodos_menos_alternativa`, metricas de intercambio, IC95 % PSA solo en combinadas, `rol` CENTRAL/sensibilidad, `adopcion`, `horizonte_anios` ('anio indice' o 1/3/5; tipo mixto, leer como texto).
- Serie anual: `bia_impacto_anual_TratarATodos_menos_alternativa.csv`, `fig_impacto_anual.png`.
- Nacional SUPUESTO (H3; N = 453.901 x tasa 6/11,5/17 por 1000 x proporcion elegible 0,67/0,77/0,88 = 1.825 / 4.019 / 6.790 por anio): `bia_nacional_TratarATodos_menos_alternativa_SUPUESTO.csv`. Con N base, Rochester 3 anios: +4.716 M COP, -20,3 falsos negativos, -0,292 muertes. N constante sobrestima 2027-2031.

## Figuras
- `fig_consecuencias_3anios.png`: 4 paneles (costo, falsos negativos, hospitalizaciones, muertes), cinco alternativas, 3 anios. Panel de muertes: barra = punto (bdd = 0), rombo = mediana PSA con su IC (negro original, naranja recalibrado).
- `fig_consecuencias_sensibilidad_especificidad.png`: igual con REVISE II y cohortes.
- `fig_impacto_anual.png`: serie anual.
- `fig_tornado_PCT_vs_TratarATodos.png` y `bia_tornado.csv` (el titulo da el punto de muertes con bdd = 0 y la mediana PSA): base 1.283,6 M; estancia de falso positivo 667,8-1.899,4; especificidad de AAP+PCT (0,388-0,706) 848,0-1.692,7; tarifa de cama 1.057,1-1.510,2; precio PCT +-40 % 1.212,3-1.354,9; USD 97,03 (umbral MS2, aparte, no es rango de incertidumbre; es MAYOR que el precio base de USD 46,7: 1.091,6 M es el impacto total a ese precio, 192,0 M menos que el caso base).
- `fig_precio_pct.png`, `bia_precio_pct_barrido.csv`: el costo cae linealmente con el precio; precio de empate frente a tratar a todos ~ USD 383. Las consecuencias no dependen del precio.
- `fig_frontera_costo_muertes.png`: frontera costo-muertes (analisis secundario por pares; el panel izquierdo usa escala 0,07 y el derecho 0,04; el escenario aparece en el titulo de cada panel como 'recalibrada BIA (mort 4%, bdd 0)', es decir el escenario deterministico del 4 %, no el PSA triangular).
- `secundario_mezclas/fig_Se_Rochester.png`: analisis secundario por pares (Rochester - AAP+PCT).
- `fig_Se_Sp_Rochester_alternativa.png`, `bia_Se_Sp_Rochester_alternativa.csv`: Rochester como alternativa frente a tratar a todos. Rochester iguala a AAP+PCT en falsos negativos con Se 0,905. Con Sp 0,445 (adopcion plena, anio indice) el costo TA - Rochester es ~+1.060-1.070 M y sube con la Sp hasta ~+1.430 M con Sp 0,598.

## Analisis secundarios (pares; orientacion "comparador - AAP+PCT", positivo = AAP+PCT reduce)
Archivos `umbral_*.csv`: comparadores puros (la fila Tratar a todos da +1.165,9 M, -2,375 falsos negativos y -0,0341 muertes: difiere levemente del central de adopcion plena, +1.167,2 M, porque aqui las secuelas se acumulan a 5 anios y RRd = 2 fijo), umbrales de Sp y Se (Se de Rochester 0,905 / 0,924 / 0,877; Sp* 0,487 / 0,484), cuadrantes (SO: AAP+PCT cuesta menos pero con mas muertes por tratamiento tardio; NE: cuesta mas pero con menos muertes; PCT domina; PCT dominada), `umbral_no_concluir.csv` (cuando NO se puede concluir: h desconocido cruza h*, cohortes individuales, RRd1, bdd=0, P(ambas)), frontera, notas PSA. Vs Rochester: P(ambas) 0,857; precio de empate USD 75,6; PCR->PCT empate USD 102,6.
Los analisis de mezclas (f*, h*, simplex) ya no responden la pregunta central: son SECUNDARIOS, en `secundario_mezclas/` (f* 0,484 / 0,586 / 0,333; h* 774 / 818 / 707). `bia_escenarios.csv`, `bia_escenarios_adopcion.csv`, `bia_impacto_anual_por_1000.csv` y `bia_nacional_rango_SUPUESTO.csv` contienen mezclas y escenarios residuales (PCR, Rochester) ILUSTRATIVOS (supuesto de practica actual, no dato).
Advertencia P(costo menor): aplica a mezclas y escenarios PCR->PCT, donde el signo depende del supuesto de practica actual; no a la comparacion central con tratar a todos, estructural, P = 1,0 no es un hallazgo.
Convencion de columnas: en los CSV `bia_*` y `umbral_*` restantes el prefijo `ref_menos_alt_` indica referencia/comparador MENOS alternativa/PCT (positivo = la nueva estrategia reduce).

## Declaraciones obligatorias
- La Se de Rochester (0,816; 71/87; IC 0,722-0,884; Sp 0,445, IC 0,424-0,466) proviene de UNA cohorte (Gomez 2016) y es pesimista.
- Premisa Rochester como practica actual: solo un SUPUESTO, ahora en `ref_Rochester/`.
- Cifras NY (30.035 / 2.613.175) leidas del resumen, pendientes de verificacion. DOI de P1/P3 inferidos.
- Sin dano por sobretratamiento en el modelo (favorece a Tratar a todos). Las muertes son esperadas, no contables. N constante sobrestima 2027-2031. Poblacion H3 SUPUESTO.

## Reproduccion (desde `ms4/code/`)
`python3 ms4_bia.py --final` (~70 s); `python3 verify_ms4_bia.py` (recalculo independiente Tratar a todos - {AAP+PCT, AAP+PCR, Rochester}, plena y media 3 anios; Step-by-Step y PECARN sin recalculo independiente); `python3 verify_umbrales.py`. El modelo MS2 y las funciones de `ms2_model_bia.py` no se modifican.
