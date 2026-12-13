# Revisión R2 — Manuscrito 3 (v3)

**Título evaluado:** "Procalcitonin testing in Colombian children by associated diagnosis, 2015–2025: an exploratory analysis of potentially low-value use in national administrative data"
**Material revisado:** `ms3_en_sections_v3.py` (renderizado con sus CSV), `refs_ms3_en_v3.py`, `code/ms3_sensitivity.py`, `outputs/S1–S10`, `outputs/figure1_v3.png`, `response_to_R1.md`, `W2_decisiones_autor.md`. Contraste: `ms/code/ms3_rips_pct_analysis.py` y `ms/code/ms3_outputs/`. La ronda 1 (`review_R1.md`) se leyó solo para comprobar si las respuestas resuelven lo que pedía.
**Panel:** editor asociado (revista pediátrica general) + Revisor A (bioestadística/series temporales) + Revisor B (urgencias pediátricas/antimicrobial stewardship). Ninguno participó en la ronda 1.
**Marcas:** [F] fatal; [C] corregible con texto o con análisis de los datos ya embebidos; [L] limitación que solo puede declararse. No hay datos nuevos.

---

## 1. Decisión editorial

**Major revision, condicionada.** v3 resolvió lo esencial de la ronda 1. El mensaje central ya no contradice los datos: el indicador principal es la razón de tasas y el "un tercio" se presenta como volumen. Además, todas las cifras se leen de CSV, la mayoría de las referencias problemáticas se retiró y los análisis nuevos están rotulados como exploratorios. El manuscrito ya no merece un rechazo por diseño. Sin embargo, todavía no puede enviarse, por cinco motivos:

1. **[F, depende del autor] Las tasas siguen sin poder interpretarse mientras no exista la Tabla S1.** La razón de tasas es ahora el indicador principal y descansa por completo en denominadores de alta plausibilidad que, con los datos de 2024, son muy pequeños para un país entero: sepsis 1474, meningitis 1807 y artritis séptica 1380 personas de 0–17 años. Si el numerador (cubo PCT) usa una lista de códigos más amplia que el denominador (cubo RIPS), la tasa de alta plausibilidad queda inflada y el "6 veces" es un artefacto. v3 lo declara con honestidad, pero declararlo no lo resuelve. Si las listas no coinciden, el indicador principal cae y la decisión pasa a rechazo.
2. **[C] La dirección del sesgo por facturación en paquetes está invertida, y la inversión se introdujo en v3.** Si la PCT de pacientes hospitalizados (sepsis, meningitis) se subregistra más que la de diagnósticos ambulatorios, la tasa de alta plausibilidad observada es menor que la real. En consecuencia, la razón bajo/alto observada queda sesgada **hacia arriba** y la brecha aparente es **menor** que la real. El texto dice lo contrario ("biased downwards, towards a larger apparent gap"). El revisor 1 de R1 (R1.8) lo había planteado bien ("sesgaría hacia arriba la razón bajo/alto"), y la respuesta lo invirtió. Esto debilita además el argumento de que la brecha se "estrecha", porque cualquier cambio en el empaquetamiento a lo largo del tiempo mueve la razón.
3. **[C] El "escalón de 2022 en todos los grupos a la vez" no es homogéneo, y es justamente lo que explica que la brecha se estreche.** En tasas, de 2021 a 2022 el salto fue ×2.7 en alta plausibilidad, ×5.9 en intermedia y ×5.6 en bajo valor. En un NB exploratorio con escalón específico por nivel (mi análisis, abajo), el cambio de nivel en 2022 fue 1.98 (IC 1.28–3.05) en alta, 1.66 (1.11–2.48) en intermedia y 3.59 (2.03–6.32) en bajo valor. Además, el modelo segmentado del manuscrito excluye el grupo de bronquiolitis (solo usa los 6 grupos con denominador RIPS), pero Discussion y Conclusions extienden el escalón a "all diagnosis groups". El "estrechamiento" de la razón (0.05→0.17) es esencialmente un salto de nivel en 2022 concentrado en los grupos respiratorios. No es una tendencia, y el término de interacción log-lineal (1.21/año) lo describe mal.
4. **[C] La hipótesis AAP 2021 está mejor tratada que en v2, pero se lee con más benevolencia de la que permiten los propios datos, y la tercera hipótesis (factura electrónica) no encaja en la cronología.** (a) En menores de 1 año, el grupo R50 (fiebre sin foco, que es la codificación natural del lactante febril con estudio negativo) creció solo ×2.7, frente a ×5.5 en los diagnósticos clasificados. Su peso dentro de los conteos <1 año bajó de 30.7% en 2021 a 17.7% en 2022. Eso no "neither supports nor excludes": pesa en contra de un efecto puro de la guía y es compatible con un desplazamiento de la codificación de R50 a diagnósticos respiratorios específicos, que por sí mismo inflaría el grupo "potencialmente bajo valor". (b) No hay evidencia de que la guía estadounidense se adoptara en Colombia en 2021–2022, y el texto no lo dice. (c) Según mi lectura de la guía, Pantell 2021 excluye a los lactantes con bronquiolitis clínica (verificar en texto completo). Si es así, el mecanismo solo opera cuando la bronquiolitis no era evidente en la evaluación inicial. (d) La transición del RIPS como soporte de la factura electrónica (Res. 2275 de 2023, con el calendario modificado por Res. 558 y 1884 de 2024) entró en operación entre octubre de 2024 y abril de 2025. Explica el salto de 2025, no el escalón de 2022.
5. **[C] El titular sigue incluyendo 2025 aunque el texto dice que no lo hace.** La Discussion afirma "we base our headline figures on 2015–2024", pero el abstract, la Discussion p1 y las Conclusions dan 33.5% (todos los años; 2025 = 53% de los conteos) y 53.4% en <1 año (también con 2025). Con 2015–2024 las cifras son 30.7% y 48.4%. La Tabla 1 y la Tabla 3 (fila principal) también incluyen 2025. Se suman la comparación "157 649 con J21 frente a 210 conteos de alta plausibilidad" (denominador contra numerador; debería ser 157 649 frente a 7988 personas atendidas) y el uso de los 3 puntos de 2022–2024 con IC.

**¿Sostiene honestamente el título y las conclusiones?** En lo esencial, sí. El título es descriptivo y prudente ("exploratory", "potentially"), y las conclusiones ya reconocen que la concentración por paciente favorece a los diagnósticos de alta plausibilidad. Quedan tres desvíos: (i) "step in 2022 across all diagnosis groups" sugiere un factor común que los datos no muestran con esa homogeneidad; (ii) "the relative gap ... is closing" se presenta como tendencia cuando es un escalón; (iii) "2015–2025" en el título y las cifras principales con 2025 contradicen la decisión declarada de tratar 2025 como provisional. **Afirmaciones causales residuales:** "A simultaneous rise across unrelated diagnoses suggests a factor acting on testing rather than on any one disease" (inferencia causal sobre conteos, sin ajustar por el rebote respiratorio post-pandemia; neumonía pasó de 82 012 a 162 919 personas atendidas entre 2021 y 2022). También "this reflects the large number of children seen with these diagnoses more than a higher propensity to test them" (aceptable como lectura de tasas, siempre que los denominadores sean válidos; ver motivo 1). **Coherencia del reencuadre:** buena en Abstract, Methods y Results. Hay fugas en la Figura 1 (eje "% of individuals", "low value" sin "potentially"), en los CSV del repositorio ("appropriateness", "High appropriateness", "Low value") y en el abstract, que no dice que el indicador principal se cambió después de la revisión.

---

## 2. Comentarios de los revisores

### Revisor A — bioestadística y series temporales

**A1 [C] Discussion p5 ("Importantly, PCT performed during hospital admissions…") y Limitación 9. Dirección del sesgo invertida.**
- *Problema:* razón = tasa_bajo / tasa_alto. Si se subestima más tasa_alto, la razón observada es mayor que la real: el sesgo va hacia arriba y la brecha aparente es más pequeña.
- *Por qué importa:* es un error lógico verificable por cualquier revisor y afecta directamente al indicador principal. Además, si la proporción empaquetada cambió con el tiempo (por ejemplo, con nuevos modelos de contratación), puede producir un "estrechamiento" espurio.
- *Cambio exacto:* sustituir "would bias the rate ratio of potentially low-value to high-plausibility diagnoses downwards, towards a larger apparent gap" por: "would bias the rate ratio of potentially low-value to high-plausibility diagnoses upwards, that is, towards a smaller apparent gap; the true per-patient concentration in high-plausibility diagnoses may therefore be larger than observed, and changes in packaging over time could contribute to the apparent narrowing." Corregir también `response_to_R1.md` (R1.8).

**A2 [C] Results "Trends and the 2022 step" p2; Discussion p2; Conclusions; Abstract ("with a step in 2022 across all groups at once"). Heterogeneidad del escalón y exclusión del grupo de bronquiolitis del modelo segmentado.**
- *Problema:* la frase "by a similar factor" se apoya en conteos (S7), no en tasas. En tasas, el escalón 2021→2022 fue ×2.7 en alta, ×5.9 en intermedia y ×5.6 en bajo valor. El modelo segmentado (S6) agrupa solo sepsis, meningitis, osteomielitis, artritis séptica, neumonía e ITU, sin bronquiolitis, y supone un escalón común.
- *Por qué importa:* el escalón diferencial es lo que mueve la razón de 0.05 a 0.17. Leído como "factor común", oculta el hallazgo principal.
- *Cambio exacto:* (i) en `ms3_sensitivity.py`, añadir a S6 una especificación exploratoria con los 7 grupos (bronquiolitis con denominador J21), tendencias por grupo y escalón por nivel (`y ~ grp + grp:t + C(lev):post`). Con los datos embebidos obtuve RR de nivel 1.98 (1.28–3.05) en alta, 1.66 (1.11–2.48) en intermedia y 3.59 (2.03–6.32) en bajo valor. Con escalón común y bronquiolitis incluida, 2.09 (1.32–3.31). (ii) Reemplazar "by a similar factor" por "Counts rose in all groups in 2022, but the rise in rates differed: ×2.7 in high-plausibility, ×5.9 in intermediate and ×5.6 in potentially low-value diagnoses". (iii) En Abstract y Conclusions, cambiar "across all groups at once" por "in all groups, larger in respiratory diagnoses". (iv) En Methods, declarar que el modelo segmentado original excluye bronquiolitis.

**A3 [C] Results p3 ("The growth in the rate of potentially low-value use was 1.21 times…"); Discussion p1 ("the relative gap … is closing"). Interacción log-lineal sobre una serie con escalón.**
- *Problema:* un término grupo×año ajustado sobre 10 puntos con un escalón en 2022 mide el escalón, no un crecimiento anual. Antes del escalón, la razón fue estable: 0.0484 en 2015–2021 y 0.0487 en 2017–2021 (S4).
- *Por qué importa:* "closing" sugiere una tendencia continua que los datos no muestran. Entre 2022 y 2024 la razón es plana (0.16, 0.18, 0.17).
- *Cambio exacto:* "The rate ratio was stable before 2022 (pooled 0.05 in 2015–2021 and in 2017–2021) and higher and stable from 2022 (0.16–0.18), consistent with a level shift rather than a continuing trend." Pasar la interacción a la Tabla 4 como análisis secundario, con la advertencia "summarises a step, not a trend". En Discussion p1 y Conclusions, sustituir "is closing / narrowed" por "was smaller from 2022 onwards".

**A4 [C] Results "Trends" p2 y Tabla 4: APC 2022–2024 con IC.**
- *Problema:* tres puntos, dos parámetros y alfa en la frontera (0.00). Los IC son de Wald sin escalar. En bajo valor e intermedio la Pearson χ²/gl es 3.08–3.09, es decir, sobredispersión ignorada. El "32.9% (95% CI 19.4 to 47.9)" es falsamente preciso.
- *Por qué importa:* un revisor estadístico lo marca de inmediato y resta credibilidad al resto de la Tabla 4.
- *Cambio exacto:* reportar el cambio 2022→2024 como cociente simple sin IC, o con IC escalados por Pearson χ²/gl. En la Tabla 4 dejar "n/e" en los IC de G para todos los grupos. Borrar "(95% CI 19.4 to 47.9)" del texto.

**A5 [C] Results "Trends" p1 ("Estimates were similar when 2015–2016 were excluded").**
- *Problema:* el APC de alta plausibilidad pasa de 42.6% a 33.9%, y antes del escalón (F2, 2017–2021) es 4.5% (−7.2 a 17.5). El APC 2015–2024 de alta plausibilidad lo producen casi por completo los años 2015–2016 (1 y 8 conteos) y el escalón.
- *Cambio exacto:* "Excluding 2015–2016 reduced the APC for high-plausibility diagnoses from 42.6% to 33.9%; before the step (2017–2021) it was close to zero (4.5%, −7.2 to 17.5), so the full-period APC mainly reflects the 2022 step and the minimal early counts." Retirar la palabra "similar".

**A6 [C] Methods "Statistical analysis" y Results: Durbin–Watson y ACF con n = 10.**
- *Problema:* con 10 puntos (o 8, o 5), DW y ACF de lag 1 no tienen potencia ni distribución de referencia útil. En el modelo agrupado se calculan sobre residuos promediados por año. El rango "DW 1.2–2.6" mezcla señales opuestas.
- *Cambio exacto:* mantenerlos en la Tabla 4, pero añadir en Methods: "With 10 annual points these diagnostics have little power and are reported descriptively". En Results, retirar "so the log-linear model is a coarse summary" como si se dedujera de DW/ACF y justificarlo por el escalón visible.

**A7 [C] Discussion p2 ("the post hoc model with a cut at 2022 detected a level shift"). Punto de corte elegido por los datos.**
- *Problema:* un corte elegido mirando la serie produce un efecto "significativo" casi por construcción. Probar varios cortes (2020, 2021, 2022) sin corrección agrava el problema.
- *Cambio exacto:* añadir "Because the cut was chosen after inspecting the data, its confidence interval and p value overstate the evidence (they do not account for the search over break points)". Mencionar que con el corte en 2021 no se detectó cambio de nivel (S6: 0.89, 0.49–1.63), lo que confirma que el escalón es de 2022 y no de 2021.

**A8 [C] Methods "Outcomes and indicators"; Abstract Methods. Definición de la unidad.**
- *Problema:* el texto dice "counted once in each diagnostic group and year". En el cubo, la persona se cuenta una vez por celda (grupo × año × banda de edad × sexo × "setting" × técnica). Una persona con prueba automatizada y manual, o registrada en consulta y en procedimientos, o un lactante que cumple 1 año dentro del año, cuenta dos veces (ejemplo en el script: bronquiolitis 2016 <1 M, automated 8 + manual 1).
- *Cambio exacto:* "counted once per cell of the cube (diagnostic group, year, age band, sex, file type and assay); because cells are summed, the same person may be counted more than once within a group and year, across groups and across years." Aplicarlo también a "41.0% were younger than 1 year" y "53.1% male" (son proporciones de conteos de celda).

**A9 [C] Results p1 ("99.9% were in the procedures setting") y Methods ("Counts were described by … setting").**
- *Problema:* "procedures" es el tipo de archivo RIPS (AP frente a consultas), no el ámbito clínico (urgencias, hospitalización, ambulatorio). El estudio no puede distinguir urgencias de hospitalización, y eso es clave para la hipótesis del lactante febril y para comparar con Cotter (hospitalizaciones) y Dorney (urgencias).
- *Cambio exacto:* "99.9% were recorded in the procedures file of RIPS; the clinical setting (emergency department, inpatient, outpatient) cannot be identified in the extract." Retirar "setting" de la lista de desagregaciones descritas y añadirlo como [L] a las limitaciones.

**A10 [C] Abstract Results y Discussion p1. Cifras principales con 2025 incluido.** Ver motivo 5.
- *Cambio exacto:* encabezar con 2015–2024: "30.7% (19.6–34.6% across specifications restricted to 2015–2024 … )" y "48.4% in infants younger than 1 year". Dar las cifras con 2025 como sensibilidad. Recalcular "22–35%" y "one-fifth to one-third" sobre las especificaciones 2015–2024 de S2 (30.7, 32.5, 23.3, 19.6). Añadir a `ms3_sensitivity.py` la versión 2015–2024 de `bronchiolitis_lt1_share_of_all_lt1` (yo obtuve 48.39%). Alternativa: si el autor prefiere mantener 2015–2025, borrar "we base our headline figures on 2015–2024". Lo que no puede hacer es decir ambas cosas.

**A11 [C] Discussion p1 ("157 649 with J21 alone in 2024, against 210 counts in high-plausibility diagnoses").**
- *Problema:* compara personas atendidas (denominador) con conteos de PCT (numerador).
- *Cambio exacto:* "(157 649 children seen with J21 alone in 2024, against 7988 seen with high-plausibility diagnoses)".

**A12 [C] Conclusions y Abstract Conclusions ("about one-fifth to one-third").**
- *Problema:* el rango de especificaciones es 17.6–34.6% con 2025 y 19.6–32.5% sin él. La especificación más conservadora queda por debajo de un quinto.
- *Cambio exacto:* "between about one-fifth and one-third (17.6–34.6% depending on specification)", o recalcular con 2015–2024 (A10).

**A13 [L] Intervalos de confianza de la razón de tasas por año (Poisson del numerador).** Están bien declarados. Añadir que ignoran la sobredispersión (alfa 0.14–0.20 en los modelos) y la incertidumbre del denominador, así que son anticonservadores.

**A14 [C] Figura 1.**
- Panel c: el eje "% of individuals with PCT" debe ser "% of counts with PCT". El título debería mostrar n por barra, o al menos 2015 (n = 9) y 2016 (n = 60), porque las barras de 2015–2017 se basan en 9–63 conteos.
- Panel b: el eje "low value / high plausibility" debe ser "potentially low value / high plausibility". El IC de 2015 (0.008–0.92) domina la escala, así que conviene empezar en 2016 o marcar 2015 como no interpretable.
- Panel a: el eje debe ser "Counts with PCT per 1000 individuals seen". La leyenda se superpone a los datos de 2015. El punto de alta plausibilidad 2025 aparece sin el sombreado de "provisional" en el panel b.
- Regenerar desde `ms3_sensitivity.py` y mantener la misma ruta.

**A15 [C] Repositorio y CSV.** `S9_flow_counts.csv`, `table1_by_group.csv` (columna `appropriateness`, valor "Low value") y el código conservan la terminología antigua ("appropriateness", "High appropriateness", "Low value"). Como el repositorio será público con DOI, renombrar a "plausibility" y "Potentially low value" para que coincida con el texto.

### Revisor B — urgencias pediátricas y antimicrobial stewardship

**B1 [C] Discussion p2, primera hipótesis (AAP 2021). Las predicciones están mal enunciadas y el dato R50 se omite.**
- *Problema:* (a) el escalón en R50 <1 año fue ×2.7, menor que en los diagnósticos clasificados <1 año (×5.5), y el peso de R50 dentro de los conteos <1 año bajó de 30.7% (2021) a 17.7% (2022). Un efecto puro de la guía de lactante febril haría crecer más el R50 infantil, no menos. (b) El texto no dice si la guía AAP se adoptó en Colombia (no hay guía nacional citada), ni que se aplica a los 8–60 días, una franja que la banda "<1 año" no aísla. (c) Según mi lectura, la guía excluye a los lactantes con bronquiolitis clínica (verificar en el texto completo de Pantell 2021). Si es así, el mecanismo solo cubre a lactantes en quienes la bronquiolitis no era evidente al momento de evaluar.
- *Por qué importa:* la hipótesis es la explicación benigna del hallazgo de bronquiolitis. Si se presenta con más fuerza de la que tiene, el lector la tomará como exculpatoria.
- *Cambio exacto:* sustituir "This hypothesis predicts a step in 2022, a higher proportion of bronchiolitis in infants and an increase in other diagnoses; it does not by itself explain … neither supports nor excludes it" por: "The data give it limited support: the step was similar in children aged 1–17 years (×4.8) and in infants (×5.5), and testing in infants with unspecified fever, the code expected for a febrile infant with a negative evaluation, rose less (×2.7) than in classified diagnoses, so that its share of infant counts fell from 30.7% in 2021 to 17.7% in 2022. This pattern is also compatible with a shift in coding from unspecified fever to specific respiratory diagnoses, which would itself enlarge the potentially low-value group. We found no evidence on whether this US guideline was adopted in Colombia, and the age bands do not isolate infants aged 8–60 days." Añadir la fila R50 <1 a S7 en Results (ya existe en el CSV) y el porcentaje de R50 entre los conteos <1 año a S10.

**B2 [C] Discussion p2, tercera hipótesis (factura electrónica). Cronología.**
- *Problema:* la Res. 2275 de 2023 adoptó el RIPS como soporte de la factura electrónica de venta. Su transición (modificada por las Res. 558 y 1884 de 2024; esta última fue derogada por la Res. 948 de 2026) fijó el inicio de operación el 1 de octubre de 2024 para alta complejidad, el 1 de febrero de 2025 para mediana y el 1 de abril de 2025 para baja. Eso no puede explicar el escalón de 2022, pero sí la duplicación de denominadores y conteos en 2025.
- *Cambio exacto:* quitar la factura electrónica de las hipótesis del escalón de 2022 (dejar "changes in contracting, tariffs or coding of procedures"). En la frase sobre 2025 escribir: "The 2025 figures coincided with the phased adoption of RIPS as a mandatory support of the electronic invoice (Resolution 2275 of 2023 and its amendments, operational from October 2024 to April 2025) and with a near doubling of denominators…". Citar la resolución como referencia normativa (después de que el autor la verifique), y retirar el marcador [AUTHOR TO CONFIRM] de la hipótesis de 2022.

**B3 [C] Discussion p2: hipótesis alternativa que falta.** El rebote de infecciones respiratorias después de la pandemia (VSR fuera de estación y mayor gravedad en 2022), junto con la normalización de la PCT como prueba "respiratoria" durante la COVID-19 en adultos, encaja mejor con un escalón mayor en los grupos respiratorios que en sepsis o meningitis (A2). Añadirla como cuarta hipótesis, sin afirmarla. Reformular "A simultaneous rise across unrelated diagnoses suggests a factor acting on testing rather than on any one disease" como "A rise in all groups suggests, at least in part, a factor acting on testing; its larger size in respiratory diagnoses suggests that respiratory-specific factors also contributed."

**B4 [C] Discussion p3. Encuentros por persona como apoyo al "single screening test".**
- *Problema:* el argumento escoge los comparadores. La bronquiolitis (1.42) es casi igual a ITU (1.48) y neumonía (1.59). En bronquiolitis, los <1 año tienen **más** encuentros por persona (1.45) que los de 1–17 años (1.37), lo contrario de lo que predice un cribado único del lactante febril. Además, 1.42 significa que una parte sustancial tuvo más de un encuentro con PCT. Y "encuentros" no equivale a pruebas.
- *Cambio exacto:* "Encounters with PCT per individual were lower in bronchiolitis or lower respiratory infection (1.42) than in meningitis (2.05) or septic arthritis (2.11), but similar to urinary tract infection (1.48) and slightly higher in infants (1.45) than in older children (1.37); this measure therefore does not distinguish a single screening test from repeated testing." Borrar "is compatible with a single screening test, as in a febrile infant".

**B5 [C] Methods "Population and diagnosis grouping" e Introduction p1. Guía de sepsis pediátrica desactualizada.**
- *Problema:* el texto cita el SSC pediátrico 2020 como "the paediatric sepsis guideline". El SSC pediátrico 2026 (Pediatr Crit Care Med 2026, PMID 41869844) ya está publicado y en PubMed. Además, "leaves the role of PCT as a research priority" y "discussed PCT only in relation to de-escalation" no se pueden verificar en el resumen de Weiss 2020, que no menciona la PCT.
- *Por qué importa:* un revisor de sepsis lo verá en el primer minuto, y la clasificación "alta plausibilidad" se apoya en parte en esa guía.
- *Cambio exacto:* leer el texto completo del SSC 2026 y citar su enunciado sobre la PCT (o su ausencia) con la sección exacta. Si no se puede verificar, retirar ambas frases y dejar: "to our knowledge, no guideline recommends routine PCT testing for these diagnoses outside the evaluation of febrile infants."

**B6 [C] Abstract Background ("have not been described in middle-income countries") e Introduction p4.**
- *Problema:* v3 retiró "first study in Latin America" porque no hubo búsqueda documentada, pero el abstract mantiene una afirmación equivalente sin matiz.
- *Cambio exacto:* "…have rarely been described outside the United States." O documentar la búsqueda (bases, fecha, términos) en un suplemento.

**B7 [L/C] Discussion p3. El argumento de "diagnosis after the test" depende del campo de diagnóstico.**
- *Problema:* en el archivo de procedimientos de RIPS, el diagnóstico del registro es el que justifica el procedimiento en la facturación. Puede ser el de la orden o el asignado al facturar. El texto da por hecho que el diagnóstico es el final ("often completed after the test").
- *Cambio exacto:* en Methods, decir qué campo se usó (diagnóstico principal del registro de procedimiento o del episodio). En Discussion, "The diagnosis attached to the procedure record may be the reason for the order or a diagnosis assigned at billing; we cannot tell which." Mantenerlo como [L].

**B8 [L] Ausencia de antibióticos y de resultados.** Bien declarada. Para que la propuesta del indicador sea útil en stewardship, la Discussion p6 debería nombrar qué validaría el indicador (por ejemplo, la proporción de PCT en bronquiolitis seguida de inicio de antibiótico, en una muestra de historias). Basta una frase.

**B9 [C] Discussion p4 (Cotter).** La cita es correcta: según PubMed, 15% en sepsis 2017–2018 y 18% en lactantes febriles. Para que el contraste sea útil al lector clínico, añadir que en el mismo estudio los lactantes febriles fueron el grupo con más PCT, un grupo que este análisis excluyó (R50). Mantener la advertencia sobre los denominadores.

**B10 [C] Abstract.** El abstract no informa que el indicador principal se cambió después de la revisión. Añadir "(defined after peer review)" tras "The primary indicator was…", o equivalente.

**B11 [C] Extensión.** La Discussion tiene 1754 palabras (Introduction 630). La mayoría de las revistas pediátricas limitan el texto principal a unas 3000–3500 palabras. Recortar la Discussion p4 (comparación con EE. UU.) y p6 (indicadores) y fundir las limitaciones 6 y 9 con el texto previo.

---

## 3. Auditoría numérica

Recalculé las cifras desde el bloque de datos embebido en `ms/code/ms3_rips_pct_analysis.py`, con código propio independiente de `ms3_sensitivity.py`, y las crucé con S1–S10 y con el texto renderizado de v3.

| # | Cifra (ubicación) | Texto v3 | Recalculado | Estado |
|---|---|---|---|---|
| 1 | Conteos analíticos (Abstract, Results) | 13 156 | 13 156 | OK |
| 2 | R50 excluidos | 3246 | 3246 | OK |
| 3 | % en 2025 | 53.2% | 53.19% | OK |
| 4 | Bronquiolitis/IRA baja, % total (Abstract) | 33.5% | 33.49% (2015–2025); **30.69% (2015–2024)** | OK numérico; **inconsistente** con "headline 2015–2024" (A10) |
| 5 | Bronquiolitis en <1 año | 53.4% | 53.39% (2015–2025); **48.39% (2015–2024)** | Igual que el #4 |
| 6 | % varones / % <1 año (cifras escritas a mano en Results) | 53.1 / 41.0 | 53.13 / 41.00 | OK (son % de conteos de celda: A8) |
| 7 | Tasa 2024 alta / intermedia / bajo (principal / <1) | 26.3 / 2.4 / 4.4–2.5 | 26.29 / 2.41 / 4.37–2.53 | OK |
| 8 | Razón 2024 (IC) | 0.17 (0.14–0.19); ~6× | 0.166; 1/0.166 = 6.0 | OK |
| 9 | Razón con numerador <1 | 0.10; ~10× | 0.096; 10.4 | OK |
| 10 | Razón agrupada 2015–21 → 2022–24; veces | 0.05 → 0.17; 3.4× | 0.0484 → 0.1665; 3.44 | OK |
| 11 | Sepsis 2024 | 69.9/1000 (7.0%) | 69.88 | OK |
| 12 | 1 de cada 38 | 38 | 1000/26.29 = 38.0 | OK |
| 13 | Encuentros/persona: bronquiolitis, artritis séptica, meningitis | 1.42 / 2.11 / 2.05 | 1.421 / 2.111 / 2.052 (ITU 1.479; neumonía 1.591) | OK; uso selectivo (B4) |
| 14 | Escalón 2021→2022 (conteos): total, <1, 1–17, R50 <1 | ×5.0 / 5.5 / 4.8 / 2.7 | S7 idéntico | OK; **en tasas**: alta ×2.72, intermedia ×5.92, bajo ×5.57 (A2) |
| 15 | Segmentado 2020 y 2022 (nivel) | 0.63 (0.32–1.24); 1.95 (1.15–3.33) | S6 idéntico | OK; el modelo **excluye** bronquiolitis (A2) |
| 16 | APC alta / intermedia / bajo 2015–24 | 42.6 / 70.1 / 73.0 | apc.csv y S5 idénticos | OK |
| 17 | Interacción 1.21 (1.05–1.40); 1.37 (2017–24) | sí | S5b idéntico | OK; interpretación (A3) |
| 18 | Especificaciones de la proporción, rango 5 | 22–35%; más conservadora 17.6% | 21.89–34.62; 17.56 | OK |
| 19 | "157 649 J21 vs 210 conteos de alta" (Discussion p1) | — | 210 es el numerador; denominador alta 2024 = 7988 | **Error de comparación** (A11) |
| 20 | Dirección del sesgo por empaquetamiento | "downwards… larger apparent gap" | por álgebra: hacia arriba, brecha menor | **Error** (A1) |

**Análisis nuevo (exploratorio, solo para el panel):** NB con tendencias por grupo y escalón 2022 por nivel, 7 grupos, 2015–2024. Nivel en alta plausibilidad 1.98 (1.28–3.05), intermedia 1.66 (1.11–2.48) y bajo valor 3.59 (2.03–6.32). Escalón común con bronquiolitis incluida: 2.09 (1.32–3.31). Peso de R50 entre los conteos <1 año: 2019 15.2%, 2020 17.7%, 2021 30.7%, 2022 17.7%, 2023 12.5%, 2024 14.8%.

**Conclusión de la auditoría:** no encontré ninguna discrepancia aritmética entre el texto y los CSV. La generación automática de cifras funciona. Los problemas son de definición e interpretación: el periodo del titular (#4, #5), una comparación de magnitudes distintas (#19), una dirección de sesgo (#20) y el uso de los conteos en vez de las tasas para describir el escalón (#14).

---

## 4. Verificación de referencias en PubMed (13 de diciembre de 2026)

| Clave | PMID / DOI | ¿Existe y coincide? | ¿Respalda lo que dice el texto? |
|---|---|---|---|
| alejandre (nueva en v2, uso modificado en v3) | 32929531 / 10.1007/s00431-020-03790-6 | Sí | **Sí.** Bronquiolitis grave en UCIP, IBI 26.8%, la PCT con mejor AUC que la PCR en todos los tiempos. La IBI incluye neumonía (15.7%), así que "invasive" es amplio, pero es la definición del propio estudio. |
| kirolos | 31541233 / 10.1093/infdis/jiz240 | Sí (con corrigendum 31917442) | **Sí.** 32 guías, "widespread agreement … avoidance of the use of unnecessary diagnostic tests". |
| borland (reformulada en v3) | 40685806 / PMC12397848 | Sí | **Sí, literal** en el texto completo: "There is no role for blood tests in managing infants presenting to hospital and hospitalised with bronchiolitis"; biomarcadores (FBC, CRP, PCT) solo en deterioro inesperado (consenso) o ingreso a UCI (débil). |
| cotter | 34964049 / 10.1542/hpeds.2021-005992 | Sí | **Sí.** 15% en sepsis (2017–2018); "odds of PCT testing increased at a significantly greater rate than that of CRP"; variabilidad entre hospitales. Ver B9. |
| dorney | 36530152 / 10.1542/hpeds.2022-006792 | Sí | **Sí.** 0.2%→1.8% (×9) y bronquiolitis/VSR 15.6% relativo al hemograma, cuarta tras sepsis, fiebre e insuficiencia respiratoria: "among the highest" es aceptable. |
| bakkum (narrowed en v3) | 39290182 / 10.1542/hpeds.2023-007631 | Sí | **Sí.** ×14 (0.2%→2.8%, 2016–2022). Sin asociación entre la proporción hospitalaria de PCT y el uso de antibióticos (ρ = 0.31, P = .06). Nota: la población es de 2–23 meses, que conviene decir. |
| mullan (uso modificado) | 38349290 / 10.1016/j.annemergmed.2024.01.007 | Sí | **Sí, en general.** "decreasing diagnostic testing related to … viral respiratory tract infections". |
| chua16 (único soporte de narrow/broad tras v3) | 27940698 / 10.1542/peds.2016-1809 | Sí | **Sí.** Narrow 9.6% frente a broad 14.0%: "may vary substantially with measure specification". |
| weiss (uso reducido en v3) | 32032273 / 10.1097/PCC.0000000000002198 | Sí | **No verificable con el resumen**, que no menciona la PCT. Además está **superada** por SSC 2026 (PMID 41869844, DOI 10.1097/PCC.0000000000003927, abr. 2026), cuyo resumen tampoco menciona la PCT. Hay que leer el texto completo (B5). |
| pantell | 34281996 / 10.1542/peds.2021-052228 | Sí; **tiene corrección publicada** (PMID 34716222, Pediatrics 2021;148(5):e2021054063) | La fecha "August 2021" es correcta (impresa; online 19 jul 2021). El resumen no menciona la PCT; que la guía la incorpora es correcto según el texto completo. Añadir la corrección a la cita. Verificar la exclusión de la bronquiolitis clínica (B1). |
| stockmann | 28158460 / 10.1093/jpids/piw091 | Sí | **Sí.** Ningún niño con PCT <0.1 ng/mL tuvo bacteria típica. |
| schuetz | 29037960 / 10.1016/S1473-3099(17)30592-3 | Sí | **Sí.** 26 ECA de adultos con IRA; mortalidad a 30 días OR 0.83 y −2.4 días de antibiótico. |

**Referencias retiradas en v3** (tchou, aaputi, harris, bradley, vandebeek): el retiro es correcto mientras no se verifiquen en texto completo. Ninguna afirmación que siga en el texto depende de ellas. Comprobé que `refs_ms3_en_v3.py` las elimina y `check_v3.py` informa 22 referencias, 0 problemas de orden y ninguna referencia nueva sin usar.

**Referencia normativa que falta:** Res. 2275 de 2023 de MinSalud (RIPS como soporte de la factura electrónica) y sus modificaciones 558 y 1884 de 2024. La 1884 fue emitida el 30 sep 2024 y, según el normograma de la Supersalud, derogada por la Res. 948 de 2026. Ver B2. El autor debe verificar el texto oficial antes de citarla.

---

## 5. Lista priorizada de cambios finales para que sea enviable

### A. Dependen del autor (bloquean el envío)
1. **Códigos CIE-10 (Tabla S1) [F].** Exportar de los dos cubos SISPRO la lista exacta de cada grupo (numerador y denominador) con fecha de consulta, y confirmar que coinciden. Prioridad: sepsis, meningitis, osteomielitis, artritis séptica (denominadores 1380–3327/año) y el grupo de IRA baja (J20–J22 frente a J21). Si no coinciden, la razón de tasas no es válida y el manuscrito no se salva con texto.
2. **Campo de diagnóstico usado** en el archivo de procedimientos (diagnóstico principal del registro o del episodio) (B7).
3. **Ética:** constancia de exención del comité de la UdeA (datos agregados públicos).
4. **COI:** declarar las relaciones con la industria de los últimos 36 meses. Según la memoria del usuario, incluye el contrato de modelación con AbbVie (mar 2024–mar 2025) y la master class sobre PCT en fiebre sin foco patrocinada por Thermo Fisher (dic 2026; Thermo Fisher fabrica ensayos de PCT). Esta última es directamente pertinente al tema y debe declararse sin matices.
5. **ORCID, correo, repositorio con DOI** (OSF/Zenodo), con `ms3_rips_pct_analysis.py`, `ms3_sensitivity.py` y `outputs/`.
6. **Figura S1:** dibujar el diagrama de flujo desde `S9_flow_counts.csv`, con la etiqueta "counts, not unique persons".
7. **Verificar en texto completo:** SSC pediátrico 2026 (enunciado sobre la PCT), exclusión de la bronquiolitis clínica en Pantell 2021 y Res. 2275/2023 con sus modificaciones.

### B. Corregibles ya (texto o análisis con los datos embebidos), por orden de prioridad
1. Invertir la dirección del sesgo por empaquetamiento (A1) y corregir `response_to_R1.md`.
2. Titular en 2015–2024 (30.7%; 48.4% en <1 año), o borrar "we base our headline figures on 2015–2024". Recalcular el rango de especificaciones y "one-fifth to one-third" (A10, A12).
3. Describir el escalón de 2022 en tasas y por nivel. Añadir el modelo con bronquiolitis y el escalón por nivel. Cambiar "across all groups at once" en Abstract, Discussion y Conclusions (A2).
4. Reescribir el "estrechamiento" como cambio de nivel (razón estable antes y después de 2022) y degradar la interacción a análisis secundario (A3).
5. Reescribir la hipótesis AAP con el dato R50 <1 y la falta de evidencia de adopción en Colombia (B1). Mover la factura electrónica a la explicación de 2025 (B2). Añadir la hipótesis del rebote respiratorio (B3) y suavizar "a factor acting on testing".
6. Corregir "157 649 J21 vs 210 counts" (A11).
7. Reescribir el argumento de los encuentros por persona (B4).
8. Quitar los IC de 2022–2024 (3 puntos) del texto y de la Tabla 4 (A4). Matizar "similar" (A5). Agregar la advertencia sobre el corte elegido por los datos (A7) y la de DW/ACF (A6).
9. Definición exacta de la unidad (celda) y de "setting" como tipo de archivo (A8, A9).
10. Sustituir Weiss 2020 por SSC 2026 si se verifica. Si no, retirar las afirmaciones sobre el contenido de la guía (B5). Añadir la corrección de Pantell.
11. Abstract: indicador principal "defined after peer review" (B10) y Background sin afirmación de ausencia en países de ingreso medio (B6).
12. Figura 1: ejes y etiquetas con el reencuadre; n o advertencia en 2015–2017; leyenda (A14). Terminología del repositorio (A15).
13. Recortar la Discussion hacia unas 1200 palabras (B11).

**Pronóstico:** si el punto A1 confirma listas de códigos idénticas y se aplican los cambios del bloque B, el manuscrito es enviable como estudio descriptivo exploratorio a una revista pediátrica de servicios de salud (por ejemplo, J Paediatr Child Health o BMC Pediatrics), con probabilidad razonable de una revisión menor. Si las listas no coinciden, el indicador principal no se sostiene y el manuscrito tendría que reducirse a una descripción de conteos sin tasas.
