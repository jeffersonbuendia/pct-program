# Revisión R1 — Manuscrito 3

**Título revisado:** "Potentially low-value procalcitonin testing in children: nationwide trends and appropriateness indicators from Colombian administrative data"
**Versión revisada:** `ms3/ms3_en_sections_v2.py` + `refs_ms3_en_v2.py` (cambios en `W1_cambios.md`).
**Contraste:** `ms/code/ms3_outputs/*.csv` y `ms/code/ms3_rips_pct_analysis.py`. Volví a correr el script: los 32 *reproduction checks* pasan y los CSV se regeneraron con valores idénticos.
**Restricción:** no hay datos nuevos. Cada comentario va marcado así:
- **[F]** falla fatal si no se corrige.
- **[C]** corregible con redacción o con un análisis de sensibilidad sobre los datos agregados que ya están embebidos en el script.
- **[L]** limitación que solo se puede declarar.

---

## 1. Decisión del editor

**Decisión: reject after review, con invitación a reenviar (*reject and resubmit*).** No es *desk reject*: la pregunta es pertinente, los datos son nacionales y el análisis es reproducible. Como está, sin embargo, el manuscrito no sostiene su mensaje central. Un editor de *Pediatrics* o *J Pediatr* lo rechazaría. En *BMC Pediatrics* podría salir como *major revision* solo si se aplican los tres cambios de la sección 5.

**Los 5 motivos de más peso para rechazar, sin suavizar:**

1. **Los datos contradicen el mensaje central.** El Discussion afirma que "the expansion of the test has not been concentrated where its support is strongest" y que "the tests are not being concentrated in the patients in whom a rapid biomarker is most plausibly useful". La propia Table 2 dice lo contrario. En 2024 un niño con diagnóstico de alta pertinencia tuvo PCT a una tasa de 26.3/1000, frente a 4.4/1000 en bronquiolitis (razón 0.17). Es decir, por paciente el test está unas 6 veces más concentrado en las infecciones bacterianas graves. El "un tercio" en bronquiolitis refleja sobre todo volumen de casos (~157 000 J21/año frente a ~8000/año en los cuatro grupos de alta pertinencia), no propensión a pedir el test. El indicador de proporción, que es la cifra de titular, mezcla esas dos cosas por construcción.
2. **El numerador "bronquiolitis" no es bronquiolitis.** Incluye J20 (bronquitis aguda) y J22 (IRA baja no especificada), y su denominador es solo J21. El 34.6% del grupo (1526/4406) tiene 1–17 años, edades en que ni la guía AAP (1–23 meses) ni la australasiana aplican. Usando solo el numerador de menores de 1 año sobre J21, la tasa de 2024 baja a ~2.5/1000 (399/157 649). Eso es prácticamente igual a la de neumonía/ITU (2.41/1000), así que cae la afirmación del abstract "the rate in bronchiolitis exceeded that in pneumonia and urinary tract infection".
3. **Los códigos de los grupos de alta pertinencia no cuadran con los denominadores.** Methods define osteomielitis como M80–M94 y artritis séptica como M00–M25, que son bloques completos de osteopatías y artropatías (incluyen artritis idiopática juvenil y artralgia M25.5). También define sepsis como A30–A49, que incluye tos ferina A37, escarlatina A38 y A49. Sin embargo, los denominadores son de ~1400–3300 personas/año, una magnitud compatible con códigos específicos (M00, M86, A40–A41), no con bloques. O la etiqueta está mal, o numerador y denominador tienen definiciones distintas. Si es lo segundo, todas las tasas, la razón bajo/alto y los APC de alta pertinencia quedan invalidados. Hay que resolverlo antes de cualquier otra cosa.
4. **La serie temporal no admite el modelo ni la inferencia.** La serie arranca con 9 personas en 2015 (1 en alta pertinencia) y tiene un escalón en 2022 en todos los niveles a la vez. 2025 aporta el 53% de los casos y coincide con denominadores que se duplican (meningitis 1807→3318, osteomielitis 3327→6057, artritis 1380→3031). 2019 también es atípico: los denominadores de alta pertinencia se duplican y luego caen. Un APC log-lineal 2015–2024 resume mal un escalón. El modelo segmentado pone el corte en 2020, aunque el salto es de 2022, y de un IC de 0.32–1.24 se infiere "the pandemic itself does not explain it". Además, varias comparaciones eligen el año base que conviene: proporción y razón "desde 2019", cuando 2016 ya tenía 35.0% y 0.10.
5. **El constructo de "pertinencia" no tiene respaldo y las guías citadas no lo sostienen.** El SSC pediátrico 2020 no recomienda PCT (la deja como prioridad de investigación y cita a NICE: evidencia insuficiente). La guía AAP de ITU 2011 no menciona la PCT. La BTS 2011, por lo que recuerdo y falta verificar en texto completo, desaconseja medir reactantes de fase aguda de rutina en la neumonía, lo cual apunta a "bajo valor" y no a "intermedio". J09–J18 incluye influenza y neumonía viral (J09–J12) dentro del nivel "intermedio". El indicador propuesto (proporción de bajo valor) no está validado, depende del case-mix y de la intensidad de la epidemia de VSR (10.5% en 2020) y se presenta en el título como "appropriateness indicators".

Hay un problema adicional de *editorial office*: quedan marcadores de posición sin completar ("[confirm with the institutional committee]", "Funding None. [Confirm]", COI, email, ORCID) y no se adjunta la checklist RECORD aunque el texto dice seguirla. Con eso, la oficina devuelve el manuscrito antes de enviarlo a revisión.

---

## 2. Revisores

### Revisor 1 (epidemiólogo, datos administrativos de salud)

**R1.1 [F→C] Methods, "Population and appropriateness classification", párrafo 2. Definiciones CIE-10.**
- *Problema:* los rangos declarados (A30–A49, G00–G09, M00–M25, M80–M94, J09–J18, N30–N39, J20–J22) son bloques CIE-10, pero los denominadores del script (p. ej., septic arthritis 1380 en 2024; osteomyelitis 3327) no corresponden a bloques completos.
- *Por qué importa:* sin una lista de códigos idéntica para numerador y denominador, la tasa no es interpretable (RECORD 6.1).
- *Cambio:* añadir una tabla suplementaria S1 con, para cada grupo, (a) los códigos exactos del filtro del numerador (cubo PCT), (b) los códigos exactos del filtro del denominador, (c) la fecha de consulta. Si ambos coinciden en código específico, corregir las etiquetas del texto (p. ej., "septic arthritis (M00)", "osteomyelitis (M86)", "sepsis (A40–A41)"). Si no coinciden, rehacer la consulta; eso ya implicaría datos nuevos y sería un rechazo.

**R1.2 [C] Methods, "Outcomes and indicators"; Results, "Low-value use"; Abstract. Desajuste numerador–denominador en bronquiolitis.**
- *Problema:* numerador J20–J22 de 0–17 años sobre denominador J21. Methods dice que el denominador J21 es "by year and age", pero el script usa solo totales anuales (`BRONCH_J21`), así que el texto y el código no coinciden.
- *Cambio:* análisis de sensibilidad con los datos existentes que dé un límite inferior: numerador solo `<1` año / J21 total. 2024: 399/157 649 = 2.53/1000. Reportarlo junto a la tasa principal (4.37) como rango (2.5–4.4/1000). Con esto se reescribe la frase del Results "In every year, the rate in bronchiolitis was equal to or higher than…". Esa frase además es falsa en 2015 (0.012 vs 0.013 en `table2_rates.csv`). Texto sugerido: *"In 2024, the rate in bronchiolitis and lower respiratory infection was 2.5–4.4 per 1000 depending on the numerator definition, similar to that in pneumonia and urinary tract infection (2.4)."* Corregir también Methods: "denominator by year (all ages 0–17)".

**R1.3 [F→C] Abstract, Results, Discussion párrafo 1, Conclusions. El "one-third" y el indicador de proporción.**
- *Problema:* el 33.5% depende de cuatro decisiones discutibles:
  - excluir R50 del denominador;
  - incluir COVID-19 en el denominador aunque se "describe por separado";
  - incluir 2025, el año que el propio texto considera artefacto;
  - incluir J20/J22 en mayores de 1 año.
- *Cambio:* tabla de sensibilidad de la proporción, toda calculable con los datos actuales:

| Especificación | Proporción "potencialmente bajo valor" |
|---|---|
| Principal (todos los años, sin R50) | 4406/13 156 = 33.5% |
| Sin COVID-19 en el denominador | 4406/12 725 = 34.6% |
| Solo 2015–2024 (sin 2025) | 1890/6158 = 30.7% |
| R50 incluido en el denominador | 4406/16 402 = 26.9% |
| Solo `<1` año como bronquiolitis | 2880/13 156 = 21.9% |

  Reportar "22–35% según especificación", siguiendo la lógica de medidas *narrow vs broad* de Chua 2016 que el propio texto cita.

**R1.4 [F→C] Discussion párrafos 1 y 5; Conclusions. Interpretación del indicador.**
- *Problema:* la proporción depende del volumen relativo de diagnósticos y de la intensidad de la temporada de VSR (la proporción cae a 10.5% en 2020 porque casi no hubo bronquiolitis, no porque cambiara la práctica). Por eso no mide pertinencia.
- *Cambio:* convertir la razón de tasas bajo/alto en el indicador principal y la proporción en secundario o descriptivo. Eliminar "The expansion of the test has not been concentrated where its support is strongest" y "The result does indicate that the tests are not being concentrated in the patients in whom a rapid biomarker is most plausibly useful". Sustituir por: *"Per child seen, testing remained about six times more frequent in high-appropriateness diagnoses than in bronchiolitis, but this gap narrowed over time (rate ratio 0.06 in 2019 to 0.17 in 2024)."* Y añadir la advertencia del año base del punto R1.6.

**R1.5 [F→C] Statistical analysis; Results, "Trends by appropriateness level"; Discussion párrafo 2. Modelado temporal.**
- *Problema:* (a) APC sobre una serie con escalón; (b) los años 2015–2016 tienen 1–6 casos por nivel; (c) el corte segmentado está en 2020 pero el salto es en 2022; (d) no se reportan diagnósticos: sobredispersión (alfa), autocorrelación de residuos (Durbin-Watson o ACF) ni bondad de ajuste; (e) en el modelo segmentado se agrupan seis grupos con efectos fijos, lo que supone pendientes comunes que la propia Table de APC contradice (27.9% a 92.7%).
- *Cambio (todo con los datos actuales):* (i) APC 2017–2024 como sensibilidad, excluyendo los años de conteos mínimos; (ii) modelo segmentado con corte en 2022 (nivel y pendiente), rotulado como exploratorio y *post hoc*; (iii) reportar alfa y ACF de residuos; (iv) reportar por separado las tendencias 2015–2021 y 2022–2024. Borrar "so the pandemic itself does not explain it". Sustituir por: *"Segmented regression did not detect a change at 2020, but the confidence intervals were wide (level 0.32–1.24) and the step occurred in 2022."*

**R1.6 [C] Results, "Low-value use". Años base elegidos a conveniencia.**
- *Problema:* "rose from 22.7% in 2019" y "almost tripled, from 0.06 in 2019" ignoran 2016 (35.0%; 0.10) y 2015–2018, con valores que oscilan. El 2019 es anómalo en los denominadores de alta pertinencia.
- *Cambio:* reportar promedios de periodo (2015–2021 frente a 2022–2024) en vez de años aislados. Texto: *"The share was unstable before 2022 (10.5–35.0%, based on 2–52 individuals per year) and 29.4–34.1% from 2022 to 2024."*

**R1.7 [L/C] Results, "General characteristics"; Abstract. Unidad de análisis.**
- *Problema:* "13 156 individuals" es la suma de celdas (grupo × año × edad × sexo × ámbito × técnica). Una persona con neumonía y sepsis, o atendida en dos años, se cuenta varias veces. La limitación lo dice, pero el abstract y los resultados hablan de "individuals".
- *Cambio:* definir en Methods "individual-cell counts (not de-duplicated)" y usar "person-diagnosis-year counts" en el abstract. Si el cubo permite obtener personas únicas por año sin desagregar, decirlo; si no, declararlo [L].

**R1.8 [L] Methods y limitaciones. Ámbito "procedures" al 99.9%.**
- *Problema:* la PCT de pacientes hospitalizados que se factura dentro de paquetes, estancias o pagos globales puede no aparecer como procedimiento individual. Eso subestimaría de forma diferencial justo a sepsis y meningitis (hospitalizados) y sesgaría hacia arriba la razón bajo/alto y la conclusión de "low coverage".
- *Cambio:* declararlo explícitamente como sesgo de dirección conocida en la limitación 7 y en el párrafo de baja cobertura.

**R1.9 [C] Discussion párrafo 2. 2025 y cambios normativos de RIPS.**
- *Problema:* el texto usa 2025 para el titular (6998; "fewer than 1 in 20" con datos de 2025; sepsis 100.8/1000) y a la vez lo excluye por artefacto. Es inconsistente.
- *Cambio:* toda cifra de 2025 en el abstract y las conclusiones se cambia a 2024, o se marca como "provisional". "Fewer than 1 in 20" debe calcularse con 2024 (26.3/1000 ≈ 1 en 38) o eliminarse. Nombrar como hipótesis específica la transición al RIPS electrónico como soporte de la factura electrónica (Res. 2275 de 2023; verificar número y fechas). También la actualización CUPS si coincide con 2022 (verificar).

**R1.10 [C] Methods. Exclusión de la banda "18".**
- El cubo trae una banda de edad "18" que el script excluye sin que el texto lo mencione, y hay sexo "U" (desconocido). Añadir un diagrama de flujo (RECORD 13.1) con: registros totales → excluidos por edad 18 → excluidos por R50 (3246) → COVID descrito aparte (431) → análisis.

**R1.11 [C] Statistical analysis. "Ratio of annual growth 1.21".**
- El texto dice "Annual growth in bronchiolitis was 1.21 times that in high-appropriateness diagnoses". Es la razón de razones de tasas anuales (1.730/1.426). Redactar: *"the annual rate ratio was 1.21 times higher (interaction term, 95% CI 1.05–1.40)"*. Aclarar que mezcla un denominador J21 con denominadores de otro tipo de consulta.

**R1.12 [L] Comparabilidad de denominadores entre niveles.**
- Los denominadores de neumonía/ITU incluyen consultas ambulatorias leves (p. ej., cistitis en adolescentes, 294 049 personas con ITU en 2024). Eso diluye la tasa intermedia, y no existe un denominador de "gravedad". Declararlo.

**R1.13 [C] Data availability.**
- El script contiene todos los datos agregados. Por eso "available from the author on request" no se justifica y penaliza en RECORD 22.1. Depositarlo en OSF o Zenodo con DOI.

### Revisor 2 (pediatra infectólogo, clínico)

**R2.1 [F→C] Discussion párrafo 3. El argumento contra la "etiquetación inversa" es inválido.**
- *Problema:* se argumenta que el aumento de la proporción de bronquiolitis (22.7%→34.1%) "is difficult to reconcile with a stable group of febrile infants". Pero ese grupo no fue estable. La guía AAP 2021 de lactante febril de 8–60 días (Pantell, citada) incorporó la PCT para los lactantes de 22–60 días y se publicó en agosto de 2021, justo antes del escalón de 2022. Muchos de esos lactantes, sobre todo en temporada de VSR, terminan codificados como J21. Esta hipótesis predice el escalón de 2022, la mayor proporción en menores de 1 año y el aumento simultáneo en todos los niveles.
- *Cambio:* eliminar "Two observations argue against explaining the whole pattern by this mechanism…" y presentar la difusión de la guía de lactante febril como explicación alternativa principal. Análisis posible con los datos actuales: serie anual del numerador de bronquiolitis en `<1` frente a 1–17 años, y del grupo R50 `<1` (excluido, pero disponible en el script). Si el escalón de 2022 se concentra en `<1`, eso apoya la hipótesis. Declarar [L] que el cubo no separa los menores de 90 días.

**R2.2 [F→C] Methods, clasificación; Introduction párrafo 2. Las guías no dicen lo que el texto les atribuye.**
- SSC 2020 (Weiss): no recomienda la PCT para diagnóstico ni para guiar antibióticos. Solo la discute para desescalamiento y la deja como prioridad de investigación. Además existe una actualización pediátrica de SSC de 2026 (en sccm.org) que hay que revisar y citar.
- AAP ITU 2011: no menciona la PCT.
- IDSA/PIDS 2011 (Bradley): según recuerdo (falta verificar en texto completo), establece que los reactantes de fase aguda, PCT incluida, no deben usarse como único criterio para distinguir causa viral de bacteriana y no se miden de rutina en neumonía ambulatoria.
- BTS 2011 (Harris): según recuerdo (falta verificar), "should not be tested routinely".
- *Cambio:* reescribir la justificación de los niveles como "plausibility of added diagnostic information for serious bacterial infection", no como respaldo de guía. Citar como respaldo directo de la PCT solo a Pantell (lactante febril) y Stockmann/Shaikh/Alejandre (precisión diagnóstica). Añadir en Methods: *"No guideline recommends routine PCT testing for any of these diagnoses; the levels reflect the prior probability of serious bacterial infection, not guideline endorsement."*

**R2.3 [C] Methods, clasificación "intermedia". La neumonía incluye influenza y neumonía viral.**
- J09–J11 (influenza) y J12 (neumonía viral) están en el nivel intermedio. Si la PCT de rutina en neumonía viral tiene bajo valor, el nivel intermedio está contaminado. Con los datos actuales no se puede separar (el extracto es por grupo) [L]. Declararlo y suavizar cualquier comparación bronquiolitis frente a neumonía.

**R2.4 [C] Abstract Conclusions y Conclusions. "diagnoses for which guidelines do not recommend routine testing".**
- Esto es cierto para bronquiolitis en menores de 2 años, no para J20/J22 en escolares y adolescentes, que no tienen guía citada. Texto: *"…associated with bronchiolitis or other lower respiratory infections; for bronchiolitis, guidelines advise against routine blood tests."*

**R2.5 [C] Introduction párrafo 2. Borland 2025 está sub-citado y mal resumido.**
- El texto dice "addresses biomarkers in relation to unexpected deterioration". La guía dice literalmente "There is no role for blood tests in managing infants presenting to hospital and hospitalised with bronchiolitis" y recomienda *considerar* FBC/CRP/PCT solo ante deterioro inesperado (consenso) o ingreso a UCI (débil). Es el apoyo más directo que tiene el manuscrito y debería citarse así, junto a Ralston, en Methods.

**R2.6 [C] Discussion párrafo 5. "Low coverage" en infecciones bacterianas graves.**
- El párrafo admite que no es infrautilización, pero el abstract y el párrafo 1 sí lo sugieren ("fewer than 1 in 20"). Clínicamente, en meningitis el LCR decide, y en osteomielitis y artritis séptica se usan PCR y VSG. Una baja cobertura de PCT es esperable y no es un hallazgo. Eliminar del abstract o reformular como descriptivo.

**R2.7 [C] Discussion párrafo 3. "Repetition" (encuentros/persona).**
- La artritis séptica (2.11) y la meningitis (2.05) tienen más encuentros por persona porque la PCT se usa para monitorizar. En bronquiolitis (1.42) la repetición es baja, lo que es coherente con una prueba única de cribado en un lactante febril. Usarlo como evidencia a favor de la hipótesis R2.1, no omitirlo.

**R2.8 [L] Ausencia de resultados clínicos.**
- Sin vínculo con antibióticos, cultivos ni desenlaces, el término "low value" (sin el "potentially") no se sostiene en ningún lugar del texto. Ver la sección 3.

**R2.9 [C] Discussion párrafo 4. Generalización.**
- "which suggests that it is not specific to Colombia" no está respaldado. Cotter informa un 15% de PCT en hospitalizaciones por sepsis en EE. UU. frente a un ~2.6% en Colombia (2024), así que los niveles son de otro orden. Eliminar o sustituir por "growth is also reported in US children's hospitals".

---

## 3. Auditoría de consistencia

### 3a. Cifras contra los outputs (script re-ejecutado, `ms3_outputs/*.csv`)

| Cifra (ubicación) | Manuscrito | Output | Estado |
|---|---|---|---|
| Total personas (Abstract/Results) | 13 156 | 13 156 | OK |
| % en 2025 | 53.2% | 53.19% | OK |
| Bronquiolitis % total | 33.5% | 33.49% | OK |
| Bronquiolitis en `<1` | 53.4% | 53.39% | OK |
| Proporción 2019/2022/2024/2025 | 22.7/29.4/34.1/36.0 | 22.71/29.35/34.14/35.95 | OK |
| APC alto/intermedio/bajo | 42.6/70.1/73.0 | 42.63/70.12/72.99 | OK |
| IC del APC bajo | 55.7–92.2 | 55.69–92.20 | OK |
| APC por grupo (6 grupos) | — | apc.csv | OK |
| Tasa 2024 bajo/alto/intermedio | 4.37/26.29/2.41 | 4.370/26.289/2.413 | OK |
| Razón 2019 → 2024 | 0.06 → 0.17 | 0.057 → 0.166 | OK ("almost tripled" = ×2.9) |
| Sepsis/meningitis 2025 | 100.8/66.3 | 100.82/66.31 | OK |
| Razón de crecimiento | 1.21 (1.05–1.40) | 1.21 (1.05–1.40) | OK |
| Segmentada | 1.67/0.63/1.05 | igual | OK |
| % varones, `<1`, automatizado | 53.1/41.0/99.1 | 53.13/41.0/— | OK (99.1 no está en el check; verificar) |
| "In every year, rate bronchiolitis ≥ pneumonia/UTI" | afirmado | 2015: 0.012 < 0.013 | **FALSO en 2015** |
| "rate in bronchiolitis exceeded pneumonia/UTI" (Abstract) | 4.4 > 2.4 | límite inferior `<1`/J21 = 2.53 | **No robusto** |
| Tabla 2, columna Table 1 % "12.9" ITU | 12.9 | 12.90 | OK |
| Figure 1 | path `/home/claude/results/rips_fig1_appropriateness_en.png` (9 dic) | `ms3_outputs/figure1.png` (regenerada) | **Verificar que sean la misma figura** |
| "13 156 individuals" | individuos | suma de celdas | **Unidad mal descrita** |
| Methods: denominador J21 "by year and age" | por edad | solo por año en el script | **Inconsistente** |

Todas las cifras reproducen el script. Los problemas están en las afirmaciones y en la unidad de análisis, no en la aritmética.

### 3b. Afirmaciones sin respaldo o contradictorias
- "The expansion of the test has not been concentrated where its support is strongest" (Disc. p1) y "tests are not being concentrated…" (Disc. p5): **contradichas por la Table 2** (razón 0.17).
- "the pandemic itself does not explain it" (Disc. p2): inferencia a partir de un resultado nulo con IC amplio.
- "difficult to reconcile with a stable group of febrile infants" (Disc. p3): la premisa es falsa (guía AAP 2021).
- "not specific to Colombia" (Disc. p4): extrapolación.
- "first nationwide study… in a Latin American country" (Strengths): sin búsqueda documentada.
- "fewer than 1 in 20 children with sepsis, meningitis…" (Disc. p1): sepsis 2025 = 1 en 10. Además usa 2025, el año declarado artefacto.
- Methods: "in which PCT supports the diagnosis or monitoring of a serious bacterial infection" (alta pertinencia): sin cita, y para osteomielitis y artritis la propia limitación admite que no hay guía.

### 3c. Inconsistencias entre secciones
- 2025 se excluye de los APC pero alimenta el titular del abstract (6998; 53.2%; 47.8/1000).
- El encabezado de Methods dice "Low value:", el de Results "Low-value use", Table 1 "Low value" y Table 2 "Low value (bronchiolitis)". El abstract, el título y el Discussion dicen "potentially low value".
- Abstract Results: "its share rose from 22.7% in 2019 to 34.1% in 2024" frente a Figure 1b, que muestra 35% en 2016.
- Methods dice "rates… for each appropriateness level", pero el nivel bajo usa un denominador de otra fuente (consulta J21) que el texto no menciona en el abstract.

### 3d. Lenguaje causal injustificado
- "driven by" (TITLES[0], no usado; no reutilizar).
- "points to a cause that acts on the test".
- "the pandemic itself does not explain it".
- "The expansion… has not been concentrated".
→ Sustituir por un lenguaje descriptivo y asociativo.

### 3e. "Low value" frente a "potentially low value"
Hay 9 apariciones de "low value"/"low-value" sin "potentially": Methods (×3), Results (encabezado y texto ×3), Table 1, Table 2 (encabezado y pie), leyenda de Figure 1 implícita y script (etiquetas de la figura: "Low value (bronchiolitis)"). Hay que cambiarlas en el texto, las tablas y la figura regenerada.

### 3f. STROBE/RECORD pendientes
Falta lo siguiente:
- checklist RECORD adjunta;
- RECORD 1.1 (tipo de base en título o abstract: parcial);
- RECORD 6.1 (listas de códigos completas para numerador y denominador; ver R1.1);
- RECORD 6.2 (validación de códigos: ausente);
- RECORD 12.1 (limpieza; banda 18, sexo U);
- RECORD 13.1 (diagrama de flujo);
- STROBE 12 (sensibilidad: ninguna especificada);
- STROBE 9 (sesgos: no hay sección);
- RECORD 22.1 (acceso al código y a los datos);
- fecha de extracción del cubo (solo en el script: noviembre 2026);
- ética, financiamiento y COI con marcadores sin resolver.

---

## 4. Auditoría de referencias (14 de las 18 nuevas, más Cotter)

Verifiqué en PubMed (metadata y abstract; texto completo en PMC cuando estaba disponible).

| Clave | PMID | Existe | ¿Respalda lo que dice el texto? |
|---|---|---|---|
| stockmann | 28158460 | Sí | **Sí.** "No child with PCT <0.1 ng/mL had typical bacteria detected" (EPIC, n=532). |
| kirolos | 31541233 | Sí | **Sí.** 32 guías; "widespread agreement… avoidance of the use of unnecessary diagnostic tests". |
| borland | 40685806 | Sí (PMC12397848) | **Lo dice con menos fuerza de lo que podría.** El texto completo dice "There is no role for blood tests…" y "Consider… (FBC, CRP, PCT)" solo ante deterioro inesperado o UCI. Conviene citarlo así (R2.5). |
| alejandre | 32929531 | Sí | **Sí, con una matiz.** IBI 26.8%; mejor AUC de la PCT que de la PCR (p<0.001). Es unicéntrico y en UCIP; el texto ya lo restringe a un subgrupo. Correcto. |
| tchou | 34667087 | Sí | **Dice más que la fuente.** Las 5 recomendaciones son antibióticos IV→VO, estancia del lactante febril, fototerapia, antibiótico en NAC y antibióticos ante riesgo materno. Ninguna trata pruebas en enfermedad respiratoria. Quitarlo de "target tests… in respiratory illness". |
| quinonez | 23955837 | Sí | **Parcial.** Incluye "no radiografía de tórax en bronquiolitis" (una prueba) pero ninguna recomendación sobre laboratorio. Aceptable para "tests and treatments in respiratory illness". |
| mullan | 38349290 | Sí | **Sí.** "decreasing diagnostic testing related to respiratory conditions… viral respiratory tract infections". |
| chua16 | 27940698 | Sí | **Sí.** Medidas *narrow* (9.6%) frente a *broad* (14.0%); "may vary substantially with measure specification". |
| chua20 | 31911477 | Sí | **Dice más que la fuente.** Compara aseguramiento público y privado; no analiza la especificación *narrow/broad*. Quitarlo de "{chua16,chua20}" en las dos frases sobre especificación (Intro p3, Disc. p6). Puede citarse para "children frequently receive low-value services". |
| dorney | 36530152 | Sí | **Sí** (0.2%→1.8%, ×9; bronquiolitis/VSR 15.6% relativo a hemograma, cuarta tras sepsis 28.7%, fiebre y edema/falla respiratoria). Precisar que es por visita en urgencias de 33 hospitales PHIS. |
| bakkum | 39290182 | Sí | **Sí, con matiz.** ×14 (0.2%→2.8%), 2–23 meses, PHIS. Antibióticos ρ=0.31, P=0.06, es decir, una tendencia positiva no significativa y ecológica. "without an association with lower antibiotic prescribing" es fiel a sus conclusiones, pero conviene añadir "hospital-level". |
| weiss | 32032273 | Sí (texto completo en PMC) | **Dice más que la fuente para la clasificación.** La PCT solo se discute para desescalamiento, con evidencia insuficiente, y queda como prioridad de investigación. No respalda que la sepsis sea "high appropriateness" para la PCT. Además, existe una actualización SSC pediátrica de 2026 que no se cita. |
| aaputi | 21873693 | Sí | **No respalda el papel de la PCT.** La guía no la menciona. Válido solo para "UTI is a setting where SBI must be sought". |
| bradley | 21880587 | Sí | Existe. El abstract no habla de la PCT. Recuerdo, sin haberlo verificado en esta revisión, que la guía dice que los reactantes de fase aguda no se miden de rutina en ambulatorios y no distinguen etiología por sí solos. Verificar en texto completo (PMC7107838). |
| harris (BTS) | 21903691 | Sí | El abstract no informa. Recuerdo, pendiente de verificar, que la BTS desaconseja medir reactantes de fase aguda de rutina. Si se confirma, **contradice** la clasificación de la neumonía como "intermedia" y debe discutirse. |
| vandebeek | 27062097 | Sí | Sin abstract en PubMed; no verificado. Confirmar en texto completo qué dice sobre la PCT sérica. |
| cotter (orig.) | 34964049 | Sí | **Sí.** "odds of PCT testing increased at a significantly greater rate than that of CRP"; variabilidad entre hospitales. Dato útil para R2.9: sepsis 15%, febril `<2` m 18%. |

No audité shaikh ni schwartz14. Las 14 verificadas existen y los metadatos (PMID/DOI) coinciden con `refs_ms3_en_v2.py`. **Citas que dicen más que la fuente:** tchou, chua20, weiss y aaputi (estas dos, como respaldo de la clasificación), y posiblemente harris y bradley (pendientes de verificar en texto completo). Borland está citado con menos fuerza de la que tiene.

---

## 5. Los 3 cambios de mayor impacto (de rechazo a revisión)

1. **Resolver y documentar las definiciones CIE-10 y rehacer el constructo de bronquiolitis.** Tabla S1 con códigos idénticos de numerador y denominador; etiquetas corregidas. Separar bronquiolitis `<1` año (J21) de "otra IRA baja" (J20/J22, 1–17 años). Presentar la tasa de bronquiolitis como un rango con límite inferior (`<1`/J21 ≈ 2.5/1000 en 2024) y retirar "exceeded pneumonia and UTI". Si las definiciones no coinciden, el manuscrito no tiene arreglo sin datos nuevos.
2. **Cambiar el mensaje y el indicador principal.**
   - La razón de tasas bajo/alto pasa a ser el indicador primario y la proporción, con su tabla de sensibilidad 22–35%, a secundario.
   - Eliminar las frases contradichas por la Table 2.
   - Tratar la guía AAP 2021 de lactante febril como explicación alternativa principal del escalón de 2022 y de la proporción de bronquiolitis.
   - Usar "potentially low value" en todas partes, incluidas tablas y figura.
   - Sacar 2025 del abstract y de las conclusiones.
   - Reescribir la justificación de los niveles sin atribuir a las guías lo que no dicen (Weiss, AAP-ITU, BTS, Bradley).
3. **Re-especificar el análisis temporal como descriptivo-exploratorio con sensibilidades.**
   - APC 2017–2024.
   - Modelo segmentado con corte en 2022 (*post hoc*).
   - Alfa y ACF de residuos.
   - Promedios de periodo en lugar de años base elegidos.
   - Eliminar la inferencia causal sobre la pandemia.
   - Completar RECORD (checklist, diagrama de flujo, código en un repositorio con DOI) y los marcadores de ética, financiamiento y COI.
