# Revisión crítica BIA MS4, ronda 2 (13/12/2026)

Alcance: ms4/code/ms4_bia.py (v2), ms4/outputs/bia/* (README, CSV y 4 figuras), handoffs/S1.md (incluida la actualización H3), ms4/data_raw/H2_datos.csv, H2_notas.md, H3_poblacion_elegible.csv, H3_notas.md y ms4/BIA_protocolo.md. No modifiqué código ni datos.

Método: escribí un motor propio en /tmp/r2/indep.py y /tmp/r2/cmp.py sin importar nada de S1. Incluye:
- tarifas SOAT 2026, episodios y tabla de vida Gompertz-Makeham recalibrada;
- flujo de secuelas médicas sin el componente no médico;
- árbol de las 6 estrategias con los 3 juegos de especificidad;
- motor de cohortes anuales con adopción media 20/40/50/55/60.

Comparé contra bia_escenarios.csv, bia_impacto_anual_por_1000.csv y bia_nacional_rango_SUPUESTO.csv.

## Veredicto: NO PASA en su forma actual

La aritmética es exacta y la mayoría de los hallazgos de R1 están corregidos. Queda **1 bloqueante nuevo**: la calibración por h es incorrecta en los escenarios de especificidad alternos. Además hay 5 hallazgos mayores de validez y de presentación. Las correcciones son mecánicas (estimo menos de 1 h). Tras corregirlos, el BIA puede mostrarse al usuario como **exploratorio**, con la población rotulada SUPUESTO.

---

## 1. Verificación de los hallazgos de R1

| R1 | Estado | Comentario |
|---|---|---|
| R1: residual PCR calibrado por h | **Parcial** | Correcto con especificidades combinadas: f = (h − 574,44)/(1000 − 574,44). Falla con REVISE II y con cohortes individuales (ver B1). Bogotá y Rionegro siguen como rótulos de calibración (ver M1), contra R1.4. |
| R2: especificidad, cohortes individuales | **Corregido** | Los 3 juegos están en todos los comparadores y horizontes. El cambio de signo de PCR→PCT está reportado: +COP 205,7 M, +3,02 IBI y +40 ingresos a 3 años. No se reporta que la mezcla C también cambia de signo (ver M3). |
| R3: rótulos acumulado / anual / pleno | **Corregido** | Hay tres salidas separadas. El acumulado es real (suma de años). Pequeño defecto de leyenda en una figura (ver m2). |
| R4: adopción | **Corregido** | Caso base: media del protocolo. El año 4 está interpolado y declarado. La lenta y la rápida van en bia_escenarios_adopcion.csv, fuera del tornado. |
| R5: P(ahorro) estructural | **Corregido** | La columna se renombró `p_dcost_negativo_CONDICIONAL_...` y el README la explica como estructural. La tabla de consecuencias está completa (PL, días-cama, camas-año, antibióticos, muertes, secuelas, COP por IBI adicional y por ingreso evitado). Falta llevar esto a la figura anual y a la tabla nacional (ver M4). |
| R6: tornado, PCT ±40% y USD 97,03 | **Corregido con reparo** | Hay un tornado por comparador. El rango de PCT es ±40% (COP 97.200-226.800). El umbral de USD 97,03 aparece aparte y rayado, pero la barra arranca en COP 97.200 (USD 28) y no en el caso base (ver m3). |
| R7: PSA | **Corregido (rotulado)** | Los IC dicen "solo incertidumbre clínico-económica de MS2". |
| m1 a m7 | Corregidos o documentados | La TRM 3468,37 queda declarada sin fuente primaria y el USD como referencia. Esto es aceptable si el texto usa COP como unidad principal. Sigue pendiente la fuente de BanRep. |

## 2. Recálculo independiente: 15 celdas por 1000, la serie anual y 18 celdas nacionales

Las cuatro métricas (Δcosto, ΔIBI perdidas, Δingresos, Δmuertes) coinciden en todas las celdas, con diferencia relativa máxima de 1e-14. El árbol por lactante reproduce `base_bia_per_infant.csv` al céntimo.

| Celda (acumulado, adopción media) | Mío Δcosto COP | ΔIBI | ΔIngresos | S1 |
|---|---|---|---|---|
| Combinadas, PCR→PCT, H1 | −38.807.676 | +0,285 | −23,0 | igual |
| Combinadas, PCR→PCT, H3 | −213.288.228 | +1,568 | −126,5 | igual |
| Combinadas, PCR→PCT, H5 | −435.903.252 | +3,206 | −258,8 | igual |
| Combinadas, PCR→PCT, adopción plena en el año índice | −194.038.378 | +1,425 | −115,0 | igual |
| Combinadas, actual h=850, H3 | −906.350.214 | +2,244 | −429,6 | igual |
| Combinadas, actual h=700, H5 | −1.081.785.076 | +3,837 | −541,3 | igual |
| Combinadas, residual Rochester h=700, H3 | −480.764.173 | −0,850 | −264,6 | igual |
| Combinadas, 100% tratar a todos, H5 | −2.624.957.180 | +5,344 | −1216,3 | igual |
| Combinadas, mezcla ref. A, H3 | −941.894.036 | +1,496 | −451,4 | igual |
| REVISE II, PCR→PCT, H3 | −614.297.886 | +0,930 | −287,4 | igual |
| REVISE II, "h=850", H3 | −1.189.147.920 | +1,685 | −542,9 | igual (pero ver B1) |
| Cohortes individuales, PCR→PCT, H3 | **+205.655.826** | +3,025 | **+40,2** | igual |
| Cohortes individuales, PCR→PCT, adopción plena | +186.689.722 | +2,750 | +36,5 | igual |
| Cohortes individuales, mezcla ref. C, H3 | **+23.323.873** | +2,125 | −23,7 | igual |
| Cohortes individuales, "h=850", H5 | −1.250.859.545 | +6,654 | −639,1 | igual (pero ver B1) |

Serie anual de h=850, 2027-2031 (M COP): −164,83 / −329,61 / −411,91 / −452,98 / −494,04. Coincide. La serie de IBI también coincide.

**Población y total nacional.** N = 453.901 × tasa/1000 × proporción elegible:
- bajo: 453.901 × 6 × 0,67 = 1.824,7;
- base: 453.901 × 11,5 × 0,77 = 4.019,3;
- alto: 453.901 × 17 × 0,88 = 6.790,4.

Las 18 celdas nacionales verificadas (PCR→PCT y h=850; H1, H3 y H5; bajo, base y alto) coinciden en costo, IBI e ingresos. Por ejemplo, PCR→PCT en H3 da −389,18 / −857,27 / −1.448,30 M COP e IBI +2,86 / +6,30 / +10,64. Con h=850 en H3: −1.653,80 / −3.642,89 / −6.154,44 M e IBI +4,10 / +9,02 / +15,24.

Comprobé las cifras del texto de S1 y del README: USD −61.500, +59.300, +1,57, −127, +0,02, −906, +2,24, el empate en USD 102,6 y en USD 284, −0,85 y −2,45. Todas son correctas. Excepción menor: el README dice "534 USD frente a 563+". El valor correcto es 562,2 (Step-by-Step, COP 1.949.861 / 3468,37).

## 3. Hallazgos

### B1. BLOQUEANTE: la calibración por h no se rehace con las especificidades alternas

`f_from_h` se calcula una sola vez con `tab0` (combinadas, h_R = 574,4). Después se aplica a las tablas de REVISE II (h_R = 641,3) y de cohortes individuales (h_R = 504,9). Por eso las filas rotuladas "h=700" y "h=850" no tienen la hospitalización que dicen. El propio CSV lo muestra en la columna `h_actual`: 747,1 y 873,6 con REVISE II, y 651,0 y 825,5 con cohortes individuales.

Recalculé con f correcta (acumulado a 3 años, por 1000):

| Escenario | S1 (f de combinadas) | Correcto (f recalibrada) | Δ |
|---|---|---|---|
| REVISE II, h=700 (f 0,295 → 0,164) | −876,2 M; IBI +1,27 | −759,7 M; IBI +1,12 | 15% |
| REVISE II, h=850 (f 0,648 → 0,582) | −1189,1 M; IBI +1,68 | −1130,9 M; IBI +1,61 | 5% |
| Cohortes ind., h=700 (f 0,295 → 0,394) | −166,9 M; IBI +3,13 | **−291,8 M**; IBI +3,16 | **75%** |
| Cohortes ind., h=850 (f 0,648 → 0,697) | −611,9 M; IBI +3,25 | −674,4 M; IBI +3,27 | 10% |

Hay que elegir una de dos opciones y declararla:
- (a) h es el dato observado: recalcular f por cada juego de especificidad, que es lo coherente con R1;
- (b) f es fija: rotular las filas como "f=0,295 (h=747 con REVISE II)".

Además, si h < h_R del juego de especificidad, la fila debe marcarse fuera de dominio.

### M1. MAYOR: Bogotá y Rionegro siguen como rótulos de escenario (mezcla indebida de poblaciones)

- **Fila "Bogotá 2007-08 (h=337, recortado a f=0)".** Gutiérrez 2012 estudia menores de 36 meses: el 86% tiene 3-36 meses y la mediana es 11,6 m (H2). No es una población de 29-60 días. La fila es numéricamente idéntica a PCR→PCT, así que no aporta información. Además engaña: si la práctica real hospitalizara al 34%, adoptar AAP+PCT (459 por 1000) aumentaría los ingresos y probablemente el gasto. Recortar a f=0 convierte un escenario de mayor gasto en uno de ahorro. Hay que eliminar la fila y la referencia en las tablas nacionales, y dejar Bogotá solo en la discusión como "fuera de dominio; dirección probable: aumento de ingresos".
- **Fila "Rionegro extremo alto (h=1000)".** Rionegro solo incluye hospitalizados (diahosp ≥1 en 137 de 137). h=1000 es un artefacto de selección, no un dato, y la edad entera en meses no aísla 29-60 días (H2, H3 R1). Hay que rotularla "h=1000 (cota superior teórica)" sin nombre de fuente. R1.4 condicionaba el uso de Rionegro a restringirlo a 29-60 días, y eso no se cumplió.
- **Dato útil que no se usó.** En Gutiérrez, en el grupo de 1-3 meses (n=14), el 21% tuvo hemocultivo y a ninguno se le hizo PL (H3 G2). El árbol asume PL e ingreso para todo falso positivo. Debe declararse como limitación estructural del residual.

### M2. MAYOR: la población elegible es 100% SUPUESTO y su fuente principal solo se verificó por resumen

| Parámetro | Valor | Fuente | Estado real |
|---|---|---|---|
| Nacidos 2024 | 453.901 | Boletín DANE I sem 2025pr, en texto | VERIFICADO. El uso es correcto: se usa el definitivo y no el 445.011 preliminar. |
| S2, tasa base | 11,5 por 1000 nacidos totales | NY, J Pediatr 2025;282:114578 (Yaeger et al.) | El DOI resuelve en PubMed (PMID 40199453, PMC12159768). El resumen confirma 2.295.788 nacidos sanos a término y 66.692 febriles de 8-90 días. **No están confirmados contra el PDF ni la cifra 30.035 (29-60 d) ni el denominador 2.613.175**, que salen de la Tabla 1 vía WebFetch, un resumidor. Debe marcarse "ENCONTRADO-RESUMEN" en el manuscrito hasta leer la Tabla 1. |
| S1, tasa baja | 6 | 50% del valor base | SUPUESTO arbitrario, sin respaldo. |
| S3, tasa alta | 17 | NY corregido por sensibilidad ICD 67% (19,5 × 0,8785) | La aritmética es correcta (13,08 / 0,67 × 0,8785 = 17,1). Supone una sensibilidad uniforme. Con sensibilidad del 49% daría 23,5, así que el "alto" no es el extremo. |
| S4, proporción elegible | 0,67 / 0,77 / 0,88 | P1 PHIS 67%; P2 Gómez, buen aspecto 87,7%; la base es el punto medio | Ver el doble conteo abajo. El DOI de P1 (peds.2024-068028) y el de P3 (peds.2023-064342) fueron **inferidos del nombre del archivo**. El conversor de PubMed no los resolvió (no están en PMC), así que siguen sin verificar. |
| Gutiérrez 2012 | 33,7 / 29 / 71,7% | Verificados en texto completo (H3 G1) | VERIFICADO, pero no corresponde a 29-60 días. DOI no encontrado. |

**Doble conteo de "a término": evitado correctamente.** S2 usa un numerador de sanos a término sobre nacidos totales y no se aplica de nuevo p_término. **Persiste un doble conteo parcial de exclusiones.** El numerador de NY ya excluye enfermedad crónica compleja y transferidos. P1 (PHIS 67%) vuelve a excluir enfermedad crónica compleja y transferidos, además de foco bacteriano y UCIP. Usar 0,67 como cota baja descuenta dos veces las mismas exclusiones y subestima N. Hay que redefinir S4 bajo solo con las exclusiones que NY no aplica (foco y mal aspecto), por ejemplo 1 − 0,025 de mal aspecto (registro español) y menos el foco, o declararlo.

**Otros puntos:**
- N se mantiene constante con los nacidos de 2024, aunque 2025 preliminar ya cae un 4,5% (433.678). Así se sobrestima N en 2027-2031. Debe declararse o modelarse una caída.
- H3_notas.md sigue calculando con 445.011 (preliminar), mientras el BIA usa 453.901. El BIA está bien, pero la nota es inconsistente.
- Las especificidades de REVISE II se rotulan "cabeza a cabeza", pero los denominadores de PCT (6665) y de PCR (2377) no son los mismos lactantes. Es herencia de MS2 y debe declararse.

### M3. MAYOR: cambios de signo no reportados en el resumen

- Con cohortes individuales, la **mezcla de referencia C** también cambia de signo: +COP 23,3 M a 3 años, +2,13 IBI y −23,7 ingresos. El README solo menciona PCR→PCT.
- En el tornado PCR→PCT, dos parámetros cruzan el cero:
  - especificidad de AAP+PCT en su extremo bajo (0,388): +COP 222,3 M;
  - especificidad de AAP+PCR en su extremo alto (0,576): +COP 159,9 M.

  Esto debe decirse en el texto: el signo del comparador del pagador depende de la especificidad.

### M4. MAYOR: salidas con "ahorro" sin las IBI perdidas al lado (coherencia de signo)

Revisé el signo de forma independiente. Con residual PCR o tratar a todos, todo ahorro va acompañado de más IBI perdidas: ΔIBI > 0 en las 156 filas con residual PCR. El signo de IBI solo se invierte con residual Rochester (−0,85 con h=700). Es coherente con Se 0,816 frente a 0,905.

Hay tres salidas donde el costo aparece sin las IBI al lado:
- `fig_impacto_anual.png` muestra solo el costo. Hay que añadir un panel de ΔIBI y Δmuertes por año.
- El eje x de los tornados dice "negativo = ahorro" y no muestra IBI. Hay que cambiarlo por "negativo = menor gasto" y añadir en una nota o columna el ΔIBI del caso base (+1,57 para PCR→PCT y +2,24 para h=850).
- `bia_nacional_rango_SUPUESTO.csv` no tiene muertes, días-cama ni antibióticos, y solo cubre especificidades combinadas. Hay que añadir ddeaths y los 3 juegos de especificidad, o al menos el de cohortes individuales.

El único texto con "ahorro" sin IBI es el README (línea 20: "no hay ahorro nulo hasta ~USD 284"). Es un umbral de precio, aceptable, pero conviene añadir "con +2,24 IBI".

### M5. MAYOR: las mezclas A, B y C y el h base no tienen respaldo

Las participaciones de las mezclas y h=850 (el h base del tornado) son ILUSTRATIVAS. Ya están rotuladas así. Ningún resultado de "Actual→PCT" puede presentarse como estimación sin la consulta a expertos que pide el protocolo (1.5.3, 5.4). El texto debe priorizar PCR→PCT, que no depende de la mezcla.

### Menores

- **m1.** README: "534 USD frente a 563+" debe decir 562.
- **m2.** La leyenda de fig_impacto_anual trunca el rótulo (`cal[:28]`) y muestra "h=100" en lugar de "h=1000". Es un error numérico visible.
- **m3.** La barra del umbral en el tornado va de COP 97.200 (USD 28) a USD 97,03. Debería ir del caso base (COP 162.000) a USD 97,03, o quitarse y quedar solo en el barrido.
- **m4.** Las filas del tornado de estancia por bacteriemia y por meningitis tienen efecto exactamente cero. Es correcto, porque tp + fn = prevalencia en todas las estrategias y ambas ramas cargan el mismo episodio. Hay que explicarlo o eliminarlas, porque parecen un error.
- **m5.** Hay filas duplicadas entre comparadores: Bogotá = PCR→PCT; Rochester h=1000 = tratar a todos = Rionegro. Hay que deduplicar las tablas finales.
- **m6.** h se calibra contra `hosp` (VP + FP) y no contra `hosp_total`. Si la tasa observada incluye reingresos de falsos negativos, hay que usar hosp_total. Declararlo.

## 4. Lista priorizada de correcciones

1. **B1:** recalcular f por juego de especificidad (o rotular f fija) y regenerar las filas REVISE II y cohortes individuales de "Actual→PCT".
2. **M1:** eliminar la fila de Bogotá (o moverla a la discusión con la dirección probable de aumento de ingresos) y quitar el nombre "Rionegro" de la fila h=1000.
3. **M4:** añadir ΔIBI y Δmuertes a la figura anual y a la tabla nacional; cambiar "negativo = ahorro" por "negativo = menor gasto" y añadir la nota de IBI.
4. **M3:** reportar en el README y en S1 el cambio de signo de la mezcla C (cohortes individuales) y los dos cruces de cero del tornado (especificidades).
5. **M2:** verificar la Tabla 1 de Yaeger 2025 (30.035 y 2.613.175) contra el PDF; verificar los DOI de P1 y P3; corregir el doble conteo de exclusiones en S4 bajo; declarar N constante o modelar la caída de natalidad.
6. **M5:** en el texto, PCR→PCT como pregunta principal cuantificable; Actual→PCT solo como ilustrativo hasta tener la consulta a expertos.
7. Menores m1 a m6.

Código del recálculo: /tmp/r2/indep.py y /tmp/r2/cmp.py (fuera del repositorio; no se tocaron archivos de S1).
