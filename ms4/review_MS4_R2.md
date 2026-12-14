# Revisión editorial MS4, ronda 2 (editor internacional simulado)

Manuscrito: ms4/manuscript_v1/MS4_BIA_PCT_v3.docx, con la respuesta handoffs/MS4_A3.md.
Fecha: 14/12/2026.
Método de revisión:
- texto leído con pandoc;
- docx renderizado a PDF con LibreOffice (43 páginas) y revisión visual de las páginas 7, 13, 29, 30, 37 y 41-43;
- PNG de las figuras S1 y S2 revisadas;
- recálculo con un motor propio, escrito desde cero sin importar el código del repositorio;
- PubMed para Velasco 2024 y para el origen de 77/78.

## Decisión: REVISIÓN MENOR (aceptable tras correcciones cerradas; no requiere otra ronda completa)

## Resumen (5 líneas)
1. La v3 atiende de verdad los 8 comentarios mayores. 5 quedan resueltos (M2, M4, M6, M7 y, como limitación declarada, M3). M1, M5 y M8 quedan parciales, pero lo pendiente es acotado y reparable sin tocar el modelo.
2. Recalculé 104 cifras con un motor independiente: unitarios, episodios, secuelas, categorías, prevalencia 1,5 %, años de vida con mediana, Tabla 1A, población nacional y medianas. No hay ninguna discrepancia.
3. Quedan dos incoherencias que sí obligan a corregir:
   - El texto afirma que bdd "no pudo añadirse al análisis univariado sin re-ejecutar el modelo". La Tabla S7 ya calcula las muertes con la ecuación cerrada, y añadir bdd es un término más.
   - La Se 77/78 no rastreable puede sustituirse por el dato publicado (38/38), y el resultado no cambia.
4. Forma: hay una página en blanco (p. 42 del PDF), la Figura S2 tiene letra de unos 5 pt a ancho de página y quedan 41 marcadores [AUTHOR TO ...].
5. Publicable como BIA con limitaciones declaradas en una revista regional o de servicios de salud: Value in Health Regional Issues como primera opción, Cost Effectiveness and Resource Allocation o BMC Health Services Research como alternativas. No es competitivo para Value in Health ni para PharmacoEconomics.

## Estado de los comentarios mayores

| # | Estado | Evidencia en la v3 |
|---|---|---|
| M1 bdd | **Parcial** | Resuelto en lo declarativo: Tabla 1B ("bdd ... uniform 0 to 0.10 ... main driver ... not varied in the one-way analysis"), Methods ("Uncertainty and scenarios"), Abstract ("or 0.03 with recalibrated mortality; the death estimate rests on an assumed death rate"), Results ("Expected deaths"), Discusión párrafo 1 (Pruitt 0/184 frente a 5 % supuesto) y Tabla S4. **Falta**: bdd sigue fuera del análisis univariado. La justificación ("could not be added without re-running the model", Methods y nota de S7) es incoherente: la propia nota de S7 dice que las muertes se derivan de la ecuación FN × pm × mt × (RR − 1), y bdd solo añade FN × (1 − pm) × bdd, sin efecto sobre el costo. Mi cálculo para AAP+PCT a 3 años: bdd 0 → 0,0375; 0,005 → 0,0479; 0,02 → 0,0792; 0,05 → 0,1417; 0,10 → 0,2458 (AAP+CRP 0,0150 / 0,0192 / 0,0317 / 0,0567 / 0,0983; Rochester 0,0727 / 0,0929 / 0,1534 / 0,2744 / 0,4760). Con la media de 0,05, bdd explica el 73,5 % de las muertes. |
| M2 sets | **Resuelto** | "Diagnostic-accuracy sets (sensitivity and specificity)" en Tabla 1A y 1B, Methods, Results ("Accuracy set and the two AAP pathways": "the difference in missed IBI arises from sensitivity"), Abstract ("because of its higher sensitivity"), Discusión párrafo 2, Conclusions, Tablas 3B, S5 y S12, y Figura S2 (etiquetas "(Se, Sp)"). Los pares Se/Sp de cada set están en la Tabla 1A y en la S5A, y los recalculé exactos. |
| M3 heterogeneidad | **Resuelto como limitación declarada** | Los IC de Wilson ahora se centran en el punto combinado, y los recalculé exactos en los 5 × 2 casos. La nota de la Tabla 1A declara que no reflejan heterogeneidad. Methods ("0.541 to 0.563 against 0.388 to 0.706"), la nota de la S7 ("about 30 times wider") y las limitaciones lo reconocen. "the ordering of consequences is clearer" se moderó. Sigue sin documentarse la fuente del rango del análisis univariado ([AUTHOR TO COMPLETE]). |
| M4 reproducibilidad | **Resuelto** | Tabla S3A (21 unitarios), S3B (episodios y secuelas), S3C (costo de por vida), S4 (distribuciones con fuente o "assumption"), S10A-C (categorías y totales por escenario) y Figura S1 (árbol + Markov). CHEERS 14, 16, 17 y 22 corregidos. Faltan los códigos SOAT ([AUTHOR TO COMPLETE]); son aceptables como pendiente del autor. |
| M5 prevalencia | **Parcial aceptable** | Fuente declarada: Velasco (35), 27/1.082 de 29-60 d = 2,495 %. La brecha frente a las refs. 1 y 2 se explica en Methods y en las limitaciones, y la sensibilidad al 1,5 % aparece en el texto (FN 1,57; COP 1.300,4 M; recalculado). El resumen en PubMed (doi:10.1542/peds.2023-064342) informa 76/2.411 (3,0 %) en ≤90 días, pero no el 27/1.082 de 29-60 días, y no hay texto completo en PMC. El autor debe confirmarlo en el artículo. |
| M6 ref. 21 | **Resuelto** | "a study of community-acquired neonatal infection in Cundinamarca identified ..." (Introducción párrafo 2). No queda ninguna frase "the author has reported". |
| M7 años de vida | **Resuelto** | Results: "median of 10.0 life-years ... (2.6 at 5%) ... deterministic lower bound of 2.9 (0.7)". Tabla 3A con la razón mediana por año de vida, Tabla S13 con medianas escaladas, todo recalculado exacto. |
| M8 fuentes de exactitud | **Parcial** | Declarados con honestidad: PECARN incluye una cohorte de 61-90 d y la contribución de Burstein 2025 está por explicar; AAP+CRP combina ANC 5.200 y 4.000; 77/78 "could not be traced" (nota de la Tabla 1A, S5A, Results, Discusión párrafo 2, limitaciones); S5B por cohorte con los conteos que faltan marcados. **Falta**: la Se 77/78 puede reemplazarse por el dato publicado de Montreal (38/38) con impacto nulo. Mi cálculo con Sp 989/1.949 fija y 3 años de adopción media: 77/78 → COP 1.262,6 M, −0,353 FN, 544,6 ingresos; 38/38 → COP 1.263,2 M, 0,0 FN, 544,2; 38/39 (con corrección de continuidad) → COP 1.262,0 M, −0,705 FN. La conclusión ("AAP+CRP reduce más el gasto y pierde menos IBI con cohortes individuales") se mantiene o se refuerza con el dato publicado. Mantener en el escenario un número no rastreable, cuando existe el publicado, no se sostiene ante un revisor. El análisis de PECARN sin la cohorte de 61-90 días sigue sin hacerse por falta de conteos: queda aceptado como limitación. |

## Origen de la Se/Sp 77/78 de AAP+CRP (cohortes individuales)
- **Rastreo en código y archivos:** aparece por primera vez en el código de MS2 (/home/claude/ms/code/ms2_cua_analysis.py, línea 230, y su copia en ms/en/final, línea 215) como `'AAP con PCR': (77 / 78, 989 / 1949)`. No tiene comentario ni fuente. No aparece en ms4/data_raw, ni en los JSON y borradores de MS2, ni en los informes previos.
- **Rastreo en PubMed:**
  - La Sp 989/1.949 = 50,7 % coincide con Burstein 2025 (38 IBI de 1.987, Sp 50,7 %, Se 100 %; doi:10.1542/peds.2024-068200). La Se 77/78 no coincide con ese artículo.
  - Existen dos publicaciones de Montreal sin resumen en PubMed que podrían ser el origen; no las verifiqué: Burstein, Alathari y Papenburg, "Guideline-Based Risk Stratification for Febrile Young Infants Without Procalcitonin Measurement", Pediatrics 2022 (PMID 35578916; doi:10.1542/peds.2021-056028), y Marom et al., "Procalcitonin and Other Inflammatory Markers in Febrile Infants Aged 60 Days or Younger", Pediatrics 2025 (PMID 40081451; doi:10.1542/peds.2024-069507).
  - Hipótesis plausible: 77/78 combina la Se de una cohorte de Montreal distinta (o más amplia) con la Sp de Burstein 2025.
- **Honestidad del texto:** el manuscrito trata el dato con honestidad. Lo declara no rastreable en 5 lugares y no lo oculta. Aun así, la solución correcta es la corrección obligatoria 2: usar 38/38, o una fuente verificada de 77/78.

## Estado de los 17 comentarios menores

| # | Estado | Evidencia |
|---|---|---|
| 1 | Resuelto | Abstract: "would reduce spending by", "AAP+CRP reduced spending more"; escenario Rochester incluido ("fell to COP 110.2 million (interval −54.5 to 343.7)"). |
| 2 | Resuelto | "would reduce ... while missing". |
| 3 | Resuelto | Tratar a todos con punción lumbar en la Tabla 1A; costo de por vida movido a la S3C; estancia base de bacteriemia de 7 días en la Tabla 1B y en Methods. |
| 4 | Resuelto | La S7 tiene columna de muertes (verificada: RR 1 → 0; RR 4 → −0,1126; letalidad 0,035 → −0,0186; pmen 0,15 → −0,0277; prevalencia 1,5 % → −0,0225). Se retiró la frase "exactly zero". |
| 5 | Resuelto / pendiente del autor | CHEERS 18 = "Not assessed"; ítem 1 con el comparador en el Abstract; ítem 10 sigue pendiente (texto completo de ISPOR). |
| 6 | Resuelto | Limitaciones: SOAT frente a contratos de las EPS, UPC y ±25 % ([AUTHOR TO COMPLETE: source]). |
| 7 | Resuelto | "Direct comparison ... is not possible ... and cost evaluations disagree". |
| 8 | Resuelto | Sin la tríada; "Whether the pathway should be adopted also depends on the follow-up ... which this model does not evaluate". |
| 9 | Resuelto | "not a saving" una vez y "structural" una vez. |
| 10 | Parcial | "Cost reduction per consequence" y "Population extrapolation" abren con el hallazgo; "Scenario with Rochester as reference" sigue abriendo con un condicional. |
| 11 | Resuelto | No quedan britanismos en el texto. |
| 12 | Parcial | CAD indicado con [AUTHOR TO COMPLETE: confirm currency]: el resumen no da la moneda, aunque el estudio es de Montreal. |
| 13 | Resuelto / pendiente del autor | Nota de la S13: "Colombian births have been declining [AUTHOR TO COMPLETE: DANE birth series]". Además, ms4/data_raw/H1_notas.md registra un conflicto sobre los nacimientos de 2024: 453.901 derivado frente a 445.011 en el boletín preliminar. Debe resolverse con la cita del DANE. |
| 14 | No resuelto, aceptable | La inversa sigue condicionada. La nota de la Tabla 3A dice que "could not be relaxed without re-running the probabilistic analysis". Es inexacto: ms4/data/psa_bia_draws.csv guarda los resultados por sorteo. Basta con corregir la frase (ver corrección 3); recalcular es opcional. |
| 15 | Resuelto | Leyenda de la Figura 3: "linear extrapolation beyond the simulated range". |
| 16 | Resuelto | Methods: verificación independiente de las cinco alternativas, a 1, 3 y 5 años y en adopción plena. |
| 17 | No resuelto (depende del autor) | 41 marcadores [AUTHOR TO ...], frente a 21 en la v2. La mayoría son honestos y nuevos (fuentes que solo el autor puede dar). Los críticos para el envío están en la corrección 9. |

## Hallazgos nuevos de la v3
- **N1. Página en blanco** (p. 42 del PDF) entre la Figura S1 y la Figura S2. Puede ser un artefacto de LibreOffice; hay que comprobarlo en Word.
- **N2. Figura S2.** El PNG mide 2.608 px y se inserta a 6,2 pulgadas, así que las etiquetas de los ejes quedan en unos 5 pt impresos. Debe llevar ≥ 7 pt e indicar el signo en los ejes ("negative = more missed / more deaths"), como la Figura 1.
- **N3. Tabla S10A.**
  - Su diferencia de 1.165,9 M (año índice con secuelas de 5 años) difiere de 1.167,2 M (Tabla S9/3B); la nota lo explica. Correcto.
  - La categoría "Hospital bed-days" incluye la tarifa diaria de atención y la UCI; también lo declara la nota.
  - En Results, el 88 % (1.020,5 / 1.165,9 = 87,5 %) debería decir "about 88% (full adoption, one cohort)" para que no se lea como la cifra a 3 años.
- **N4. Figura S1.** Correcta y legible. Coincide con el código: retorno con +2 días, RR 2,0, bdd en la bacteriemia y secuelas en tercios iguales.

## Cifras recalculadas en esta ronda (motor independiente escrito para la revisión; 104 comparaciones, 0 discrepancias)

| Grupo | Cifras | Resultado |
|---|---|---|
| Costos unitarios → episodios (S3B) | Falso positivo 2.555.800; bacteriemia 4.426.700; meningitis 15.480.800; retorno 437.400; extra 2 días 950.200 | 5/5 exactos |
| Secuelas anuales (S3B) | 4.047.800 / 5.633.000 / 13.661.800 | 3/3 exactos |
| Categorías por 1.000 (S10A) | Tratar a todos: cama 1.979,3, inicial 360,4, total 3.039,0; AAP+PCT: 958,8 / 522,4 / 1.873,1; diferencia 1.020,5 / −162,0 / 1.165,9; 87,5 % | 10/10 |
| BIA a 3 años, media (Tabla 2) | AAP+PCT 1.283,6 / −2,6125 / 594,6 / −0,0375; AAP+CRP 1.070,3 / −1,045 / 468,1 / −0,0150 | 8/8 |
| Prevalencia 1,5 % y 4 % (S7, texto) | 1.300,4 / −1,57 / 599,7 / −0,0225; 1.258,4 / −4,18 / 587,1 / −0,0600 | 8/8 |
| Columna de muertes de la S7 | RR 1 → 0; RR 4 → −0,1126 (costo 1.284,2 / 1.282,7); letalidad 0,035 → −0,0186; pmen 0,15 → −0,0277 | 6/6 |
| Adopción plena, año índice | 1.167,2 / −2,375 / 540,6 / −0,0341; Tratar a todos 1 año 3.023,1 (S10B) | 5/5 |
| Tabla 1A, IC de Wilson | 5 estrategias × Se y Sp (p. ej., PCT [0,850; 0,941] / [0,541; 0,563]; PECARN [0,867; 0,978] / [0,482; 0,516]) | 20/20 |
| Sets de exactitud (Tabla 1A, S5A) | 0,924 / 0,634 / 0,958 / 0,367 / 0,877 / 0,467 / 0,987 / 0,507; individual AAP+CRP 1.262,6 / −0,353 / 544,6 | 11/11 |
| Años de vida (Results, Tabla 3A) | Mediana 10,0 (0 %), 2,6 (5 %); razón por año de vida: Rochester 58,7, Step-by-Step 134,1, PECARN 212,0, AAP+CRP 276,7, AAP+PCT 122,9; IC de PCT [36,6; 755,4] | 9/9 |
| Nacional (S13, texto) | Medianas de PCT 0,24 / 0,53 / 0,89 (texto 0,2 / 0,5 / 0,9); Rochester 0,47 / 1,04 / 1,76 | 6/6 |
| Otros | Media de la Beta recalibrada 0,82 / 164,32 = 0,0050; prevalencia 27/1.082 = 0,02495; USD 370.091 | 3/3 |

Los cálculos del rango de bdd y del reemplazo de 38/38 (arriba) son nuevos y no estaban en el manuscrito.

## Evaluación de publicabilidad
Con sus limitaciones declaradas, el manuscrito es honesto, reproducible y numéricamente exacto. Su aporte es el primer BIA en lactantes febriles, que presenta siempre el costo junto a sus consecuencias clínicas y muestra que la elección PCT frente a PCR no es robusta a la fuente de exactitud. La debilidad estructural, aceptada como decisión del autor, es el comparador de cota superior: para el pagador, el resultado relevante es el escenario Rochester (110 M, signo incierto).

Revista adecuada:
- **Value in Health Regional Issues:** el foco latinoamericano y la publicación de BIA metodológicamente transparentes la hacen la primera opción.
- **Cost Effectiveness and Resource Allocation:** permite la lectura conjunta con MS2.
- **BMC Health Services Research:** ya publicó BIA colombianos del autor.
- **No recomendadas:** Value in Health, PharmacoEconomics y las revistas pediátricas generales (Pediatrics, J Pediatr).

## Lista final cerrada de correcciones obligatorias (10)
1. **bdd en el análisis univariado de muertes.** Añadir a la Tabla S7 una fila "bdd 0 / 0,005 / 0,05 / 0,10" (costo sin cambio; muertes como en esta revisión) y una línea en Results ("Expected deaths"). Eliminar las frases "could not be added without re-running the model" (Methods) y "was not varied" (nota de la Tabla 1B, nota de la S7, limitaciones).
2. **77/78.** Reemplazar en el set de cohortes individuales la Se de AAP+CRP por la publicada de Montreal, 38/38 (o 38/39 con corrección de continuidad, a declarar), y regenerar la Tabla 3B, la S5A, la S12, la Figura S2 y el texto. Otra opción es documentar con una cita verificada el origen de 77/78. En ambos casos, decir que el resultado no cambia (1.262,6 frente a 1.263,2 M).
3. **Nota de la Tabla 3A.** Cambiar "could not be relaxed without re-running the probabilistic analysis" por una justificación correcta. Los sorteos están guardados, así que también vale recalcular la inversa con todos los sorteos.
4. **Figura S2.** Letra ≥ 7 pt al tamaño de impresión y signo de los ejes.
5. **Página en blanco.** Eliminar la de antes de la Figura S2 (comprobar en Word) y revisar los saltos de página del suplemento.
6. **Results, "What drives the cost reduction".** Precisar que el 88 % se refiere a una cohorte con adopción plena, no a la cifra a 3 años.
7. **Results, "Scenario with Rochester as reference".** Abrir con el hallazgo, no con el condicional.
8. **Prevalencia.** El autor debe confirmar en el texto completo de Velasco (35) el 27/1.082 de 29-60 días, y si los lactantes de mal aspecto están excluidos de ese denominador.
9. **Pendientes críticos del autor antes del envío:**
   - fe de erratas de Yankova (PMID 40562411);
   - cita SOAT 2026 y códigos;
   - fuente del TRM;
   - manual IETS;
   - DANE: nacimientos de 2024 (resolver 453.901 frente a 445.011) y su serie;
   - papel de Burstein 2025 y de la ref. 37 en PECARN;
   - fracción elegible 0,67/0,88;
   - convención de descuento de ISPOR;
   - COI, ética, repositorio y declaración de IA.

   Los marcadores no críticos (ORCID, email, DOI de los preprints) pueden ir en la carta de presentación.
10. **Comprobación final de la cadena.** Regenerar desde el código (build_tablas, build_figuras, build_docx) y volver a pasar check_tablas, verify_v3 y recalc_independent con 0 discrepancias tras los cambios 1-4. Volver a verificar el orden de primera aparición de citas, tablas y figuras.

Cumplidas estas 10 correcciones, el manuscrito puede enviarse sin otra ronda de revisión completa. Basta con que el coordinador confirme por lista que se aplicaron.
