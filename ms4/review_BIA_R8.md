# Revisión R8 del BIA MS4 (referencia = TRATAR A TODOS): confirmación acotada de R7

Fecha: 14/12/2026. Alcance: `ms4/outputs/bia/README.md`, `bia_TratarATodos_menos_alternativa.csv`, las 10 PNG vigentes (7 centrales + 3 de `secundario_mezclas/`), `handoffs/S1.md` (nota R7) y el resto de los CSV para la terminología. No se modificó código ni datos. Scripts del revisor: `/tmp/r8/chk.py` y `/tmp/r8/chk2.py`. Reutilizan el motor independiente y los sorteos PSA de R7 (`/tmp/r7/indep.py`, `/tmp/r7/psa.pkl`) y no importan código del repositorio.

## 1. Recálculo independiente de las cifras nuevas

Celdas comparadas: 20 filas (5 alternativas × {media 3 años, plena año índice} × {original, recalibrado}) × 9 métricas = **180 comparaciones**.

| Métrica (CSV) | Resultado |
|---|---|
| `muertes_tardio_..._PSA_mediana` (20) | Exacta. Original: Rochester −0,2585; SbS −0,1091; PECARN −0,0686; AAP+PCR −0,0494; AAP+PCT −0,1309. Recalibrado: −0,0649 / −0,0284 / −0,0174 / −0,0124 / −0,0335 → rango 0,01-0,07 correcto. |
| `cop_evitado_por_muerte_..._PSA_mediana` e IC (60) | Exacta. AAP+PCT 9,41 mil M [2,80; 57,86]; Rochester 4,49 [1,41; 25,87]; SbS 10,27; PECARN 16,24; AAP+PCR 21,20. |
| Inversa, muertes por 1.000 M COP: mediana e IC (60) | Coincide (AAP+PCT 0,1062 [0,0173; 0,3572]; Rochester 0,2225 [0,0387; 0,7073]; SbS 0,0974; PECARN 0,0616; AAP+PCR 0,0472) **solo si se excluyen los sorteos con muertes ≥ 0**. Véase N1. |
| Inversa, punto (5) | Exacta: AAP+PCT 0,0292; Rochester 0,0619. |
| `prop_PSA_con_razon_definida_muerte` (20) | Exacta: 0,999 en el original y 0,990 en el recalibrado. |
| `P_costo_..._positivo_PSA` (20) | 1,0. El costo mínimo PSA es +208,9 M, como dice el README (+209 M). |

Otras comprobaciones:
- Percentil del punto de muertes en la distribución PSA: 88,8 / 93,1 / 88,8-94,3. El README dice "~89-94": correcto.
- Percentil del punto de la razón COP por muerte para AAP+PCT: 93,3. El README dice "~93": correcto.
- Media PSA de muertes de AAP+PCT: −0,1445. El README dice −0,145: correcto.

**N1 (menor, nuevo).** La inversa se calcula condicionada a muertes < 0, igual que la razón. Pierde así su ventaja: estar definida en todos los sorteos, porque su denominador es el costo, que es > 0 siempre. Con todos los sorteos, el p2,5 recalibrado de Rochester baja de 0,0087 a 0,0054, y el de AAP+PCT de 0,0038 a 0,0024. En el original el efecto es despreciable (0,1 % de sorteos). Hay dos opciones:
- incluir todos los sorteos (los valores negativos significan que el retraso protege, con RRd < 1); o
- declarar el condicionamiento.

## 2. Estado de cada punto de R7

| # | Punto R7 | Estado |
|---|---|---|
| 1 | E1: causa del punto de muertes | **Corregido.** La l. 37 dice: bdd = 0, extremo inferior de U(0;0,10) con media 0,05, percentil ~89-94, "reportar mediana". Ya no aparecen "muy asimétrica" ni "media puntual". La tabla de lectura clínica (l. 22) da el punto y la mediana. Residual: la tabla central (l. 31-35) sigue sin columna de mediana; las medianas están en el texto de la l. 37. Aceptable, pero mejor añadir la columna. |
| 2 | E2: costo por muerte con mediana; inversa; proporción definida | **Corregido** (l. 45-47; columnas nuevas en el CSV). Véase N1. |
| 3 | F1: panel de muertes con punto y mediana; leyenda | **Corregido.** Rombos de mediana (negro original, naranja recalibrado), etiquetas "punto / med." y nota "barra = punto (bdd = 0)". La leyenda ya no tapa el bigote de Rochester. |
| 4 | §5: sobretratamiento y Rionegro | **Corregido** (l. 25 y 80): favorece a Tratar a todos; Rionegro solo hospitalizados. Cosmético: la l. 25 repite "No hay daño por sobretratamiento" dos veces. |
| 5 | E3: P(costo > 0) estructural | **Corregido** (l. 38 y 73). |
| 6 | E4: medianas recalibradas 0,01-0,07 | **Corregido** (l. 39). |
| 7 | L5: hospitalizaciones en la primera consulta | **Corregido** (l. 40). |
| 8 | L6: "la fila Tratar a todos coincide con el central" | **NO corregido** (l. 71). Es falso: +1.165,87 M (secuelas a 5 años, RRd 2) frente a +1.167,15 M (central plena). |
| 8 | L7: horizonte de la cifra Se/Sp de Rochester | **NO corregido** (l. 68). La cifra "~+1.060-1.070 M" sigue sin "adopción plena, año índice". La figura sí lo dice. |
| 9 | L1: "AAP con PCR" → "AAP+PCR" | **NO corregido**, aunque `handoffs/S1.md` l. 1 dice "AAP con → AAP+ en CSV". Quedan **326 ocurrencias** en 6 CSV regenerados a las 06:19-06:20: `bia_escenarios` 48, `umbral_grilla` 180, `umbral_nacional_SUPUESTO` 72, `umbral_comparadores_puros` 18, `umbral_no_concluir` 6, `umbral_psa_mortalidad` 2. La regla de `ms4_alias.py` no se aplica a esos valores. |
| 9 | L2: `p_dcost_negativo_CONDICIONAL...` | **NO renombrada** (`bia_escenarios.csv`, columna 34). |
| 10 | E5: rótulos de bdd en `escenario_mortalidad` | **NO corregido.** Las filas con IC PSA siguen rotuladas "bdd 0". |
| 11 | E6: nota sobre RRd < 1 | **NO corregido.** La l. 14 dice "≥ 0 en cada estrategia" sin nota, y 0,1 % / 1 % de los sorteos lo incumplen. |
| 12 | Colores de `fig_impacto_anual` | **Corregido** (Rochester naranja, AAP+PCT azul). |
| 12 | Solapes y muertes en `fig_precio_pct` | **Corregido**: los textos quedan libres y el recuadro incluye las muertes (punto y mediana). |
| 12 | Ticks de Sp con 3 decimales | **NO corregido** ("0,48" para 0,475, etc.). |
| 12 | Marca "VERSIÓN PREVIA" en las PNG de `ref_Rochester/` | **NO corregida** (archivos sin cambios, 06:02). |
| 12 | Título del tornado con la mediana | **NO corregido** (solo "−0,038 muertes"). |
| 13 | L3: `secundario_mezclas/fig_Se_Rochester` | **NO corregido**: sigue "Rochester − AAP+PCT" sin la marca "análisis secundario por pares". L4 (consola de verify): no revisado de nuevo. |
| 14 | USD 97,03 mayor que el precio base | **NO aclarado** en el README (l. 65). |
| — | Leyenda "mort 4 %" inexistente en `fig_frontera` | **NO corregido** (l. 67). La figura lo pone en el título, no en una leyenda. |

## 3. Figuras (10 PNG revisadas)

- **`fig_consecuencias_3anios`**: correcta, sin recortes; la leyenda no tapa datos; el título dice 3 años. Queda espacio vacío bajo el suptítulo (cosmético).
- **`fig_impacto_anual`**: colores distintos. Rochester y Step-by-Step se superponen en costo por los datos, no por diseño. Título anual correcto.
- **`fig_precio_pct`**: correcta.
- **`fig_tornado`**: cifras correctas. El título muestra solo el punto de muertes.
- **`fig_Se_Sp_Rochester_alternativa`**: ticks de Sp engañosos. La leyenda de falsos negativos dice "mortalidad original", lo que no aplica. En costo, Rochester Se 0,941 y AAP+PCT comparten el naranja.
- **`fig_frontera`**: sin cambios. La etiqueta "Tratar a todos" roza la línea.
- **`fig_consecuencias_sensibilidad_especificidad`**: correcta.
- **`secundario_mezclas/`**: `f_star` y `simplex` son correctas y llevan la orientación declarada; `Se_Rochester` tiene el problema L3.

## 4. README frente a los CSV

Todas las cifras numéricas del README verificadas contra el CSV coinciden: tabla central, plena, medianas, razones, inversas, AVP, tornado, nacional y precio de empate. Las dos afirmaciones falsas son de texto, no de cifras: "coincide con el central" (l. 71) y la "leyenda mort 4 %" (l. 67). Todas las advertencias obligatorias están presentes. El README no usa la convención antigua, pero los CSV secundarios sí ("AAP con PCR").

## 5. Veredicto: **NO PASA**

Los **4 bloqueantes de R7 están corregidos** y las cifras nuevas reproducen exactamente (180 comparaciones). No pasa por el criterio 4 de esta ronda (el README no debe tener afirmaciones que contradigan los CSV ni convenciones antiguas en las salidas) y porque la nota de handoff declara hecho algo que no está hecho:

1. Corregir la l. 71 ("coincide con el central": declarar la diferencia de horizonte, 1.165,9 frente a 1.167,2 M) y la l. 67 (no hay leyenda "mort 4 %").
2. Aplicar de verdad "AAP con PCR" → "AAP+PCR" en los 6 CSV (326 celdas) y corregir la nota de `handoffs/S1.md`.
3. Para la inversa, usar todos los sorteos o declarar el condicionamiento (N1).
4. Recomendados, no bloqueantes: L7, E5, E6, L2, L3, los ticks de Sp, la mediana en el título del tornado, la marca en `ref_Rochester/`, la nota de USD 97,03 y una columna de mediana en la tabla central.

Son ediciones de texto y etiquetas: no hace falta recalcular el modelo.
