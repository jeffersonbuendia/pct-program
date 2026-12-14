# Revisión editorial MS4, ronda 1 (editor internacional simulado)

Manuscrito: "Budget impact of adopting the 2021 American Academy of Pediatrics pathway with procalcitonin for febrile infants aged 29 to 60 days in Colombia, with the clinical consequences that accompany it" (ms4/manuscript_v1/MS4_BIA_PCT_v2.docx).
Fecha: 14/12/2026. Rol: editor senior de una revista Q1 de economía de la salud, con asesoría de un editor de pediatría. Las decisiones del autor de briefs/ms4_equipo_comun.md se aceptan como dadas, salvo donde se señala una incoherencia interna.

## Decisión: REVISIÓN MAYOR

## Resumen (5 líneas)
1. Es el primer BIA en lactantes febriles y el empeño en reportar siempre el costo junto a sus consecuencias clínicas es un mérito real. Las cifras de Resultados reproducen los CSV sin error: 62 recálculos, 0 discrepancias numéricas.
2. El problema de fondo es otro: la cifra principal de muertes (0,13) depende en un 73 % de un supuesto de mortalidad por bacteriemia tardía, bdd ~ U(0; 0,10). La propia evidencia que cita el texto lo contradice (Pruitt: 0 muertes en 184). Ese supuesto tampoco aparece en la Tabla 1B ni en el análisis univariado.
3. Los "conjuntos de especificidad" sustituyen también la sensibilidad. Así, el hallazgo "AAP+CRP pierde menos IBI con cohortes individuales" se atribuye a la especificidad cuando lo produce la sensibilidad. A esto se suma que la incertidumbre de exactitud del PSA (Beta con n = 8.172) es unas 30 veces más estrecha que el rango del análisis univariado (0,388-0,706).
4. Faltan elementos de reproducibilidad que exigen ISPOR 2014 y CHEERS 2022: costos unitarios, distribuciones del PSA, estructura del modelo y desglose del costo por categoría. Además, el modelo vive en un manuscrito no publicado.
5. Hay un error de atribución (ref. 21 no es del autor) y varias incoherencias menores. La novedad es real pero acotada: con un comparador de cota superior, el artículo encaja mejor en una revista regional o de servicios de salud que en Value in Health o PharmacoEconomics.

## Comentarios mayores

**M1. Mortalidad por bacteriemia tratada tarde (bdd): supuesto dominante, oculto y contradicho por la propia cita.**
- Ubicación: Abstract (Results); Methods, "Uncertainty and scenarios"; Table 1B, fila "Mortality scenario"; Results, "Main result" y "Expected deaths"; Discussion, párrafo 1 ("2 of 184 and to no deaths (3)").
- Problema: la cifra principal de muertes, 0,13 por 1.000 (IC 0,02-0,35), sale de un PSA con bdd ~ U(0; 0,10), es decir, una media de 5 % de muertes en cada bacteriemia que se pasa por alto (ms2_model_bia.py, psa_bia). Lo recalculé. Por cada falso negativo, la meningitis tardía aporta 0,2029 × 0,0708 × (2 − 1) = 0,0144 muertes y la bacteriemia aporta 0,7971 × 0,05 = 0,0399. Por tanto, cerca del 73 % de la mediana de muertes viene de bdd.
- La ref. 3, citada en la Discusión, informa 0 muertes y 2/184 desenlaces adversos en lactantes de término, de buen aspecto, con bacteriemia sin meningitis. Confirmado en PubMed (doi:10.1016/j.jpeds.2018.08.066).
- La Tabla 1B describe el escenario original como "bdd = 0" y omite la U(0; 0,10). El análisis univariado (Table S4, Figure 3) no incluye bdd. La cifra principal queda así sostenida por un parámetro sin fuente, invisible en la tabla de parámetros y en conflicto con la evidencia citada.
- Acción exigida:
  - (a) declarar bdd ~ U(0; 0,10) en Table 1B y en Methods, con su justificación o con la etiqueta "supuesto sin fuente";
  - (b) añadir bdd al análisis univariado de muertes;
  - (c) en el Resumen, dar junto a 0,13 la mediana recalibrada (0,03; 0,003-0,11) o el valor con bdd = 0 (0,04), indicando qué la separa;
  - (d) conciliar el párrafo 1 de la Discusión con el modelo, o eliminar la cita de Pruitt como apoyo tranquilizador.
- Esto no cambia la decisión del autor de usar la mediana PSA como cifra principal. Exige que se vea de qué depende.

**M2. Los "specificity sets" cambian también la sensibilidad, y el hallazgo clave se atribuye mal.**
- Ubicación: Abstract ("with individual-cohort specificity, AAP+CRP ... missed fewer IBI"); Methods, "Uncertainty and scenarios"; Table 1B, fila "Specificity sets"; Results, "Specificity source and the two AAP pathways"; Table 3B; Table S8; Figure S1; Discussion, párrafo 2; Conclusions.
- Problema: en ms4_bia.py (línea 51), el conjunto "cohortes individuales" fija AAP+PCT en Se 50/57 = 0,877 y AAP+CRP en Se 77/78 = 0,987; REVISE II fija Se 97/105 y 113/118.
- Los falsos negativos de Table 3B y S8 (−3,38; −0,35; −2,10; −1,17) solo pueden salir de un cambio de sensibilidad. Lo recalculé: 3,377 = 1000 × 0,025 × (1 − 0,877) × 1,1. La frase "with specificity taken from individual cohorts ... AAP+CRP ... missed fewer IBI" es, por tanto, incorrecta en su mecanismo.
- Acción exigida: renombrar como "accuracy sets (sensitivity and specificity)" en todo el texto, las tablas, la Figure S1 y CHEERS item 18. Reescribir el Resumen y la Discusión (párrafo 2) atribuyendo la diferencia en IBI perdidas a la sensibilidad, y añadir a la Tabla 1A los pares Se/Sp de cada conjunto.

**M3. Incertidumbre de exactitud incoherente entre Table 1A, el PSA y el análisis univariado.**
- Ubicación: Table 1A (IC de Wilson); Methods, "Uncertainty and scenarios"; Results, "What drives the cost reduction"; Table S4; Figure 3a.
- Problema 1: el PSA muestrea Sp de AAP+PCT ~ Beta con n = 8.172. Eso da un IC de 0,541-0,563 (Wilson, recalculado exacto).
- Problema 2: el análisis univariado usa 0,388-0,706 sin indicar la fuente. Proviene del análisis univariado de MS2 (BIA_protocolo.md, línea 118). Es unas 30 veces más ancho y produce el segundo mayor efecto sobre el costo (848,0 a 1.692,7 M).
- Problema 3: los IC de sensibilidad de la Table 1A son Wilson sobre conteos crudos (TP/(TP+FN)), no sobre la estimación combinada que figura como punto. Para PECARN el punto es 0,945, pero el IC [0,905; 0,992] está centrado en 71/73 = 0,973. Para AAP+CRP el IC [0,927; 0,986] se centra en 151/156 = 0,968, mientras el punto es 0,962. Los IC de especificidad, en cambio, usan el punto combinado × n.
- Problema 4: una Beta con n igual a la suma de cohortes ignora la heterogeneidad entre estudios del metaanálisis. Por eso los intervalos de hospitalizaciones (582-607) y de falsos negativos de la Tabla 2 son artificialmente estrechos, y la frase "the ordering of consequences is clearer" (Results, "Differences among alternatives") descansa en esa precisión ficticia.
- Acción exigida:
  - (a) declarar la fuente del rango 0,388-0,706 (y de 0,848-0,942);
  - (b) calcular los IC de la Table 1A de forma coherente con el punto, o reportar los IC del metaanálisis (33);
  - (c) reconocer como limitación que el PSA no refleja la heterogeneidad de la exactitud, o rehacerlo con distribuciones de ancho coherente con el metaanálisis (decisión del autor, porque toca MS2);
  - (d) moderar "the ordering of consequences is clearer".

**M4. Reproducibilidad: faltan costos unitarios, distribuciones del PSA, estructura del modelo y desglose del costo (ISPOR 2014; CHEERS 2022, ítems 14, 16 y 22).**
- Ubicación: Methods, "Costs and model inputs"; Table 1B; Table S2.
- Problema: el modelo se presenta como "reused without modification" de un manuscrito en revisión (22), que el lector no puede consultar.
- No se reportan:
  - los costos unitarios SOAT (cama 383.500 COP más 91.600 COP diarios, punción lumbar 292.800 COP, hemocultivo, etc.);
  - el costo de cada episodio (falso positivo, bacteriemia, meningitis, retorno del falso negativo);
  - las distribuciones del PSA (prevalencia Beta(27; 1.055), pmen Beta(71; 279), mortalidad Beta(8; 105), RRd lognormal, estancia del falso positivo gamma con CV 0,375, bdd U(0; 0,10), precio de PCT U(±40 %), etc.);
  - un diagrama del árbol.
- ISPOR 2014 pide detalle suficiente para replicar y presentar los resultados en el formato del decisor. Falta el desglose por categoría de costo: pruebas, hospitalización, antibióticos, secuelas. Precisamente ese desglose sustentaría la afirmación central de que el costo se mueve por los ingresos y no por la prueba. Los CSV ya traen días-cama, punciones y días de antibiótico.
- Acción exigida:
  - (a) una tabla suplementaria de costos unitarios y episodios con su código SOAT;
  - (b) una tabla de parámetros con distribución, parámetros y fuente (o "assumption");
  - (c) una figura del árbol de decisión;
  - (d) una tabla de impacto anual desagregado por categoría de costo, con los totales de cada escenario y no solo las diferencias;
  - (e) corregir la Table S2: los ítems 14, 16, 17 y 22 hoy no se cumplen.

**M5. Prevalencia de IBI de 2,5 %, posiblemente inflada frente a la epidemiología que cita la Introducción.**
- Ubicación: Methods, "Costs and model inputs"; Discussion, párrafo 1 ("about 25 IBI per 1,000").
- Problema: la Introducción cita bacteriemia de 1,1 % y meningitis de 0,2 % a los 29-60 días (ref. 1), y bacteriemia de 1,6 % en el segundo mes (ref. 2). El modelo usa una prevalencia de IBI de 2,5 % (Beta(27; 1.055)) sin fuente en este manuscrito.
- Los falsos negativos y las muertes escalan casi linealmente con la prevalencia. Con 1,5 %, los falsos negativos de AAP+PCT bajan de 2,61 a 1,57 (Table S4).
- Acción exigida: citar la fuente del 2,5 % o justificar la discrepancia con las refs. 1 y 2. Si no hay fuente local, presentar las consecuencias clínicas principales también con una prevalencia de 1,5 %.

**M6. Error de atribución en la Introducción.**
- Ubicación: Introduction, párrafo 2 ("the author has reported ... the cost drivers of community-acquired neonatal infection ... (21)").
- Problema: según PubMed, la ref. 21 es de Agudelo SI, Molina CF, Gamboa ÓA y Suárez JD (Biomedica 2021; doi:10.7705/biomedica.5196). El autor del manuscrito no figura entre ellos. Agente C la marcó "OK" porque verificó la cifra, no la autoría.
- Acción exigida: reescribir como trabajo de otros autores. Revisar toda frase "the author has reported" o "our".

**M7. Coherencia de la métrica de vida y de las razones con la regla de muertes del propio autor.**
- Ubicación: Results, "Expected deaths" ("AAP+PCT would lose 2.9 life-years ... (0.7 at 5%)"); Table 3A, última columna; README.
- Problema: los 2,9 años de vida y la razón de 446,5 M por año de vida perdido salen del valor determinista con bdd = 0 (0,0375 × 76,6 = 2,87, recalculado), que el propio manuscrito define como extremo inferior. Con la mediana de muertes (0,131), la pérdida sería de unos 10,0 años de vida.
- La Tabla 3A mezcla un punto determinista con un IC PSA (446,5 [36,6; 755,4]), cuyo punto queda en el extremo alto del intervalo.
- La Table S9 (población nacional) reporta solo las muertes deterministas.
- Acción exigida: usar la mediana PSA para años de vida y razones, como para las muertes, o rotular explícitamente el valor como extremo inferior. Añadir a la S9 la mediana PSA escalada.

**M8. Pertinencia de las fuentes de exactitud para 29-60 días y para el umbral de neutrófilos.**
- Ubicación: Methods, "Strategies, comparator and adoption"; Table 1A.
- Problema 1: el combinado de PECARN incluye Aronson 2025 (38), un estudio solo de 61-90 días, y Burstein 2025 (9), cuyo título es "without serum procalcitonin". PECARN requiere PCT. Debe explicarse qué contribuyó Burstein a PECARN.
- Problema 2: el combinado de AAP+CRP mezcla Burstein 2025, que usa ANC ≤ 5.200 según el resumen de PubMed (doi:10.1542/peds.2024-068200), con Yankova, que usa ANC > 4.000. El texto solo menciona el umbral de Yankova.
- Problema 3: el conjunto de "cohortes individuales" de AAP+CRP usa Se 77/78. Burstein 2025 informa 38 IBI con sensibilidad de 100 %, de modo que 77/78 no corresponde a esa cohorte; sí corresponde la Sp 989/1.949 (50,7 %).
- Problema 4: Eraslan (36) es una cohorte de 28-90 días.
- Acción exigida:
  - (a) una tabla suplementaria por cohorte con edad, n, TP, FN, TN, FP y umbrales;
  - (b) explicar el origen de 77/78;
  - (c) decir que AAP+CRP combina dos umbrales de ANC;
  - (d) añadir un análisis de sensibilidad de PECARN sin la cohorte de 61-90 días.

## Comentarios menores
1. **Abstract.**
   - "AAP+CRP spent less (COP 1,262.6 against 1,056.9 million)": son reducciones frente a tratar a todos, no gastos. Reescribir como "reduced spending more".
   - Falta la cifra del escenario con Rochester como referencia (110,2 M, IC −54,5 a 343,7, P = 0,87). El autor la mantiene en suplemento, pero una línea en el Resumen haría honesto el "shrink if current practice is less aggressive".
2. **Tiempo verbal.** Results, "Main result": "would have cost / would have missed" para un horizonte 2027-2031. Usar "would cost / would miss".
3. **Table 1A.**
   - Tratar a todos incluye punción lumbar en el modelo (ep_fp suma SOAT lp), pero la tabla no la lista.
   - La columna de costo por paciente está descontada y es de por vida, mientras el BIA no se descuenta; esto confunde. Mover la columna a un suplemento.
   - Methods dice "bacteremia of 6.5 to 10 days" y el caso base es de 7 días; declarar el valor base.
4. **Table S4.**
   - Nota: "Parameters not listed as varying ... have exactly zero effect", pero sí están listados. Reescribir.
   - Falta la columna de muertes. Esto rompe la regla del autor de no presentar costo sin sus consecuencias. Las filas de letalidad y RR, que solo afectan muertes, hoy muestran efecto nulo en costo y nada más.
5. **CHEERS (Table S2).**
   - El ítem 18 (heterogeneidad) lista escenarios de exactitud y de adopción, que no son heterogeneidad entre subgrupos. Declarar "not assessed".
   - El ítem 1 no nombra al comparador.
   - El ítem 10 depende de un pendiente. El resumen de Sullivan 2014 en PubMed no lo resuelve; hay que verificarlo en el texto completo.
6. **Tarifas SOAT como precio del pagador.** El SGSSS rara vez paga SOAT pleno, porque los contratos de las EPS suelen pactarse con descuento. Añadirlo como limitación, junto al pago por UPC ya mencionado. El ±25 % en la tarifa de cama lo cubre solo en parte.
7. **Discusión, párrafo 2.** "consistent in direction with published cost evaluations", seguido de varios estudios discordantes, es una sobreafirmación. Mejor: "Direct comparison is not possible; cost evaluations disagree ...".
8. **Discusión, párrafo 1.**
   - La estructura "For the clinician ... For the payer ... For public health ..." suena a plantilla.
   - "compatible with adopting the guideline if return visits and follow-up are secured" es una recomendación normativa que el BIA no evalúa (no modela el seguimiento). Atenuar.
9. **Repetición defensiva.** "not a saving" o "is structural" aparece unas 7 veces (Abstract, Main result, nota de la Tabla 2, Discusión párrafos 1 y 2, Conclusions). Dejarlo en Methods, Results, una vez en la Discusión y en las Conclusiones.
10. **Results.**
    - El primer párrafo de "Cost reduction per consequence" abre con detalle numérico, no con el hallazgo. Sugerencia: "AAP+PCT exchanged cost for missed infections at an intermediate rate among the alternatives".
    - "Population extrapolation" y "Scenario with Rochester as reference" abren con un condicional; abrir con el hallazgo.
11. **Ortografía mixta.** "paediatric/pediatric", "bacteraemia/bacteremia", "favours/favors", "centre/center". Unificar en inglés de EE. UU.
12. **Monedas.** Dionisopoulos (14) da costos sin moneda; indicar CAD. Condra (12) son cargos, no costos; ya dice "charge", mantenerlo así.
13. **Table S9.** Además de las muertes (comentario M7), la nota dice "overstates later years if births decline": precisar que la tendencia de nacimientos en Colombia es descendente, si hay dato del DANE.
14. **Table 3A, nota.** "computed only in draws with fewer expected deaths under Treat-all (99.9 %)": la inversa, cuyo denominador es el costo, no necesita ese condicionamiento (ya señalado en R8, N1). Incluir todos los sorteos o justificar.
15. **Figure 3b.** La recta entre USD 120 y 383 es una extrapolación; está en guiones, pero la leyenda debe decirlo.
16. **Verificación.** Step-by-Step y PECARN no tienen recálculo independiente (Methods, "Verification and software"). Hacerlo, porque es barato.
17. **Pendientes.** Quedan 21 marcadores [AUTHOR TO COMPLETE/CONFIRM]. Los críticos para el envío son: fuente del TRM, referencia SOAT, manual IETS, DANE, fe de erratas de Yankova (PMID 40562411), papel de la ref. 37 y la fracción elegible.

## Cifras recalculadas (código propio sobre ms4/outputs/bia/*.csv, ms4/code y ms4/manuscript_v1/build_tablas.py)
Resultado: 62 cifras comparadas. Ninguna discrepancia numérica frente a los CSV. Sí hay discrepancias de método o de etiqueta, señaladas con (!).

| # | Cifra del manuscrito | Recalculado | Resultado |
|---|---|---|---|
| 1-3 | AAP+PCT 3 años: costo 1.283,6 [562,9; 2.318,5] | 1.283,61 [562,87; 2.318,52] | OK |
| 4-5 | Falsos negativos −2,61 [−4,40; −1,31] | −2,6125 | OK |
| 6 | Hospitalizaciones 594,6 | 594,63 | OK |
| 7-9 | Muertes, mediana −0,131 [−0,349; −0,023] | −0,1309 [−0,3495; −0,0231] | OK |
| 10 | Muertes deterministas −0,0375 | −0,03753 = 2,6125 × 0,2029 × 0,0708 | OK |
| 11-15 | Costo a 3 años: Rochester 1.173,4; Step-by-Step 1.175,6; PECARN 1.144,7; AAP+CRP 1.070,3 | 1.173,43 / 1.175,57 / 1.144,70 / 1.070,32 | OK |
| 16-19 | Falsos negativos −5,06 / −2,28 / −1,51 / −1,05 | iguales | OK |
| 20-23 | Medianas de muertes −0,258 / −0,109 / −0,069 / −0,049 | iguales | OK |
| 24 | Tratar a todos, 9.081,1 M; 7.797,5 M con la transición | 9.081,11; diferencia 7.797,5 | OK |
| 25 | Unos USD 370.000 | 370.091 | OK |
| 26 | P(costo > 0) = 1,0 | 1,0 en las cinco alternativas | OK (estructural) |
| 27-30 | Adopción plena: 1.167,2 / −2,38 / 540,6 / −0,119 | 1.167,15 / −2,375 / 540,58 / −0,1190 | OK |
| 31 | 540 ingresos menos por 1.000 (Discusión) | 1000 − (25 × 0,905 + 975 × 0,448) = 540,6 | OK |
| 32 | 2,4 IBI por 1.000 (9,5 % de 25) | 2,375 | OK |
| 33-35 | Adopción lenta 700,2, rápida 1.983,7, 5 años 2.625,0 | 700,2 / 1.983,7 / 2.625,0 | OK |
| 36-40 | Serie anual de AAP+PCT, 233,4 → 699,8 (2027-2031) | 233,43 / 466,80 / 583,38 / 641,58 / 699,76 | OK |
| 41 | 5,3 IBI a 5 años | −5,34 | OK |
| 42-44 | Razón por falso negativo 491,3; por muerte (mediana) 9.414,6; inversa 0,106 | 491,33 = 1.283,61 / 2,6125; 9.414,6; 0,1062 | OK |
| 45-46 | Rochester 231,9 / 0,222; AAP+CRP 1.024,2 / 0,047 | iguales | OK |
| 47-48 | Años de vida 2,9 (0 %) y 0,7 (5 %); 446,5 M por año de vida | 2,875 / 0,731 / 446,5 | OK numérico (!) M7: usa el extremo inferior |
| 49-52 | Especificidad REVISE II: PCT 1.502,1 / −2,10; CRP 887,8 / −1,17 | 1.502,06 / −2,095; 887,76 / −1,165 | OK numérico (!) M2: incluye cambio de Se |
| 53-54 | Cohortes individuales: PCT 1.056,9 / −3,38; CRP 1.262,6 / −0,35 | 1.056,94 / −3,377; 1.262,59 / −0,353 | OK numérico (!) M2 |
| 55 | Recalibrada, PCT mediana 0,03 [0,003; 0,11] | −0,0335 [−0,1110; −0,0035] | OK |
| 56 | Rochester como referencia: 110,2 [−54,5; 343,7]; P = 0,87; 2,45 [0,09; 5,61]; 112,3; CRP −103,1 | iguales; P = 0,8737 | OK |
| 57 | N nacional 1.825 / 4.019 / 6.790; tasa de Nueva York 11,5 | 1.825 / 4.019 / 6.790; 30.035 / 2.613.175 = 11,49 | OK |
| 58 | Nacional AAP+PCT: 2.342 / 5.159 / 8.716; −4,8 / −10,5 / −17,7; 1.085 / 2.390 / 4.038 | iguales | OK |
| 59 | Barrido de precio: 1.355,0; USD 97 → 1.091,6; empate USD 383,15 = COP 1.328.920 | iguales | OK |
| 60 | Análisis univariado: Sp 848,0-1.692,7; estancia 667,8-1.899,4; cama 1.057,1-1.510,2; precio 1.212,3-1.354,9 | iguales | OK numérico (!) M3: fuente del rango |
| 61 | Table 1A, IC de Sp (5 estrategias) | Wilson(p combinado, n): idénticos | OK |
| 62 | Table 1A, IC de Se (5 estrategias) | No reproducen Wilson(p combinado, n): PECARN [0,867; 0,978] frente a [0,905; 0,992] impreso; sí reproducen Wilson sobre conteos crudos | (!) M3 |
| extra | Costo por paciente en COP (Table 1A) | USD × 3.468,37: diferencias de 0,1-0,7 mil COP por usar USD redondeado | OK |

## Citas verificadas en PubMed (muestra de 8, además del informe de C)
- Ref. 3 (Pruitt; 10.1016/j.jpeds.2018.08.066): 12,0 %, 40,8 %, 71/350 = 20,3 %, 2/184 sin muertes. OK, y sostiene M1.
- Ref. 9 (Burstein; 10.1542/peds.2024-068200): 38/1.987 IBI, ningún IBI perdido, ANC ≤ 5.200. OK, y sostiene M8.
- Ref. 13 (Byington; 10.1542/peds.2012-0127): 7.178 → 5.979, ningún SBI perdido. OK.
- Ref. 14 (Dionisopoulos; 10.1093/pch/pxac083): 2.476 / 3.266 / 323 y 10,7 %. OK; moneda no indicada.
- Ref. 21 (Agudelo; 10.7705/biomedica.5196): el contenido es correcto, pero la autoría es ajena. M6.
- Ref. 25 (Garnfeldt; 10.1371/journal.pone.0293544): inversión de EUR 1,90 por paciente en el caso base y afiliación a Roche. OK.
- Ref. 30 (Sullivan; 10.1016/j.jval.2013.08.2291): el resumen no trata el descuento; sigue pendiente el texto completo.
- Ref. 47 (Aronson 2019; 10.1097/PEC.0000000000001421): 92,7 % y 94,1 %. OK.

## Escritura y estructura
- La Discusión tiene 5 párrafos con la estructura pedida, y la limitación del comparador está bien expuesta.
- La regla de "primera oración = hallazgo" se cumple en 6 de 9 subsecciones de Resultados (ver menor 10).
- El lenguaje es clínico y preciso. No hay viñetas en la prosa.
- Hay rastros de plantilla en la triada de la Discusión y en las advertencias repetidas (menores 8 y 9).

## Novedad, relevancia e idoneidad de revista
- Novedad: es el primer BIA de estrategias de estratificación en lactantes febriles (la Table S1 lo documenta). La relevancia para el decisor colombiano está limitada por el comparador de cota superior y la población supuesta.
- Value in Health y PharmacoEconomics: es poco probable que lo acepten sin una práctica actual medida.
- Opciones realistas:
  - Value in Health Regional Issues (LatAm), probablemente la de mejor encaje;
  - Cost Effectiveness and Resource Allocation (allí está MS2, lo que facilita la lectura conjunta);
  - BMC Health Services Research;
  - Expert Review of Pharmacoeconomics & Outcomes Research.
- En pediatría, Hospital Pediatrics solo con un formato breve centrado en las consecuencias clínicas.

## Qué se espera en la ronda 2
1. Una carta de respuesta punto por punto a M1-M8 y a los menores.
2. Los cambios en el texto, las tablas y las figuras regenerados desde el código, de modo que check_tablas.py y verify_v2.py den 0 discrepancias.
3. Las nuevas tablas suplementarias exigidas en M4 y M8.
4. bdd visible en la Tabla 1B y en el análisis univariado.
5. El escenario "accuracy sets" bien rotulado.
6. La ref. 21 corregida.
7. Los años de vida y las razones coherentes con la mediana.
8. La lista de [AUTHOR TO COMPLETE] reducida a lo que solo el autor puede dar.

En la ronda 2 volveré a recalcular las cifras modificadas y a verificar CHEERS ítem por ítem.
