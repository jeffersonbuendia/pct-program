# Revisión de tablas y figuras, MS4 BIA AAP+PCT (v7)

Archivos revisados (solo lectura): `v8/tf_v7.docx` (Tablas 1-3, Figuras 1-3), `v8/supp_v7.docx` (Tablas S1-S13, Figuras S1-S2), `manuscript_v1/MS4_BIA_PCT_v7.docx`, `outputs/bia/*.csv`, `outputs/bia/ref_Rochester/bia_Rochester_menos_alternativa.csv`, `code/ms2_model_bia.py`, `code/ms4_bia.py`, `manuscript_v1/build_figuras.py`.

Resumen: las cifras de resultados de las tablas reproducen los CSV sin errores numéricos de fondo (más de 150 valores comprobados; ver lista final). Los problemas están en: (a) un error real en las etiquetas del eje de la Figura S2d; (b) una fila mal rotulada en la Tabla S7; (c) una afirmación falsa en la nota de la Tabla S7 ("30 veces más anchos"); (d) que los conteos "Infants with / without IBI" de la Tabla 1A no reproducen las especificidades puntuales; (e) varias incoherencias de conteos entre la Tabla 1A y la Tabla S5B; (f) notas al pie con lenguaje de auditoría interna que delatan una redacción automatizada; (g) 16 marcadores pendientes.

---

## A. Hallazgos mayores

**1. Figura S2, panel d: etiquetas del eje x erróneas.**
- Ubicación: Figura S2, panel d (supp, image2.png), eje x "Expected deaths, bdd = 0".
- Problema: las marcas están en −0.050, −0.025 y 0, pero se rotulan "−0.05", "−0.03" y "0". La marca central dice −0.03 y está en −0.025.
- Evidencia: `build_figuras.py` l.103-104 usa `MaxNLocator(3)` con formato `f"{v:.2f}"`, así que −0.025 se redondea a "−0.03". Medido en píxeles: AAP+PCT pooled (−0.0375) e individual (−0.0485) dan unos 9.000 px por unidad, así que la etiqueta "−0.03" queda donde va −0.025. Además, el espaciado de las etiquetas no es uniforme (0.02 frente a 0.03).
- Gravedad: mayor (el eje es falso).
- Corrección: fijar las marcas en [−0.05, −0.04, −0.03, −0.02, −0.01, 0] o usar el formato `.3f`.

**2. Tabla S7, fila "Break-even price (threshold, not an uncertainty range)": rótulo incorrecto.**
- Ubicación: Tabla S7, penúltimo bloque de filas; valores 162,000 / 336,536 y 1,283.6 / 1,091.6.
- Problema: COP 336,536 equivale a USD 97.03 (336,536 / 3,468.37), que es el umbral del modelo de costo-utilidad frente a AAP+CRP. No es el precio de equilibrio frente a Treat-all, que es USD 383.15 (COP 1,328,920; Tabla 3B, Tabla S11).
- Evidencia: en `bia_tornado.csv` la fila se llama "[Umbral, no incertidumbre] Precio PCT hasta USD 97,03 (empate MS2)" y vale 336535.94.
- Gravedad: mayor (contradice la Tabla 3B y la Tabla S11).
- Corrección: "PCT price up to the cost-utility threshold against AAP+CRP, USD 97.03 (threshold, not an uncertainty range)".

**3. Tabla S7, nota: "about 30 times wider" es falso.**
- Ubicación: Tabla S7, nota al pie, última frase antes de las abreviaturas.
- Problema: para la especificidad de AAP+PCT, el rango del análisis univariado (0.388-0.706, ancho 0.318) es unas 14 veces el intervalo Beta (0.541-0.563, ancho 0.022). Para la sensibilidad (0.848-0.942, ancho 0.094 frente a 0.850-0.941, ancho 0.091) los anchos son prácticamente iguales.
- Gravedad: mayor (afirmación cuantitativa errónea).
- Corrección: "the specificity range is about 14 times wider than the 95% interval implied by the Beta distribution (0.541-0.563); the sensitivity range is similar to it (0.850-0.941)".

**4. Tabla 1A, columna "Infants with / without IBI (n)": los conteos no reproducen las especificidades puntuales.**
- Ubicación: Tabla 1A, filas AAP+PCT, AAP+CRP, Step-by-Step y PECARN.
- Problema: el lector va a dividir. Con los conteos del modelo (`ms2_model_bia.py`, `ACC_POOLED`) salen especificidades crudas distintas de las puntuales:

  | Estrategia | VN/FP | Especificidad cruda | Especificidad puntual |
  |---|---|---|---|
  | AAP+PCT | 4,929/3,243 | 0.603 | 0.552 |
  | AAP+CRP | 3,605/5,475 | 0.397 | 0.436 (0.4355 en el código) |
  | Step-by-Step | 1,461/1,310 | 0.527 | 0.543 |

  Los valores puntuales vienen del metaanálisis (33) o del modelo de costo-utilidad (22), y n solo fija el tamaño de muestra de la Beta. La nota lo insinúa, pero no dice que los puntos no son proporciones crudas.
- Gravedad: mayor (un revisor lo detectará como incoherencia).
- Corrección: añadir a la nota: "Point estimates are the meta-analytic estimates of ref. 33 and are not the crude proportions of the counts shown; the counts set only the sample size of the Beta distributions." Si es posible, dar también la especificidad cruda.

**5. La misma cohorte de Montreal aparece como 38/38 en el conjunto combinado y como 77/78 en el de cohortes individuales.**
- Ubicación: Tabla 1A (AAP+CRP, 156 / 9,080) frente a la columna de conjuntos alternativos (77/78) y la Tabla S5A.
- Evidencia: el conjunto combinado del código es (VP, FN) = (151, 5). Si se resta REVISE II (113, 5), queda (38, 0), es decir, la cifra publicada de Montreal, 38/38. Las especificidades cuadran: 3,605 − 2,616 = 989 y 5,475 − 4,515 = 960, lo que da 989/1,949. El mismo modelo usa, por tanto, 38/38 en el conjunto combinado y 77/78 en el individual, lo que refuerza que 77/78 es un error de codificación y no un dato de otra cohorte.
- Gravedad: mayor (afecta la interpretación de la Tabla S12, de la Figura S2 y de la Discusión).
- Corrección: decirlo en la nota de la Tabla S5A ("the pooled set uses 38/38 for the Montreal cohort") y considerar adoptar 38/38 como valor base del conjunto individual.

**6. Conteos de cohortes en la Tabla S5B incoherentes con la Tabla 1A.**
- Ubicación: Tabla S5B frente a la Tabla 1A.
- PECARN: el conjunto combinado tiene 73 IBI, pero la Tabla S5B atribuye 76 IBI a Velasco, 38 a Montreal y 27 a Aronson (análisis de la regla). Ni siquiera Velasco restringido a 29-60 días (27) más Montreal (38) más Aronson (27) = 92 cabe en 73. Al autor.
- Step-by-Step: el conjunto tiene 85 / 2,771. 85 = 76 + 9 IBI cuadra, pero los lactantes sin IBI de Velasco (2,411 − 76 = 2,335) más los de Eraslan (381 − 9 = 372, o 282 si solo cuentan los 291 con PCT) suman 2,707 o 2,617, no 2,771.
- Velasco: en la Tabla 1A figura como "8-60 d" para AAP+PCT y, en la Tabla S5B, como "8-90 days (29-60 days analyzed)". Además, 76/2,411 = 3.15%, no "3.0%".
- Gravedad: mayor (trazabilidad de los insumos de exactitud).
- Corrección: verificar con el autor. Corregir 3.0% por 3.2%. Unificar el rango etario de Velasco por uso (8-60 d para AAP+PCT, 29-60 d para la prevalencia).

**7. Notas al pie con lenguaje de auditoría interna (señal de redacción automatizada).**
- Ubicación y frases:
  - Tabla S5A: "counts as coded in the cost-utility model (22); not re-verified"; "hard-coded in the cost-utility code and kept as the base value of this set pending a decision of the author"; "to the data notes of this project".
  - Tabla S5B: "from the full texts read during verification"; "were not stored in the project files and are marked for the author"; "erratum PMID 40562411 not read".
  - Tabla 3A: "recomputed from the stored draws of the probabilistic analysis".
  - Tabla S7: "computed with the model function without modifying it".
  - Tabla S10A: "checked against the model output".
  - Tabla S12: "computed with the model function".
  - Tabla S2, ítem 10: "convention to be confirmed against the ISPOR report".
- Problema: es lenguaje de bitácora de proyecto, no de una revista. Delata el proceso de producción y una redacción automatizada.
- Gravedad: mayor para el envío.
- Corrección: borrar estas frases o reformularlas en lenguaje de métodos. Por ejemplo: "Per-cohort 2x2 counts were not available" o "The source of this value could not be identified".

**8. Nota de la Tabla 3A contradictoria.**
- Ubicación: Tabla 3A, nota, tercera frase.
- Problema: la frase dice que "Ratios per death, their inverse and the life-year ratio are computed only in draws in which Treat-all has fewer expected deaths", y a continuación que "the inverse ... uses all 3,000 draws".
- Evidencia: el CSV da para Rochester un IC inferior de la inversa de 0.039; la tabla dice 0.038. La diferencia confirma que se recalculó con todos los sorteos.
- Gravedad: mayor (método ambiguo).
- Corrección: "Ratios per death and the life-year ratio are computed in the draws in which Treat-all has fewer expected deaths (99.9%); the inverse uses all 3,000 draws."

**9. Declaraciones de la Tabla S2 frente al manuscrito.**
- Ítem 28 (conflicts of interest): la tabla dice "[AUTHOR TO CONFIRM]", mientras que el manuscrito declara "The author declares no conflicts of interest".
- Dato de la memoria del usuario, no de estos archivos: el autor dio en diciembre de 2026 una clase magistral sobre procalcitonina patrocinada por Thermo Fisher, fabricante de ensayos de PCT, y fue contratista de AbbVie entre 2024 y 2025. Conviene que el autor decida si declara al menos lo primero, porque el artículo evalúa la PCT.
- Además, la sección "Use of artificial intelligence." del manuscrito está vacía.
- Gravedad: mayor (integridad editorial).
- Corrección: completar ambas declaraciones de forma coherente entre la Tabla S2 y el manuscrito.

## B. Hallazgos menores

**10. Unidad de los falsos negativos ambigua.**
- Ubicación: encabezado de la Tabla 2, de la Tabla 3B y eje del panel b de la Figura 1 ("per 1,000 febrile infants without a source").
- Problema: las cifras están acumuladas sobre 3 cohortes de 1,000, es decir, sobre 3,000 lactantes. Las tablas S6-S9 dicen "per 1,000 ... per annual cohort".
- Corrección: unificar como "per annual cohort of 1,000 febrile infants, cumulated over 3 years".

**11. Tabla 3A, columna "Cost avoided per additional false negative".**
- Problema: el valor es determinista (1,283.6 / 2.6125 = 491.3, igual que en el CSV), con IC del PSA. Las demás columnas son medianas y la cabecera no lo aclara.
- Corrección: "deterministic [95% PSA interval]".

**12. Orden de las columnas de muertes distinto entre tablas.**
- La Tabla 2 pone mediana y luego determinista. Las tablas 3B, S6, S9 y S12 ponen determinista y luego mediana.
- Corrección: unificar (preferible primero la mediana, que es la cifra principal).

**13. Encabezado agrupador "Treat-all minus alternative" mal colocado.**
- Ubicación: tablas S7, S8, S9, S11, S12 y S13.
- Problema: el agrupador abarca columnas que no son diferencias (Low/High value, Year, Adoption, Alternative, PCT price, Population scenario, Eligible infants).
- Corrección: iniciar el agrupador en la primera columna de resultados.

**14. Tabla S7, nota.**
- Dice "Length of stay with bacteremia or meningitis has no effect (marked)", pero no hay ninguna marca en la tabla.
- Tiene decimales inconsistentes: "0.750 / 1.25".
- Corrección: quitar "(marked)" o añadir la marca; escribir 0.75 / 1.25.

**15. Rangos univariados no documentados en la Tabla S4.**
- Los rangos de la Tabla S7 para estancia de falso positivo (2-6 d), letalidad (0.035-0.14), meningitis entre IBI (0.15-0.25) y secuelas (0.05-0.20) no aparecen en la Tabla S4.
- El ítem 22 de la Tabla S2 dice que la Tabla S4 contiene los "one-way ranges".
- Corrección: añadir una columna "One-way range" a la Tabla S4.

**16. Tabla S3B, episodio de falso positivo.**
- La etiqueta omite la tarifa de evaluación clínica (COP 67,700), que sí está en el total. Comprobado: 67,700 + 292,800 + 4 × 475,100 + 180,000 + 37,900 + 77,000 = 2,555,800.
- Corrección: añadir "clinical evaluation" a la etiqueta.

**17. "Pooled" para Rochester.**
- Las tablas 1A y S5A rotulan Rochester como "pooled" o "Same as pooled", aunque es una cohorte única.
- Corrección: "single cohort (base case)".

**18. Tabla S5A, filas del conjunto combinado.**
- Muestran "0.905 (pooled)" sin conteos, aunque la cabecera pide "true positives / infants with IBI".
- Corrección: dar los conteos de la Tabla 1A o cambiar la cabecera.

**19. Tabla 1A, intervalo de Wilson de la especificidad de AAP+CRP.**
- Con 0.436 sale 0.426-0.446; la tabla dice 0.425-0.446. Proviene del valor sin redondear 0.4355.
- Corrección: aceptable; opcionalmente mostrar 0.4355 o explicarlo en nota.

**20. Abreviaturas redundantes o sobrantes.**
- La Tabla 1 repite la lista de abreviaturas en el título y en la nota de 1A.
- La nota de 1B define PSA, que no se usa en 1B, y "refs. 1 and 2" debería ser "(1,2)".
- Corrección: dejar una sola lista por tabla y usar el estilo Vancouver entre paréntesis.

**21. Boilerplate repetido.**
- El párrafo de convención de signos ("Differences are Treat-all minus alternative. Positive cost ... Negative ...") se repite literalmente en 9 notas.
- Corrección: dejarlo en la Tabla 2 y en las demás escribir "Sign convention as in Table 2".

**22. Uso inconsistente de mayúsculas.**
- "Treat-all" en tablas y notas frente a "treat-all" en las leyendas de figuras y el texto.
- Corrección: unificar.

**23. Figura 2a: línea de Rochester invisible.**
- La línea de Rochester (naranja) queda oculta bajo Step-by-Step (213.4 frente a 213.8 … 639.3 frente a 640.9). El lector ve cuatro líneas y cinco leyendas.
- El eje y rotula "0.0" en COP millones.
- Corrección: desplazar los marcadores, añadir etiquetas directas o una nota "Rochester overlaps Step-by-Step"; formatear el cero como "0".

**24. Figura 3.**
- Las marcas del eje x del panel a no llevan separador de miles ("1000", "1250"), mientras que las etiquetas de las barras sí lo llevan ("1,057").
- Métodos dice que USD 97.03 "is displayed as a threshold", pero en el panel b el punto de USD 97 no está identificado.
- Corrección: usar el formato `{:,}` y anotar "USD 97.03, cost-utility threshold vs AAP+CRP".

**25. Figura 1.**
- Los paneles tienen títulos internos coloquiales ("Cost the payer does not spend") y hay texto explicativo dentro de la imagen que duplica la leyenda. Muchas revistas lo piden fuera de la figura.
- En el panel d, las etiquetas del eje y quedan entre la fila del círculo y la del cuadrado, una lectura aceptable pero mejorable.
- Corrección: retirar el pie interno y los subtítulos, o dejarlos breves.

**26. Figura S1.**
- (a) El texto "(1,000 per annual cohort)" se sale del recuadro izquierdo, y "Strategy: … PECARN," y "Low risk (false negative)" tocan el borde.
- (b) La rama del falso negativo no se divide en bacteriemia/meningitis.
- (c) "Death → Background mortality" es lógicamente extraño, porque la muerte es absorbente y la mortalidad de fondo aplica a todos los estados.
- (d) "equal thirds", "half-cycle correction" y "Gompertz-Makeham" no aparecen en la Tabla S4 (el código usa `seq_split = 1/3`).
- Corrección: ampliar los recuadros, redibujar la rama del falso negativo y añadir esos supuestos a la Tabla S4.

**27. Citas de tablas en el texto.**
- (a) Resultados, "Expected deaths": "0.03 (95% interval 0.003 to 0.11) ... (Table 3)". El intervalo solo está en la Tabla S12. Debe citarse la Tabla S12.
- (b) Resultados, "Main result": las cifras de adopción plena con intervalos (2.4 [1.2-4.0]; 0.12 [0.02-0.32]) están solo en la Tabla S9, que no se cita ahí.
- (c) Los años de vida "10.0 (2.6 at 5%)" no están en ninguna tabla (0.131 × 76.6 y 0.131 × 19.48). Conviene añadirlos a la Tabla 3A o a una nota.

**28. Doble redondeo en el texto.**
- AAP+CRP tiene −1.045 falsos negativos (CSV). El texto dice "1.1" en dos sitios (Differences among alternatives; Accuracy set). Redondeado directamente sería 1.0.
- Corrección: usar 1.0 o 1.05.

**29. Discusión, segundo párrafo.**
- Dice que "The AAP+CRP inputs come from a cohort in which the CRP-based thresholds missed no IBI among 38". Los insumos combinados mezclan Montreal (38/38) con REVISE II (113/118, 5 omitidas).
- Corrección: "The pooled AAP+CRP inputs combine a cohort with no missed IBI among 38 (9) with the CRP pathway of REVISE II (40)".

**30. Ítem 15 de la Tabla S2.**
- Ubica la moneda y la conversión en "Methods: Costs and model inputs", pero están en "Perspective, setting, horizon and currency".

**31. Tabla S11.**
- La fila USD 97.0 no tiene "Remark". Añadir "Cost-utility threshold vs AAP+CRP".

**32. "We report cost together with three clinical outcomes in every table and figure" (Métodos, Outcomes) es falso.**
- La Figura 2, la Figura 3, la Tabla S10 y la Tabla S11 no muestran las tres.
- Corrección: "in every main results table".

**33. Metadatos del manuscrito.**
- `MS4_BIA_PCT_v7.docx` tiene creator "python-docx", description "generated by python-docx" y fecha de 2013.
- Los docx de tablas/figuras y del suplemento están limpios (creator "jefferson buendia").
- Los PNG llevan "Software: Matplotlib", lo que es neutro.
- Corrección: limpiar `core.xml` del manuscrito.

**34. El suplemento no tiene título ni autor en la primera página.**
- Corrección: añadir el título del artículo y el autor (requisito habitual).

## C. Numeración y orden de citación

- Principales, por orden de primera cita en el texto: Tabla 1 (Métodos, Strategies) → Tabla 2 y Figura 1 (Main result) → Figura 2 → Tabla 3 → Figura 3. **Correcto.**
- Suplementarias, por orden de primera cita: S1 (Introducción) → S2, Figura S1, S3, S4 (Design) → S5 → S6 → S7 → S8 → S9 → S10 → S11 → S12, Figura S2 → S13. **Correcto**, y los números de las tablas son consecutivos.
- La ubicación física de las tablas y figuras en el manuscrito sigue el orden de cita. **Correcto.**

## D. Marcadores pendientes

- Tablas y figuras (tf_v7): "[AUTHOR TO COMPLETE: meta-analysis intervals]" (nota de la Tabla 1A). "ASSUMPTION" en la Tabla 1B (población nacional) es un rótulo legítimo; conviene escribirlo en minúsculas ("Assumption") por estilo.
- Suplemento (supp_v7), 15 marcadores:
  - S2 ítem 4: protocol availability.
  - S2 ítem 14: SOAT codes.
  - S2 ítem 28: AUTHOR TO CONFIRM.
  - S3A: SOAT codes.
  - S4: DANE citation.
  - S5A: 77/78.
  - S5B: Velasco counts; Eraslan counts; Burstein 2026 n e IBI (2 celdas); Aronson; Orfanos n e IBI (2 celdas); Montreal en PECARN; erratum de REVISE II.
  - S7: fuente de los rangos de Se/Sp.
  - S13: DANE birth series.
  - "ASSUMPTION" en la nota de la Tabla S13 es un rótulo legítimo.
- Manuscrito: 25 marcadores en total, incluidos los de arriba.

## E. Cifras verificadas contra los CSV o por recálculo

**Tabla 2 (contra `bia_TratarATodos_menos_alternativa.csv`, media, 3 años, original).**
Las 5 alternativas × 4 columnas, con IC, coinciden:
- Rochester: 1,173.4 [592.9; 2,020.9]; −5.06 [−8.49; −2.72]; 482.3 [459.2; 505.9]; −0.258 [−0.663; −0.047]; −0.0727.
- Step-by-Step: 1,175.6 [467.5; 2,217.9]; −2.28 [−4.40; −0.87]; 584.7; −0.109 [−0.324; −0.018]; −0.0328.
- PECARN: 1,144.7; −1.51; 536.7; −0.069 [−0.240; −0.009]; −0.0217.
- AAP+CRP: 1,070.3 [507.4; 1,901.3]; −1.05; 468.1; −0.049 [−0.161; −0.008]; −0.0150.
- AAP+PCT: 1,283.6 [562.9; 2,318.5]; −2.61 [−4.40; −1.31]; 594.6 [582.1; 606.9]; −0.131 [−0.349; −0.023]; −0.0375.
- Treat-all 9,081.1 ✓.

**Tabla 3A (mismo CSV).**
- Por falso negativo: 231.9 [96.2; 538.7]; 515.0 [166.5; 1,584.8]; 756.8 [235.7; 3,541.5]; 1,024.2 [361.9; 3,587.5]; 491.3 [196.3; 1,254.4] ✓.
- Mediana por muerte: 4,494.7 [1,413.8; 25,871.6]; 10,271.1; 16,235.8; 21,194.7; 9,414.6 [2,799.8; 57,861.4] ✓.
- Inversa: 0.222 [0.038*; 0.707]; 0.097; 0.062; 0.047; 0.106 [0.017; 0.357] ✓. (*El CSV da 0.039; ver hallazgo 8.)
- Por año de vida: 9,414.6 / 76.6 = 122.9 ✓, 58.7 ✓, 134.1 ✓, 212.0 ✓, 276.7 ✓; IC 36.6 / 755.4 ✓.
- Determinista 446.5 ✓.

**Tabla 3B.**
- Lenta 700.2 / −1.42 / 324.3 / −0.0205 / −0.071; rápida 1,983.7 / −4.04 / 919.0 / −0.0580 / −0.202; plena 1,167.2 / −2.38 / 540.6; 1 año 233.4; 5 años 2,625.0 / −5.34 / 1,216.3 / −0.268 ✓.
- REVISE II 1,502.1 / −2.10 / 682.0; individuales 1,056.9 / −3.38 / 504.4 / −0.0485 ✓ (más recálculo algebraico de FN y hospitalizaciones).
- Recalibrada 1,283.5 / −0.0212 / −0.033 (−0.03349) ✓.
- Precio ±40%: 1,354.9 / 1,212.3 ✓.
- Equilibrio USD 383.15, COP 1,328,920 ✓ (`bia_precio_pct_barrido.csv`).

**Tabla 1A.**
- Los 10 intervalos de Wilson recalculados ✓ (diferencia de 0.001 en el límite inferior de la especificidad de AAP+CRP, hallazgo 19).
- Cocientes de los conjuntos alternativos ✓: 97/105 = 0.924; 4,225/6,665 = 0.634; 113/118 = 0.958; 2,616/7,131 = 0.367; 50/57 = 0.877; 704/1,507 = 0.467; 77/78 = 0.987; 989/1,949 = 0.507.
- n coinciden con `ACC_POOLED` ✓.

**Tabla 1B.**
- 453,901 × tasa × fracción = 1,825 / 4,019 / 6,790 ✓.
- 27/1,082 = 2.5% ✓.
- 162,000 / 3,468.37 = 46.7 ✓.
- ±40% = 97,200 / 226,800 ✓.

**Tabla S3.**
- USD de los 21 costos unitarios: comprobados 25.98, 110.57, 654.26, 84.42, 46.71, 4.32, 79.98 ✓.
- Episodios recalculados desde los costos SOAT y las fórmulas del código ✓: falso positivo 2,555,800; bacteriemia 4,426,700; secuelas graves 13,661,800 (sin el componente no médico); reconsulta 437,400; ingreso extra 950,200.
- USD 4,463.42 y 3,938.97 ✓.

**Tabla S4.**
- Beta(27, 1055) = 0.025 ✓; Beta(71, 279) = 0.2029 ✓; Beta(8, 105) = 0.0708 ✓; Beta(34.3, 272.3) = 0.112 ✓; Beta(0.82, 163.5) = 0.005 ✓.

**Tabla S5A.**
- Conteos y cocientes ✓.
- 38/39 = 0.974 ✓.

**Tabla S6 (contra `ref_Rochester/bia_Rochester_menos_alternativa.csv`).**
- Las 25 celdas con IC ✓: p. ej., AAP+PCT 110.2 [−54.5; 343.7], 2.45 [0.09; 5.61], 112.3 [86.4; 137.5], 0.0352, 0.114 [0.002; 0.412]; AAP+CRP −103.1 [−180.3; −40.7].
- P(costo menor) = 0.874, igual al "0.87" del texto ✓.

**Tabla S7.**
- Recalculadas algebraicamente y cotejadas con `bia_tornado.csv`:
  - Especificidad: 848.0 / 1,692.7 y 418.7 / 759.8.
  - Sensibilidad: −4.18 / −1.60 y 596.2 / 593.6.
  - Prevalencia: −1.57 / −4.18 y 599.7 / 587.1.
  - Estancia: 667.8 / 1,899.4.
  - Cama: 1,057.1 / 1,510.2.
  - Muertes por RR (0 / −0.1126), por letalidad (−0.0186 / −0.0742) y por meningitis entre IBI (−0.0277 / −0.0462).
  - bdd: −0.0479 / −0.1417 / −0.2458.
  - "74%" (0.1041 / 0.1417) ✓.

**Tabla S8 (contra `bia_impacto_anual_TratarATodos_menos_alternativa.csv`).**
- Rochester 213.4 / 426.8 / 533.2 ✓.
- Las sumas 2027-2029 reproducen la Tabla 2 en las 5 alternativas; AAP+PCT 2027-2031 suma 2,625.0 ✓.
- Hospitalizaciones de AAP+PCT: suma de 5 años 1,216.2 frente a 1,216.3 (redondeo) ✓.

**Tabla S9.**
- 50 filas contra el CSV. Revisadas todas las de Rochester, Step-by-Step, PECARN y AAP+PCT, y las de AAP+CRP lenta y media ✓.
- Linealidad de FN y hospitalizaciones con la suma de adopción comprobada en AAP+PCT ✓.

**Tabla S10.**
- Sumas por fila de A ✓ (Rochester 1,974.2 y PECARN 1,999.0 frente a 1,974.3 y 1,998.9 por redondeo).
- Fila de diferencia ✓.
- Porcentajes de días-cama ✓.
- Primera consulta 360.4 = 90,100 + 37,900 + 108,300 + 124,100 ✓.
- B y C: restas ✓ y totales contra `costo_cop_TratarATodos` / `escenario_con_alternativa` del CSV (9,081.1; 7,907.7; 7,905.5; 7,936.4; 8,010.8; 7,797.5) ✓.

**Tabla S11 (contra `bia_precio_pct_barrido.csv`).**
- 1,355.0; 1,283.6; 1,232.9; 1,156.6; 1,091.6; 1,004.0 ✓.
- Diferencia de 0.03 M con el caso base ✓.

**Tabla S12.**
- REVISE II AAP+CRP 887.8 / −1.17 / 394.6 ✓.
- Individuales AAP+CRP: 1,262.6 / −0.35 / 544.6 / −0.0051 ✓.
- 38/38: 0.00 / 544.2; 38/39: −0.71 / 544.9 (recálculo) ✓.
- Recalibradas, CSV: Rochester 1,173.3 [592.9; 2,020.7], −0.065 [−0.216; −0.007] ✓; AAP+PCT 1,283.5 [562.8; 2,318.6], −0.033 [−0.111; −0.003] ✓; Step-by-Step −0.028 ✓; PECARN −0.017 ✓; AAP+CRP −0.012 ✓.

**Tabla S13 (contra `bia_nacional_TratarATodos_menos_alternativa_SUPUESTO.csv` y por escalado).**
- Rochester bajo 2,141 / −9.2 / 880 / −0.13 ✓; Rochester base 4,716 ✓.
- AAP+PCT 2,342 / 5,159 / 8,716; −10.5; 2,390; 0.53 ✓.

**Figuras.**
- Figura 1: las posiciones de los paneles a-d coinciden con la Tabla 2 y las medianas recalibradas de la Tabla S12 (Rochester −0.258 / −0.065 / −0.073) ✓.
- Figura 2: valores de la Tabla S8 ✓.
- Figura 3a: rangos 668-1,899; 848-1,693; 1,057-1,510; 1,212-1,355; 1,258-1,300; 1,281-1,285; 1,283-1,284 ✓.
- Figura 3b: puntos 28-120 y equilibrio 383 ✓.
- Figura S2: puntos coherentes con las tablas S12 y 3B ✓, salvo las etiquetas del eje del panel d (hallazgo 1).

**Texto frente a tablas.**
- Correcto: resumen, USD 370,000 (1,283.6 M / 3,468.37), 88% (1,020.5 / 1,165.9), 9.5% × 25 = 2.4, 0.87, 0.2 / 0.5 / 0.9 nacional, 0.04 / 0.05 / 0.14 / 0.25 por bdd ✓.
- Discrepancias: 1.1 (hallazgo 28) y la cita de la Tabla 3 por la S12 (hallazgo 27).
