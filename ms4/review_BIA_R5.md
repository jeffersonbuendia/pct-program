# Revisión R5 del BIA MS4: reorientación a Rochester − alternativa (14/12/2026)

Revisor: economista de la salud senior (revisión externa). No se modificó código ni datos. Verificación con código propio (`/tmp/r5/indep.py`). Ese código toma solo el árbol de MS2 (`ms2_model_bia.run_bia`) y `data/psa_bia_draws.csv`, y no usa `ms4_bia`, `ms4_alias` ni `ms4_umbrales`.

## Veredicto: **NO PASA** (la aritmética sí pasa; fallan la presentación y la coherencia)

El motor y la tabla central son correctos. El fallo está en lo que queda de la convención antigua, en un archivo obsoleto y en tres afirmaciones del README que no se sostienen.

## 1. Recalculo independiente

- **72/72 celdas** de `bia_Rochester_menos_alternativa.csv`:
  - 5 alternativas × (1, 3 y 5 años con adopción media, más plena en el año índice);
  - combinadas, REVISE II y cohortes individuales;
  - mortalidad MS2 y recalibrada.
  - En costo, falsos negativos, hospitalizaciones y muertes por tratamiento tardío, el error máximo es 2,1e-6 COP (clínicos < 1e-12).
- La adopción se aplica como a_t × alternativa + (1 − a_t) × Rochester puro. Rochester es un residual puro: correcto.
- **IC95% PSA** (20 intervalos: 5 alternativas × 4 desenlaces, a 3 años): idénticos a los del CSV.
- El absoluto de Rochester de 0,198 muertes por tratamiento tardío (3 × 0,0661) es correcto.
- `rol`: 20 filas CENTRAL (combinadas + mortalidad original) y 52 de sensibilidad: correcto.
- La tabla principal, las sensibilidades (REVISE II +328,6 / cohortes −116,5 / recalibrada +110,3) y la adopción plena (+99,9) coinciden con el CSV.
- `verify_ms4_bia.py` y `verify_umbrales.py`: OK.
- Otras cifras del README que coinciden con los CSV:
  - f* y h*: 0,484/774; 0,586/818; 0,333/707.
  - Sp*: 0,487/0,484; 0,570/0,566; 0,402/0,398.
  - Se de Rochester 0,927/0,94/0,941.
  - Aronson −268,3 y Karachi −169,4.
  - P(ambas) 0,857/0,850/0,020/0,028; IC recalibrado −0,0006 a +0,116; fracción por bdd 73%.
  - Tornados −222,3/−159,9; empates USD 102,6/284.
  - Cifras nacionales 389/857/1.448; las 30 filas de puede_concluir = FALSO.
- La prueba de identidad (30 casos) es tautológica por linealidad del motor. No valida nada; no debe presentarse como verificación.

## 2. Correcciones priorizadas

### Críticas (bloquean)

**C1. Archivo obsoleto.** `bia_consecuencias_3anios_Rochester_central.csv` (04:46, anterior a la reorientación; ningún código lo regenera):
- usa la convención antigua (nuevo − actual: −110,2 M, −2,45 falsos negativos);
- marca como `central` los tres juegos de especificidad;
- trae la columna `cop_ahorrado_por_ingreso_evitado`.

Acción: eliminarlo y quitar su mención de S1.

**C2. Nombres de columna contradictorios** en todos los `bia_*` y `umbral_*`:
- `ref_menos_alt_d_muertes_tardio_PCT_menos_comparador` (y `_nuevo_menos_actual`): el nombre afirma las dos orientaciones a la vez. Los valores sí están invertidos correctamente.
- `umbral_notas_psa.csv` conserva en el texto "dMuertes (PCT-Rochester)".

Acción: renombrar a `ref_menos_alt_d_muertes_tardio`.

**C3. Error clínico en la guía de lectura (línea 5).** El README dice "0,035 muertes menos ... cerca de 1 por cada 29.000 lactantes". Ese cálculo es 1000/0,035 e ignora que son 3 cohortes (3.000 lactantes) con adopción parcial.

Lo correcto es aproximadamente 1 por cada 85.000 lactantes atendidos (3.000/0,0352), o aproximadamente 1 por cada 31.000 lactantes manejados con AAP+PCT con adopción plena (1000/0,032).

**C4. "Gasta 110 millones menos" se afirma sin incertidumbre.** El IC95% PSA del costo de Rochester − AAP+PCT es **−54,5 a +343,7 M y cruza 0** (P(costo menor) = 0,87).

- También cruzan 0 PECARN (−147 a +135) y Step-by-Step (−157 a +229). Step-by-Step da +2,1 en el caso base, pero su mediana PSA es −7,4 y P > 0 = 0,47: el signo no es estable.
- La columna "IC95% PSA muertes" de la tabla principal está vacía ("ver nota PSA" solo en la primera fila).
- Valores a reportar (muertes, 3 años):

| Alternativa | IC95% PSA muertes |
|---|---|
| AAP+PCT | +0,002 a +0,412 |
| AAP+PCR | +0,034 a +0,555 |
| PECARN | +0,023 a +0,529 |
| Step-by-Step | +0,005 a +0,453 |
| Tratar a todos | +0,047 a +0,663 |

- Junto a ellos hay que declarar que el caso base (bdd = 0) queda en el borde inferior del PSA: la mediana PSA de muertes para AAP+PCT es 0,114, frente a 0,035 en el caso base. Opciones: usar el PSA recalibrado como IC central o reportar la mediana PSA.

### Mayores

**M1. "Práctica actual" significa dos cosas.** En la tabla central es Rochester. En los tornados, en `fig_impacto_anual` y en "Otras prácticas actuales" es una mezcla con residual PCR y h = 850.

- **No hay tornado ni serie anual para el resultado central Rochester − AAP+PCT.**
- Hay que añadirlos. Las figuras existentes deben llamarse "residual PCR (ilustrativo) − AAP+PCT", no "práctica actual".

**M2. Columnas "alternativa" mal nombradas.** Con adopción media, `*_alternativa` (costo, falsos negativos, muertes) es el **escenario mixto** (20/40/50% de la alternativa más Rochester), no la alternativa pura. El README dice "de la alternativa = 0,198 − diferencia". Hay que renombrar a `*_escenario_con_alternativa` o añadir columnas puras.

**M3. Los umbrales y los "comparadores puros" usan comparador − AAP+PCT, no Rochester − alternativa.**
- Ejemplo: "Step-by-Step +98,1" significa Step-by-Step − AAP+PCT.
- Con un solo Rochester central esto es un análisis secundario por pares. Debe rotularse así en el título de la sección o reexpresarse con base Rochester.
- Los prefijos SO/NE de `ms4_umbrales.py quadrant()` provienen del plano CE alternativa − referencia; con la nueva orientación confunden. Basta el texto explícito, que ya es correcto.

**M4. Títulos de `fig_consecuencias_3anios`.** Dicen "por 1000 lactantes ... al año", pero las barras son acumuladas a 3 años (3 cohortes). Debe decir "acumulado a 3 años, cohortes anuales de 1000".

**M5. `handoffs/S1.md` conserva la convención antigua** sin advertencia ("IBI perdidas", "ingresos", "−COP 213 M"; tablas de R1 a R4 con signo nuevo − actual). Hay que añadir al inicio una nota que diga que las secciones anteriores a "Ronda orientación" usan alternativa − referencia, o retirar esas tablas.

### Menores

- README: AAP+PCR frente a AAP+PCT en muertes dice −0,021; el CSV da −0,0205, que redondea a −0,020.
- Dos cifras de "adopción plena" para el mismo par: +99,9 M (año índice más secuelas del año 0) y +101,1 M (más secuelas a 5 años). Hay que aclarar en la tabla cuál es cuál.
- `cop_ahorrado_por_*`: en los cuadrantes SO la columna viene sin falsos negativos ni muertes al lado. Renombrar a `cop_menos_por_falso_negativo_adicional` o una variante similar.
- `verify_*.py` imprime en consola "IBI" con signo antiguo. Es interno, pero debe homogeneizarse.
- Nomenclatura mixta: "AAP con PCT" en la frontera y "AAP+PCT" en el resto.

## 3. Figuras (revisión visual de las 10 PNG)

| Figura | Hallazgo |
|---|---|
| fig_consecuencias_3anios | Signos inequívocos. Problemas: "al año" (M4); gran espacio vacío bajo el suptítulo; el punto de muertes queda en el borde del IC (C4); los ticks de costo tienen decimales innecesarios ("500,0"). |
| fig_consecuencias_sensibilidad_especificidad | Correcta, sin solapes. Su título de costo también dice "al año". |
| fig_tornado_actual / fig_tornado_pcr | Eje y título con signo explícito y legibles. Pero el título dice "práctica actual" cuando es el residual PCR (M1). |
| fig_impacto_anual | Signos correctos. "Práctica actual" ambigua (M1); sin serie Rochester. |
| fig_umbral_f_star | Correcta. Las etiquetas f* no se solapan. |
| fig_frontera_costo_muertes | Usa valores absolutos, sin problema de signo. Dice "AAP con PCT" en lugar de AAP+PCT. |
| fig_simplex | Correcta. Leyenda de color con signo claro. |
| fig_Se_Rochester | La leyenda tapa el inicio de la línea de REVISE II en el panel de falsos negativos. Hay espacio vacío bajo el suptítulo. |

No hay recortes de texto en ninguna figura.
