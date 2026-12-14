# Revisión crítica BIA MS4, ronda 3 (13/12/2026)

Alcance: ms4/code/ms4_bia.py, ms4/outputs/bia/ (README, 6 CSV y 4 figuras), handoffs/S1.md y ms4/data_raw/H3_poblacion_elegible.csv. No modifiqué código ni datos.

Método: escribí un motor nuevo en /tmp/r3/eng.py, /tmp/r3/cells.py y /tmp/r3/full.py. No importa nada de S1 ni de la R2. Incluye:
- tarifas SOAT 2026 y episodios transcritos;
- Gompertz-Makeham recalibrada a e0 = 76,6;
- secuelas médicas sin el componente no médico;
- 6 estrategias con 3 juegos de Se/Sp;
- cohortes anuales con adopción media 20/40/50/55/60;
- f recalculada desde h para cada juego.

El árbol reproduce `data/base_bia_per_infant.csv` al céntimo. Después comparé **todas** las filas de las salidas:

| Salida | Filas | Comparaciones | Diferencia relativa máxima |
|---|---|---|---|
| bia_escenarios.csv | 120 | 600 (costo, IBI, ingresos, muertes y días-cama) | 4e-13 |
| bia_nacional_rango_SUPUESTO.csv (bajo, base y alto) | 90 | 1080 | 2e-13 |
| bia_impacto_anual_por_1000.csv | 150 | — | 4e-13 |

## Veredicto: PASA para mostrar al usuario, como análisis EXPLORATORIO

La aritmética es exacta. B1 y M1-M5 están corregidos de verdad. Quedan defectos menores de presentación y de exhaustividad que no bloquean (ver sección 4). La población y todo "Actual→PCT" deben seguir rotulados SUPUESTO / ILUSTRATIVO.

---

## 1. Verificación de los hallazgos de R2

| R2 | Estado | Evidencia |
|---|---|---|
| **B1** calibración de f por juego | **Corregido** | `rows_for(tab)` recalcula f con el h_R de cada juego: 574,44 (combinadas), 641,26 (REVISE II) y 504,93 (cohortes individuales). `h_actual` coincide con la h rotulada en todas las filas (diferencia máxima 0,0). Mi recálculo sin S1 da: REVISE II h=700, f=0,1637, **−759,65 M**, IBI +1,121; REVISE II h=850, f=0,5819, **−1130,86 M**, IBI +1,608; cohortes individuales h=700, f=0,3940, **−291,84 M**, IBI **+3,164**; cohortes individuales h=850, f=0,6970, −674,39 M, IBI +3,270. Coincide con el CSV y con S1. Las h < h_R no se generan (opción declarada). |
| M1 Bogotá / Rionegro | **Corregido** | No hay filas ni rótulos con esos nombres en ningún CSV (grep vacío). h=1000 se rotula "cota superior teórica". Bogotá queda en el README con la dirección probable (aumento de ingresos). La limitación de PL y hemocultivo de Gutiérrez está declarada. |
| M2 población | **Corregido (declarado)** | El README marca 30.035 y 2.613.175 como "LEÍDAS DE RESUMEN, PENDIENTE VERIFICAR". Los DOI de P1 y P3 están marcados como "INFERIDOS". También declara el doble conteo parcial de exclusiones de PHIS 0,67, N constante con caída de natalidad no modelada, el 6 por 1000 como arbitrario y que el 17 no es extremo. Siguen pendientes de fondo: leer la Tabla 1 de Yaeger contra el PDF y resolver los DOI. |
| M3 cambios de signo | **Corregido, con una omisión** | La mezcla C (+23,3 M) y los dos cruces del tornado (+222 / +160 M) están en el README. **Omisión nueva:** con cohortes individuales, la fila "residual puro Rochester" también da costo positivo, +116,5 M, con −1,68 IBI y −22 ingresos. Ver m-a. |
| M4 costo junto a IBI | **Corregido** | La figura anual tiene 4 paneles: costo, IBI, ingresos y muertes. La tabla nacional cubre los 3 juegos e incluye muertes, PL, días-cama y antibióticos. El tornado dice "negativo = menor gasto, NO es ahorro neto" y lleva las IBI del caso base en el título. Las únicas apariciones de "ahorro" son las columnas `cop_ahorrado_por_IBI_adicional` y `cop_ahorrado_por_ingreso_evitado`, que pareadas con la IBI son aceptables, y textos que lo niegan o lo contextualizan. **Defecto:** los títulos y ejes de los tornados se truncan (ver m-b). |
| M5 mezclas y h ilustrativos | **Corregido** | Todas las filas "Actual→PCT" están rotuladas ILUSTRATIVO. El README dice que solo PCR→PCT es cuantificable sin expertos. |
| m1 USD 562 | Corregido | 1.949.861 / 3468,37 = 562,2. |
| m2 leyenda h=1000 | Corregido | La figura muestra "actual h=1000 (cota teórica)". |
| m3 barra del umbral | Corregido | Va de COP 162.000 a USD 97,03: PCR→PCT de −213,3 a −21,3 M; h=850 de −906,4 a −714,4 M. |
| m4 efecto 0 de estancias | Corregido | Rotulado "[efecto 0]" y explicado en el README. |
| m5 duplicados | Corregido | Se eliminaron Bogotá, Rochester h=1000 y tratar a todos. h=1000 es la única fila con f=1. |
| m6 hosp frente a hosp_total | Declarado | En el README. |

## 2. Recálculo independiente: celdas clave (acumulado a 3 años, por 1000, adopción media, salvo indicación)

| # | Celda | Mío | S1 |
|---|---|---|---|
| 1 | Combinadas, PCR→PCT, H1 | −38.807.676; IBI +0,285; ingresos −23,0 | igual |
| 2 | Combinadas, PCR→PCT, H3 | −213.288.228 (USD −61.495); +1,5675; −126,51; muertes +0,0225 | igual |
| 3 | Combinadas, PCR→PCT, H5 | −435.903.252; +3,206 | igual |
| 4 | Combinadas, PCR→PCT, adopción plena en el año índice | −194.038.378; +1,425; −115,0 | igual |
| 5 | Combinadas, h=850 | −906,35 M; +2,244; −429,6; muertes +0,032 | igual |
| 6 | Combinadas, Rochester h=700 | −480,76 M; IBI **−0,849** | igual |
| 7 | Combinadas, mezcla A / B / C | −941,89 / −503,45 / −280,26 M | igual |
| 8 | REVISE II, PCR→PCT H3 / H5 | −614,30 / −1256,30 M; +0,930 / +1,902 | igual |
| 9 | REVISE II, h=700 / h=850 | −759,65 / −1130,86 M; +1,121 / +1,608 | igual |
| 10 | Cohortes individuales, PCR→PCT H3 | **+205,66 M** (USD +59.295); +3,025; **+40,2** | igual |
| 11 | Cohortes individuales, PCR→PCT, adopción plena | +186,69 M; +2,750; +36,5 | igual |
| 12 | Cohortes individuales, h=700 | **−291,84 M; +3,164** | igual |
| 13 | Cohortes individuales, mezcla C | **+23,32 M**; +2,125; −23,7 | igual |
| 14 | Cohortes individuales, Rochester puro | **+116,49 M**; −1,683; −22,1 | igual (no reportado en README) |
| 15 | Adopción lenta / rápida, PCR→PCT | −116,35 / −329,60 M; +0,855 / +2,423 | igual |
| 16 | Serie anual h=850, 2027-31 | −164,83 / −329,61 / −411,91 / −452,98 / −494,04 M; IBI 0,408 a 1,224 | igual |
| 17 | Serie anual PCR→PCT | −38,81 / −77,58 / −96,90 / −106,51 / −116,11 M | igual |
| 18 | Tornado PCR→PCT, Sp PCT = 0,388 / Sp PCR = 0,576 | **+222,34 / +159,92 M** | igual |
| 19 | Precio de empate PCR→PCT / h=850 | USD 102,61 / 284,27 | igual |

**Población.** N = 453.901 × tasa/1000 × proporción:
- bajo: × 6 × 0,67 = 1824,68;
- base: × 11,5 × 0,77 = 4019,29;
- alto: × 17 × 0,88 = 6790,36.

Total nacional a 3 años (M COP; IBI; muertes):

| Escenario | bajo | base | alto |
|---|---|---|---|
| Combinadas, PCR→PCT | −389,18 (IBI 2,86) | −857,27 (IBI 6,30; muertes 0,09) | −1448,30 (IBI 10,64) |
| Combinadas, h=850 | −1653,80 (IBI 4,10) | −3642,89 (IBI 9,02) | −6154,44 (IBI 15,24) |
| REVISE II, PCR→PCT | −1120,90 | −2469,04 | −4171,30 |
| Cohortes individuales, PCR→PCT | **+375,26** (IBI 5,52) | **+826,59** (IBI 12,16) | **+1396,48** (IBI 20,54) |

Todo coincide.

Las cifras del texto (S1 y README) también son correctas:
- USD −61.500 y +59.300;
- +1,57 IBI y −127 ingresos;
- −906 M y +2,24 IBI;
- −0,85 y −2,45 IBI con residual Rochester;
- USD 102,6 y 284;
- USD 534 y 562.

## 3. Validez de datos y declaración de supuestos

- **Tasa NY:** H3 (N1, N2) la marca ENCONTRADO-RESUMEN y el README dice "PENDIENTE VERIFICAR contra el PDF". Está declarada.
- **DOI de P1 y P3:** "inferido del nombre del PDF". Declarado en H3 y en el README.
- **S4 0,67 con doble conteo parcial:** declarado. El efecto es que subestima N bajo.
- **Inconsistencias residuales en data_raw:** H3_notas.md y la fila S5 de H3_poblacion_elegible.csv siguen usando 445.011 (1790/3940/6660). El BIA usa 453.901 y está bien, pero la incoherencia solo se declara en S1, no en el README.

## 4. Hallazgos residuales (ninguno bloqueante)

- **m-a. Cambio de signo omitido.** Con cohortes individuales, "residual puro Rochester" da +116,5 M con −1,68 IBI: más gasto con menos IBI perdidas. Hay que añadirlo a la lista de CAMBIOS DE SIGNO del README. También hay que decir explícitamente que el total nacional con cohortes individuales PCR→PCT es **+375 / +827 / +1396 M COP** (bajo/base/alto) con +5,5 / +12,2 / +20,5 IBI. Hoy solo aparece la cifra por 1000.
- **m-b. Títulos y ejes truncados en los tornados.** En `fig_tornado_actual.png` el título se corta en "2,24 IBI perdidas adiciona…". Se pierden los ingresos y la clave de color (azul = bajo, naranja = alto). En `fig_tornado_pcr.png` se pierde la clave de color. En ambas, el eje x se corta en "ver IBI pe…". Corrección: partir el título en 2 líneas o moverlo a una nota al pie y añadir una leyenda.
- **m-c. Tornado de "Actual→PCT" con f fija.** Al variar la Sp de PCR, la h implícita deja de ser 850 (con Sp 0,576 es 801,7). Esto contradice la opción (a) elegida en B1. Está declarado ("f queda fija"), pero conviene añadir "(la h implícita varía)" o recalibrar f en cada extremo.
- **m-d. Texto obsoleto.**
  - En el docstring de ms4_bia.py:
    - las líneas 21-22 aún dicen que h < h_R "se recorta a f=0 (caso Bogotá)";
    - la línea 3 dice "ronda 1".
  - El encabezado del README dice "v2, tras revisión R1".
  - La columna `fuera_de_dominio` siempre vale False y ya no aporta nada.
  - La variable `fb` no se usa.
- **m-e. Solapamientos en `fig_consecuencias_3anios.png`.** Las etiquetas de valor se solapan con las barras de error ("-906,4", "-1.283,6"). Es cosmético.

## 5. Correcciones priorizadas (opcionales antes de un uso externo)

1. m-b: arreglar los títulos y leyendas truncados de los dos tornados.
2. m-a: añadir al README el cambio de signo de Rochester puro con cohortes individuales y el total nacional positivo de PCR→PCT con cohortes individuales.
3. m-c y m-d: notas y limpieza de texto obsoleto.
4. Pendientes de fondo, que no son del motor:
   - leer la Tabla 1 de Yaeger 2025 en el PDF;
   - resolver los DOI de P1 y P3;
   - obtener la TRM de BanRep;
   - hacer la consulta a expertos para la mezcla actual.

Código del recálculo: /tmp/r3/eng.py, /tmp/r3/cells.py, /tmp/r3/full.py (fuera del repositorio).
