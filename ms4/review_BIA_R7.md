# Revisión R7 del BIA MS4 (referencia = TRATAR A TODOS): validez de datos, cálculos, coherencia estadística, lenguaje y figuras

Fecha: 14/12/2026. Revisor: economista de la salud senior (R7). Alcance: `ms4/code/`, `ms4/outputs/bia/` (README, CSV, 10 PNG vigentes; `ref_Rochester/` muestreado), `handoffs/S1.md`, R1-R6.
No se modificó código ni datos. Scripts del revisor fuera del repositorio: `/tmp/r7/indep.py`, `run1.py` (determinístico), `run2.py` (PSA), `run3.py`/`run4.py` (cocientes y percentiles).

**Independencia.** Mi código no importa `ms4_bia`, `ms4_umbrales`, `ms2_model_bia` ni S1. Transcribe del árbol MS2 original (`/home/claude/ms/code/ms2_cua_analysis.py`) las tarifas SOAT, los episodios, Se/Sp combinadas, la tabla de vida Gompertz-Makeham (e0 = 76,6) y el flujo de secuelas médicas. Usa además los PARÁMETROS de cada sorteo de `ms4/data/psa_bia_draws.csv` (prev, pmen, mort, seq, RRd, bdd, c_pct, estancias, Se/Sp sorteadas), no sus salidas. El motor de cohortes anuales y la adopción están reescritos. El PSA recalibrado se regeneró con la semilla 20261209 (triangular 2,8-4-8 %; bdd Beta con media 0,005 y p97,5 de 0,0202). Comprobé que `run()` en `ms2_model_bia.py` es idéntica byte a byte a la de MS2.

---

## 1. Recálculo independiente

### 1.1 Celdas determinísticas (combinadas, mortalidad original, Tratar a todos − alternativa)
Recalculé **80 celdas**: 5 alternativas × 4 desenlaces × {media 1, 3 y 5 años; plena año índice}. Error relativo máximo frente a `bia_TratarATodos_menos_alternativa.csv`: **4,0e-14**. Incluye **Step-by-Step y PECARN**, que S1 no había recalculado de forma independiente.

| Alternativa | Media, 3 años: costo M COP / FN / hosp / muertes | Plena, año índice |
|---|---|---|
| Rochester | +1.173,430 / −5,0600 / +482,32 / −0,07269 | +1.067,206 / −4,600 / +438,48 / −0,06608 |
| Step-by-Step | +1.175,567 / −2,2825 / +584,65 / −0,03279 | +1.068,901 / −2,075 / +531,50 / −0,02981 |
| PECARN | +1.144,702 / −1,5125 / +536,69 / −0,02173 | +1.040,773 / −1,375 / +487,90 / −0,01975 |
| AAP+PCR | +1.070,324 / −1,0450 / +468,12 / −0,01501 | +973,115 / −0,950 / +425,56 / −0,01365 |
| AAP+PCT | +1.283,612 / −2,6125 / +594,63 / −0,03753 | +1.167,154 / −2,375 / +540,58 / −0,03412 |

Las 5 filas recalibradas determinísticas (mortalidad 4 %, bdd 0) también coinciden, p. ej. AAP+PCT −0,02120 y Rochester −0,04107. Todas las cifras de la tabla central del README coinciden con el redondeo publicado.

### 1.2 IC95 % PSA (original y recalibrado)
Recalculé p2,5/p97,5 de costo, falsos negativos, hospitalizaciones y muertes, la mediana de muertes y P(costo > 0) para 5 alternativas × {media 3 años, plena} × {original, recalibrado} (**80 intervalos**). Todos coinciden con el CSV en las 4 cifras significativas mostradas. Ejemplo AAP+PCT, media 3 años, original: costo [562,9; 2.318,5] M; FN [−4,40; −1,31]; hosp [582,1; 606,9]; muertes [−0,3495; −0,0231]; mediana −0,1309. Recalibrado: muertes [−0,111; −0,0035]; mediana −0,0335.

### 1.3 Métricas de intercambio (media, 3 años)
| Alternativa | COP por FN adicional (punto) [IC PSA] | COP por muerte adicional: punto / **mediana PSA** [IC] | AVP 0/3/5 % |
|---|---|---|---|
| Rochester | 231,9 M [96,2; 538,7] | 16,1 / **4,5** mil M [1,41; 25,87] | −5,568 / −2,141 / −1,416 |
| Step-by-Step | 515,0 M [166,5; 1.584,8] | 35,9 / **10,3** [2,51; 66,25] | −2,512 / −0,966 / −0,639 |
| PECARN | 756,8 M [235,7; 3.541,5] | 52,7 / **16,2** [3,75; 129,0] | −1,664 / −0,640 / −0,423 |
| AAP+PCR | 1.024,2 M [361,9; 3.587,5] | 71,3 / **21,2** [5,30; 141,1] | −1,150 / −0,442 / −0,292 |
| AAP+PCT | 491,3 M [196,3; 1.254,4] | 34,2 / **9,4** [2,80; 57,86] | −2,875 / −1,106 / −0,731 |

COP por AVP de AAP+PCT: 446,5 M al 0 % y 1.756,0 M al 5 %. Esperanza de vida 76,60 / 29,46 / 19,48 años. Todo coincide con el CSV.

### 1.4 Precio y tornado
- El precio de empate de AAP+PCT frente a Tratar a todos es **USD 383,15** (COP 1.328.920). Coincide.
- Con precio USD 97,03, el costo acumulado a 3 años es **+1.091,62 M**. Coincide. Nota de lectura: USD 97,03 está por ENCIMA del precio base (USD 46,7). La diferencia frente al caso base es −191,99 M, no "+1.091,6 M": +1.091,6 M es el impacto total a ese precio.
- Tornado: precio ±40 % 1.212,3 / 1.354,9; Sp 0,388 / 0,706 = 848,0 / 1.692,7; estancia de falso positivo 667,8 / 1.899,4; tarifa de cama 1.057,1 / 1.510,2. Todo coincide.
- Nacional: N base 4.019,3; Rochester a 3 años +4.716,4 M, −20,34 FN, −0,292 muertes. Coincide.

**Conclusión del bloque 1: aritmética exacta, sin discrepancias.**

---

## 2. Coherencia estadística

**E1 (MAYOR). Explicación errónea del punto de muertes en el README.**
- La línea 37 dice que el punto "queda cerca del límite superior del IC porque la distribución de bdd~U(0;0,10) es muy asimétrica". Es falso: la uniforme es simétrica.
- La causa real es otra. El caso determinístico fija bdd = 0, que es el EXTREMO INFERIOR del soporte del PSA. Su media en el PSA es 0,05.
- Por eso el punto y el IC describen modelos distintos. El punto AAP+PCT (−0,0375) está en el percentil 93,8 de la distribución PSA, que tiene media −0,1445 y mediana −0,1309. En las 5 alternativas el percentil va de 88,8 a 94,3.
- Con bdd = 0,05 el determinístico daría −0,142, casi la media PSA.
- Además, la etiqueta "media puntual" es incorrecta: no es una media.
- La versión previa (`ref_Rochester/fig_consecuencias_3anios.png`) sí lo explicaba bien ("el caso base (bdd = 0) cae en el borde inferior del PSA"). Es una regresión.
- El README pide "leer mediana e IC", pero la tabla central, la tabla de lectura clínica ("0,04 muertes esperadas más"), el tornado y la figura central presentan solo el punto.

**E2 (MAYOR). Las razones COP por muerte se encabezan con un punto fuera del centro de su distribución.**
- AAP+PCT: "34,2 mil M COP por muerte [IC 2,8; 57,9]". El punto está en el percentil 93 y la mediana PSA es **9,4 mil M**. La razón de medias PSA es 8,96 mil M.
- Lo mismo ocurre en las 5 alternativas: los puntos son 3,3 a 3,6 veces la mediana.
- El denominador es cercano a 0. En el recalibrado, P(muertes > −0,01) llega a 0,39 con AAP+PCR, y los p97,5 se disparan: 648 mil M para AAP+PCR y 261 mil M para AAP+PCT.
- Las razones solo se calculan con denominador < 0 (P = 0,999 en el original; 0,990 en el recalibrado, por RRd < 1 en el 3,6 % de los sorteos). Pero el CSV reporta la proporción definida solo para la razón por falso negativo, no para la de muertes.
- Lo correcto:
  - (a) encabezar con la mediana o la razón de medias;
  - (b) reportar como métrica principal la inversa, muertes adicionales por cada 1.000 M COP de menor gasto, cuyo denominador está acotado lejos de 0 (costo mínimo PSA de 209 M). Para AAP+PCT: punto 0,029; mediana 0,106; IC [0,017; 0,357];
  - (c) añadir `prop_PSA_con_razon_definida_muerte`.

**E3 (MENOR-MAYOR). P(costo > 0) = 1,0 aparece como resultado.**
- Las líneas 37 y 67 lo presentan como dato ("bien definida (P = 1,0)") sin decir que es ESTRUCTURAL.
- Tratar a todos hospitaliza al 100 % y cada alternativa evita (1 − prev) × Sp episodios de falso positivo. En el PSA, la diferencia mínima de costo es +209 M (Step-by-Step).
- Debe decirse "estructural; no es un hallazgo ni una probabilidad de ahorro".

**E4 (MENOR). Rango de medianas recalibradas mal citado.**
- El README dice "medianas 0,03-0,07".
- Los valores reales son: Rochester −0,065; Step-by-Step −0,028; PECARN −0,017; AAP+PCR −0,012; AAP+PCT −0,034. El rango es **0,01-0,07**: tres de cinco quedan fuera del rango citado.

**E5 (MENOR). Etiquetas de escenario que no corresponden al PSA.**
- `escenario_mortalidad = "recalibrada BIA (mort 4%, bdd 0)"` rotula filas cuyos IC provienen de un PSA con bdd Beta de media 0,5 %.
- "MS2 original (mort 7,08%, bdd 0)" rotula IC con bdd U(0;0,10).
- Conviene añadir una columna `supuesto_bdd_punto` / `supuesto_bdd_PSA`.

**E6 (MENOR). "≥ 0 en cada estrategia" no se cumple en el 0,1 % de los sorteos.**
- La definición "muertes por tratamiento tardío ≥ 0 en cada estrategia" se cumple en el determinístico.
- En el PSA, el 0,1 % (original) y el 1 % (recalibrado) de los sorteos tiene el signo contrario, porque RRd < 1 hace protector el retraso.
- Basta una nota al pie.

---

## 3. Lenguaje y signos

- El CSV principal, `bia_impacto_anual_TratarATodos_menos_alternativa.csv`, el nacional y `bia_Se_Sp_Rochester_alternativa.csv` usan la convención nueva de forma uniforme. No hay "ingresos", "IBI perdidas" ni "ahorro" aislado.
- La guía de lectura clínica tiene los signos correctos (costo/hosp + = la alternativa gasta u hospitaliza menos; FN/muertes − = deja pasar más o tiene más muertes) y la tabla de ejemplo es correcta.

**L1 (MENOR). "AAP con PCR" residual.**
Aparece en `umbral_no_concluir.csv` (6 filas) y también en `umbral_comparadores_puros.csv` (18), `umbral_grilla.csv` (180), `umbral_nacional_SUPUESTO.csv` (72), `umbral_psa_mortalidad.csv` (2) y `bia_escenarios.csv` (48), junto con "Actual->PCT" y "PCR->PCT". Debe homogeneizarse a "AAP+PCR".

**L2 (MENOR). Nombre de columna con la orientación antigua.**
En `bia_escenarios.csv`, `p_dcost_negativo_CONDICIONAL...` está en la orientación alternativa − referencia, mientras sus vecinas son `ref_menos_alt_*`. Equivale a P(ref − alt > 0) y debería llamarse `P_ref_menos_alt_dcost_positivo_...`.

**L3 (MENOR). Convención antigua en una figura secundaria.**
`secundario_mezclas/fig_Se_Rochester.png` rotula "Rochester − AAP+PCT", que es la convención antigua. Es secundaria y declarada, pero contradice la instrucción de no usar "Rochester − alternativa". Se debe re-expresar o añadir "(análisis secundario por pares)" en el título.

**L4 (MENOR). Salida de `verify_ms4_bia.py` en la convención antigua.**
El script imprime "PCR->PCT H3 −389,2 M; falsos negativos 2,86". Solo es salida de consola.

**L5 (MENOR). Definición de hospitalizaciones.**
"Hospitalizaciones" cuenta solo las de la PRIMERA consulta (tp + fp). Excluye el ingreso tardío de los falsos negativos (`hosp_total`), por lo que sobrestima las hospitalizaciones evitadas en el número de FN: AAP+PCT +594,6 frente a +592,0 con `hosp_total`. Debe decirse "en la primera consulta" o usar `hosp_total`.

**L6 (MENOR). Falsa coincidencia con `umbral_comparadores_puros.csv`.**
El README dice que la fila Tratar a todos de ese CSV "coincide con el central". No coincide: +1.165,87 M frente a +1.167,15 M, porque el umbral usa año índice + secuelas a 5 años y el central plena usa solo el año índice. Las muertes y los FN sí coinciden. Hay que declarar la diferencia de horizonte.

**L7 (MENOR). Horizonte no declarado en el README para `bia_Se_Sp_Rochester_alternativa.csv`.**
El README cita "~+1.060-1.070 M" sin decir que es adopción plena y año índice (lo verifiqué: Se 0,72 / Sp 0,445 → +1.063,4 M). El CSV no tiene columnas de adopción ni horizonte, y la cifra se confunde con el central a 3 años (+1.173 M).

---

## 4. Figuras (10 PNG vigentes revisadas; `ref_Rochester/` muestreado: 1 de 11)

| Figura | Hallazgos |
|---|---|
| fig_consecuencias_3anios | **F1 (mayor):** las barras de muertes muestran solo el punto con bdd = 0 (−0,038), sin marcar la mediana (−0,131). El bigote negro se extiende hasta −0,35 y el punto parece "central". Hay que añadir un marcador de mediana PSA (original y recalibrada) o usar la mediana como barra. **F2:** la leyenda tapa el extremo inferior del bigote de Rochester (−0,663). **F3:** los bigotes naranjas (recalibrado) flotan junto a una barra del escenario original, sin punto recalibrado; el panel de muertes no lleva etiquetas de IC numéricas como los otros tres. Hay espacio vacío bajo el suptítulo. Títulos "acumulado 3 anios" correctos. |
| fig_consecuencias_sensibilidad_especificidad | Correcta. Signos claros, 3 años, sin IC (declarado implícitamente; conviene decir "sin IC: PSA solo en combinadas"). |
| fig_impacto_anual | Rochester (línea fina) y AAP+PCT (línea gruesa) comparten el mismo azul, lo que los hace ambiguos en los 4 paneles. Step-by-Step y PECARN se superponen en el costo. Títulos "anual / cohorte del año" correctos. |
| fig_tornado_PCT_vs_TratarATodos | Correcta en cifras y colores. El título cita "−0,038 muertes" (solo el punto; añadir mediana −0,131). Rayado del umbral correcto. |
| fig_precio_pct | La recta tapa el texto "precio de empate ... USD 383" y "USD 97,03 ... (CUA frente a AAP+PCR)". El recuadro de consecuencias omite las muertes (dice "costo y consecuencias siempre juntos", pero solo da FN y hospitalizaciones). |
| fig_frontera_costo_muertes | Correcta (ejes absolutos, no diferencias). Horizonte "año índice + secuelas 5 años", distinto del central: conviene advertirlo. La etiqueta "Tratar a todos" roza la línea. El README menciona una leyenda "mort 4 %" que no existe en la figura (está en el título). |
| fig_Se_Sp_Rochester_alternativa | Correcta en signos; título con "adopción plena, año índice". Los ticks del eje de Sp a 0,025 se redondean a 2 decimales ("0,43", "0,48", "0,53", "0,58" para 0,425 ... 0,575), lo que es engañoso. La leyenda de FN dice "mortalidad original" (irrelevante para FN). |
| secundario/fig_umbral_f_star | Coherente con la orientación declarada "práctica actual − AAP+PCT". Sin recortes. |
| secundario/fig_simplex | Sin recortes; leyenda de color correcta. |
| secundario/fig_Se_Rochester | Véase L3. Hay espacio vacío bajo el suptítulo. |
| ref_Rochester/* | Rotuladas en la convención Rochester − alternativa, como corresponde a la versión previa. El README de la carpeta lo advierte, pero las PNG no llevan la marca "VERSIÓN PREVIA": si se extraen, se confunden. Conviene añadir una marca de agua. |

---

## 5. Declaraciones obligatorias del README

| Declaración | Estado |
|---|---|
| Premisa "práctica actual = tratar a todos" como cota superior de hospitalización | Presente (l. 23-25; guía 6). |
| Rionegro 85 % SOLO hospitalizados | **Incompleta**: dice "anclaje PARCIAL, por selección" sin decir que la cohorte incluía solo hospitalizados. Hay que decirlo explícitamente. |
| Con práctica menos agresiva los ahorros son menores | Presente (guía 6). |
| Rochester de cohorte única (Gómez 2016) | Presente. |
| NY leída de resumen | Presente. |
| DOI inferidos | Presente. |
| Sin daño por sobretratamiento **y su dirección** | **Incompleta**: se declara la ausencia, pero no que sesga A FAVOR de tratar a todos (no se modelan los efectos adversos de antibióticos y hospitalización: infección nosocomial, flebitis, resistencia, días de vida perdidos) y que, por tanto, la comparación de muertes subestima el daño de la referencia y sobrestima la desventaja de las alternativas. |
| Muertes modeladas, no contables | Presente (guía 5; declaraciones). |
| N constante | Presente ("sobrestima 2027-2031"). |

---

## 6. Veredicto: **NO PASA** (cálculos correctos; presentación estadística y dos declaraciones por corregir)

Toda la aritmética reproduce de forma independiente (80 celdas determinísticas y 80 intervalos PSA, error ≤ 4e-14), incluidos Step-by-Step y PECARN. No hace falta volver a correr el modelo. Lo que impide pasar es que el README y la figura central inducen a leer el punto de muertes con bdd = 0 (y la razón COP por muerte derivada de él) como el valor central, con una justificación estadística incorrecta, y que faltan dos declaraciones exigidas.

### Bloqueantes (texto y figura; sin recalcular el modelo)
1. **E1:** reescribir la línea 37. El punto usa bdd = 0, el extremo inferior del soporte U(0;0,10) del PSA (cuya media es 0,05). Queda en el percentil ~94 y describe un supuesto distinto al del IC. Eliminar "media puntual" y "muy asimétrica". En la tabla central, añadir una columna con la mediana PSA de muertes junto al punto, y en la tabla de lectura clínica, "0,04 (bdd = 0); mediana PSA 0,13".
2. **E2:** en las métricas de intercambio, encabezar con la mediana o la razón de medias PSA (AAP+PCT 9,4 mil M por muerte, no 34,2), mantener el punto como "escenario bdd = 0", añadir la inversa (muertes por 1.000 M COP) y `prop_PSA_con_razon_definida_muerte`.
3. **F1:** en `fig_consecuencias_3anios`, añadir marcadores de mediana PSA en el panel de muertes y mover la leyenda para que no tape el bigote de Rochester.
4. **§5:** declarar la dirección del sesgo por ausencia de daño por sobretratamiento (favorece a tratar a todos; la comparación de muertes subestima el daño de la referencia) y que Rionegro incluyó solo hospitalizados.

### Mayores-menores (antes del manuscrito)
5. E3: rotular P(costo > 0) = 1,0 como estructural.
6. E4: corregir el rango de medianas recalibradas a 0,01-0,07.
7. L5: precisar "hospitalizaciones en la primera consulta" o usar `hosp_total`.
8. L6/L7: corregir "coincide con el central" (horizonte de 5 años de secuelas) y declarar "plena, año índice" para la cifra Se/Sp de Rochester.

### Menores
9. L1/L2: homogeneizar "AAP con PCR" → "AAP+PCR" en los `umbral_*` y en `bia_escenarios.csv`, y renombrar `p_dcost_negativo_*`.
10. E5: rotular el supuesto de bdd del punto y del PSA en `escenario_mortalidad`.
11. E6: nota sobre RRd < 1 en el PSA.
12. Figuras: distinguir el color de Rochester del de AAP+PCT en `fig_impacto_anual`; quitar los solapes de texto en `fig_precio_pct` y añadir allí las muertes; ticks de Sp con 3 decimales; marca "VERSIÓN PREVIA" en las PNG de `ref_Rochester/`.
13. L3/L4: re-expresar o rotular `fig_Se_Rochester` y la salida de `verify_ms4_bia.py`.
14. Aclarar en el tornado que USD 97,03 es un precio MAYOR que el base (impacto +1.091,6 M; −192 M frente al caso base).
