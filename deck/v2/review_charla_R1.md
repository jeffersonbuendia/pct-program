# Revisión editorial R1: Charla_PCT_v2.pptx (17/12/2026)

Revisor: editor senior simulado (economía de la salud y pediatría, revista Q1). Fecha: 16/12/2026.
Material revisado: deck/v2/Charla_PCT_v2.pptx (21 diapositivas renderizadas y revisadas una a una; texto y notas con slide_text.py; tamaños de fuente en el XML), guion_charla_v2.md, verificacion_A2.md, extraccion_A1.md, guion v1, MS1/MS2/MS2-supl/MS4 v7/"último manuscrito" (docx de uploads convertidos con pandoc), MS3_v5.docx, ms3/outputs_v4/*.csv, ms4/outputs/bia/*.csv, ms4/manuscript_v1/tablas_csv/*.csv, PDF de Trop Doct 2022 y PubMed (PMID 36148668). No se modificó el pptx.

## Decisión

**Revisión mayor.** La charla es sobria, declara el patrocinio, separa hallazgo de hipótesis y, en la gran mayoría de cifras, es exacta (34 de 34 cifras verificadas coinciden con la fuente; ver tabla). No se puede presentar tal como está por cinco problemas: (1) el criterio de muertes esperadas cambia entre las diapositivas 15, 16 y 17, y el denominador de la 15 hace que el riesgo por lactante parezca casi tres veces menor de lo que es; (2) dos diapositivas económicas (12 y 18) dan costo sin muertes esperadas, y la 12 lleva el costo solo en el título, lo que incumple la regla del propio autor; (3) hay una asimetría que favorece a la PCT: la exactitud de la ruta con PCR no aparece en el bloque de efectividad y la figura 15 resalta solo la barra de la PCT; (4) los tiempos del guion suman 29,0 min de exposición, no 27,5; (5) la declaración de conflictos de la charla no coincide con la de los manuscritos MS1, MS2 y MS4, y falta la salvedad institucional del IETS. Todo es corregible en una ronda.

## Valoración general

- **Hilo conductor.** La secuencia A-B-C-D se entiende y el cierre ("qué se puede decir y qué no") es una buena decisión editorial. Hay dos debilidades conceptuales. (a) El bloque A se llama "Efectividad", pero MS1 mide exactitud diagnóstica, no efectividad clínica (desenlaces en pacientes). Un auditorio con formación en epidemiología lo va a notar, y el título de la charla descansa en esa palabra. (b) "C. Implementación" contiene evaluaciones económicas (adoptabilidad, eficiencia), no resultados de implementación (adopción, fidelidad, factibilidad, desenlaces tras implementar). No hay ningún dato medido de implementación. Eso no invalida el hilo, pero hay que decirlo con claridad: la implementación es la parte que falta medir.
- **Incorporación de lo trabajado.** Están MS1, Rionegro (Turk Arch y Trop Doct), MS3, MS2, MS4 y el manuscrito de difusión (como respaldo). Faltan dos publicaciones propias sobre el mismo tema que v1 sí incluía (diapositiva 15 del guion v1): Biomédica 2016 (PMID 27869388) y BMC Pediatr 2022 (PMID 35473509), las dos evaluaciones económicas previas del autor sobre PCT. Para un encargo que pide revisar "mis publicaciones respecto a fiebre sin foco", es una omisión. Tampoco aparece el dato de MS3 más cercano al tema de la charla: las PCT con fiebre inespecífica (R50) en menores de 1 año.
- **Sesgo por patrocinio.** El tono es correcto: nunca dice que la PCT sea superior a la PCR y la diapositiva 16 lo niega de forma explícita. Los riesgos están en el énfasis visual y en la selección (comentarios mayores 3 y 4), no en el texto.
- **Claridad para pediatras.** Las diapositivas 4 a 9 están bien. Las 15 a 17 son densas para 2 min cada una: tres métricas de muertes, dos horizontes, "bdd", "REVISE II" y "mortalidad recalibrada" sin definir.

## Comentarios mayores (acción exigida)

**M1. Criterio único de muertes esperadas (diapositivas 15, 16 y 17).** Para la misma comparación (AAP con PCT frente a tratar a todos) el público ve 0,13 (diap. 15, mediana del PSA), 0,038 (diap. 16, determinista con bdd = 0) y 0,0341 por 1000 (diap. 17, año índice con adopción plena). El valor determinista no es "el supuesto mínimo de retraso": bdd = 0 elimina todas las muertes por bacteriemia tratada tarde, y el propio MS4 lo llama cota inferior ("lower bound and not the center"). Además, la recalibrada (0,03) es en realidad una mediana del PSA recalibrado (0,0335; el punto recalibrado es 0,021). Acción:
- (a) Regla para todo el bloque: muertes = rango de medianas del PSA "0,03 a 0,13" (recalibrada a original). Si se muestra el valor con bdd = 0, rotularlo siempre "cota inferior, sin muertes por bacteriemia tardía".
- (b) Diapositiva 16: no hay PSA para REVISE II ni para cohortes individuales. Quitar el panel de muertes y escribir que las muertes esperadas siguen el mismo orden que las IBI no detectadas. Otra opción es mantenerlo, titulado "Muertes esperadas, cota inferior (bdd = 0)", sin asterisco.
- (c) Diapositiva 17: rotular el eje "muertes esperadas por 1000, cota inferior (bdd = 0)", decir en una línea que el orden de la frontera no cambia porque lo determinan las IBI no detectadas, y eliminar el panel derecho (recalibrada 4 %): añade una cuarta cifra sin explicarla.
- (d) Llamarlas "muertes esperadas por tratamiento tardío" (así las define MS4), no "muertes esperadas" a secas.

**M2. Denominador de la diapositiva 15: el riesgo por lactante se subestima.** "2,6 IBI no detectadas adicionales" con el pie "3000 lactantes en 3 años" invita a leer 0,9 por 1000. Con adopción media (20, 40 y 50 %) solo unos 1100 lactantes se manejan con la ruta en 3 años: 2,6125 = 2,375 × 1,1 y 594,6 ≈ 541 × 1,1 (recalculado). Por cada 1000 lactantes manejados con la ruta, la cifra es 2,4 IBI no detectadas, la misma de MS2 (diap. 12). Acción: añadir al pie "de ellos, unos 1100 manejados con la ruta" y en la frase resumen "equivale a 2,4 IBI no detectadas y 541 ingresos menos por cada 1000 lactantes manejados con la ruta". Así se conectan MS2 y MS4 con la misma escala.

**M3. Costo sin consecuencias en las diapositivas 12 y 18 (regla del autor incumplida).**
- Diap. 12: el título ("la estrategia menos costosa, USD 554") solo da el costo. Hay que reescribirlo con la consecuencia, por ejemplo: "...la menos costosa (USD 554 por lactante), a cambio de 1,0 a 1,4 IBI no detectadas más por 1000 que PECARN o la ruta con PCR". Añadir la columna "Muertes por 1000" de la Tabla 2 de MS2 (0,39; 0,39; 0,43; 0,38; 0,37; 0,36). Corregir "dominada" a "dominancia extendida" en Step-by-Step (así figura en MS2). Añadir al pie: "ICER frente a la estrategia no dominada previa" (el de AAP con PCR, USD 118 700, es frente a PECARN, no frente a AAP con PCT, como sugiere "referencia"). Corregir "Cifras del Tabla 2" a "Cifras de la Tabla 2".
- Diap. 18: frente a Rochester falta la muerte esperada. Tabla S6 de MS4: 0,114 muertes menos con AAP con PCT (mediana; 0,002 a 0,412); con bdd = 0, 0,035. Añadirla. Explicar en una línea que el umbral de 0,905 coincide con la sensibilidad que el modelo asigna a AAP con PCT, y que la sensibilidad de Rochester (0,816) viene de una sola cohorte.

**M4. Asimetría que favorece a la PCT (diapositivas 7, 8, 13 y 15).** MS1 es un metaanálisis solo de reglas con PCT. La charla muestra la exactitud de la ruta con PCT y la de la ruta con PCR solo aparece en las notas de la diapositiva 13. Un auditorio de una charla patrocinada debe ver las dos en pantalla. Acción:
- Añadir en la diap. 7 u 8 (o en la 13) una línea visible: "Ruta AAP con PCR: Montreal, 38 de 38 IBI detectadas, especificidad 50,7 %; REVISE II (mismos lactantes, 29 a 60 días): especificidad 36,7 % con PCR frente a 63,4 % con PCT." Definir REVISE II la primera vez que aparece.
- Diap. 15: la barra de AAP con PCT es la única en color pleno. Usar el mismo tono para las cinco alternativas, o resaltar por igual las dos rutas AAP.
- Diap. 16: declarar en el pie que la sensibilidad 77/78 de la ruta con PCR en "cohortes individuales" no tiene origen trazable (Tabla S5A de MS4; Montreal publica 38/38) y que los conteos de AAP con PCT de esa serie no se reverificaron. Esto no cambia la conclusión (con 38/38 la PCR mejora aún más), pero es una incertidumbre de insumo que el público debe conocer.
- Coherencia de insumos: el modelo (MS2 y MS4) usa para AAP con PCT una sensibilidad de 90,5 % y una especificidad de 55,2 % (Velasco y REVISE II, Tabla S5A), mientras que la diap. 7 muestra 92,9 % y 52,8 % (MS1). Añadir una nota al pie en la diap. 12 o 14: "El modelo usa Se 90,5 % / Sp 55,2 % (combinación Velasco y REVISE II)". Si no, un asistente atento encontrará dos sensibilidades para la misma ruta.

**M5. Tiempo.** La suma de los tiempos del guion para las diapositivas 1 a 20 es 29,0 min, más 2 min de preguntas, es decir, 31 min en un espacio de 30. El guion dice "aprox. 27,5". Hay que recortar al menos 1,5 min. Propuesta: fundir las diapositivas 4 y 5 (Rionegro) en una (−1:00); fundir la 14 con la 15, con el diseño en dos líneas del pie (−0:30 a −1:00); la 9 puede pasar a respaldo si hace falta (−1:00). Reescribir los tiempos del guion para que la suma sea igual o menor que 27,5.

**M6. Conflictos de interés: coherencia entre charla y manuscritos (diapositivas 1 y 2).**
- MS1 ("Competing interests: Nothing for declare", con un error gramatical), MS2 ("None") y MS4 v7 ("no conflicts"; su lista CHEERS dice [AUTHOR TO CONFIRM]) declaran sin conflictos. MS3 v5 propone declarar el patrocinio de Thermo Fisher (dic 2026) y la relación con AbbVie (2024-2025). PROJECT.md registra la decisión del autor de "declarar el patrocinio Thermo Fisher ... en manuscritos posteriores". Según ICMJE (ventana de 36 meses, entidad con interés en el tema), una charla pagada o patrocinada por un fabricante de PCT es un interés relevante para MS1, MS2 y MS4. Acción del autor (fuera del pptx, pero hay que registrarla): actualizar la declaración en MS1 y MS2 (en revisión: notificarlo a la revista) y en MS4 antes de enviarlo, con el mismo texto de MS3. En la charla, la diapositiva 2 está bien orientada.
- Diap. 2: "Sin vínculos laborales actuales con la industria" es técnicamente cierto, pero puede leerse como ausencia de relación financiera. Sustituir por la naturaleza exacta del acuerdo: "Honorarios/apoyo de Thermo Fisher por esta charla: [sí/no]. Thermo Fisher [no] revisó ni aprobó el contenido". El título "el contenido y las conclusiones son del autor" solo puede mantenerse si el autor confirma que el patrocinador no revisó el contenido.
- IETS: el autor es asesor metodológico sénior de la agencia de ETS y presenta un impacto presupuestal en una charla patrocinada por el fabricante. Añadir en la diap. 2: "Las opiniones son personales; estos análisis no son productos del IETS ni representan su posición". Valorar quitar "IETS" de la portada o mantenerlo solo con esa salvedad.

**M7. Diapositiva 11: el título contradice la figura.** El título dice "Entre 14 y 32 %", pero la barra de bronquiolitis/IRA baja muestra 33,5 % (periodo 2015 a 2025, S16), fuera de ese rango. Acción: mostrar barras 2015 a 2024 coherentes con el 30,7 % principal, o titular con la cifra principal ("Casi un tercio de los recuentos de PCT (30,7 %; 14 a 32 % según especificación)...") y advertir en la figura que incluye 2025. El título ocupa tres líneas y toca la figura: acortarlo.

**M8. Diapositiva 10: título ambiguo y dato clave ausente.** "creció de 9 recuentos en 2015 a 2018 en 2024" se lee como "de 2015 a 2018". Reescribir: "pasó de 9 recuentos en 2015 a 2.018 en 2024". El eje dice "Recuentos de niños con PCT", pero no son niños: son recuentos por celda, no depurados. Cambiar a "Recuentos de PCT (no depurados por persona)". La barra de 2025 (6.998, provisional) domina visualmente la figura: quitarla o mostrarla atenuada con el eje acotado a 2024. Para conectar con el tema de la charla, añadir el único dato nacional sobre fiebre sin foco: en menores de 1 año hubo 128 recuentos de PCT con fiebre inespecífica (R50) en 2024 y 426 entre 2015 y 2024 (S12_R50_share_infants.csv; excluidos del análisis principal de MS3). Resolver o retirar la frase "No hay una guía nacional que recomiende la PCT de rutina": no tiene fuente en los archivos (A2 y guion, decisión 6).

**M9. Hilo "efectividad" frente a "exactitud" (diapositivas 3 y 20).** Reetiquetar la caja A como "Exactitud diagnóstica (eficacia de la prueba)". Añadir a la nota de la diap. 3 la cadena explícita "exactitud → efectividad clínica (sin ensayos de desenlaces) → eficiencia → implementación", y renombrar la caja C como "Adopción: costos y consecuencias". La caja D ("Condiciones") debe decir "lo que falta medir". Se conserva el título que pidió el autor.

**M10. Publicaciones propias omitidas.** Incorporar Biomédica 2016 y BMC Pediatr 2022 como antecedente en una línea del pie de la diap. 12 o en una diapositiva de respaldo, con cifras de PubMed. Según el guion v1, la PCT fue dominante en BMC Pediatr 2022 y la PCR con Rochester fue preferida en Biomédica 2016. Las dos discrepancias del guion v1 (IC invertidos en el abstract de BMC Pediatr; edad en Biomédica) deben resolverse antes de citarlas.

## Comentarios menores

1. Diap. 3: la caja B tiene el título en dos líneas y las cuatro cajas tienen mucho espacio vacío. Reducir la altura y llevar a ese espacio la cadena exactitud → implementación. Unificar el estado de MS1: la diap. 3 dice "preprint ... y enviado a revista", pero las figuras reutilizadas de las diap. 6 a 9 dicen "MS1, en revisión". Elegir uno.
2. Diap. 4: añadir que la cohorte es de 0 a 36 meses, población distinta de la de los modelos (29 a 60 días), y que mide infección bacteriana grave, no IBI. "Cohorte hospitalaria ... de un solo ámbito" no consta en el abstract: confirmar o decir "cohorte local".
3. Diap. 5: si dos de seis aislamientos podrían ser contaminantes, el título "Seis bacteriemias ocultas" sobreafirma. Usar "Seis hemocultivos positivos (hasta dos posibles contaminantes)" o "cuatro a seis bacteriemias".
4. Diap. 6: mezcla desenlaces. PECARN se refiere a IBI, mientras que "la PCT sola deja escapar a la mitad" se refiere a infección bacteriana grave (incluida la urinaria). Para IBI, la PCT sola tuvo Se 83,3 % (1 estudio, 6 casos). Especificar el desenlace. El pie está duplicado (dentro de la figura y en el pie de la diapositiva) y el texto interno mide unos 9 a 10 pt.
5. Diap. 7: "especificidad cercana a 50 %" es generoso para Step-by-Step (39,0 %; 18,7 a 64,0). Escribir "de 39 a 53 %". La figura deja una franja vacía arriba y tiene etiquetas de unos 10 a 11 pt. Pie duplicado.
6. Diap. 8 y 9: texto interno pequeño (de 9 a 11 pt) y pies duplicados. Si no hay tiempo de rehacer las figuras, borrar los pies internos y ampliar la imagen.
7. Diap. 13: la curva marca 81 % a 1 PIB, mientras que el texto dice 85,2 % (umbral de 0,86 PIB). Marcar el umbral de 0,86 en la curva. En el mapa bidireccional faltan los marcadores del caso base, REVISE II y cohortes únicas, que MS2 describe y que son el mensaje de la diapositiva. Nota opcional: 8 de los 36 escenarios son de precio de la PCT; "32 de 36" pesa menos de lo que parece.
8. Diap. 16: las etiquetas de valor rotadas 90° y pequeñas son ilegibles a distancia. Usar barras horizontales o quitar etiquetas y dejar solo las cifras clave en el texto.
9. Diap. 17: el panel derecho no tiene etiqueta en el eje y. El costo es "año índice con adopción plena más secuelas a 5 años", una cuarta escala distinta de la de la diap. 15. Decirlo en la narración. Cifra derivada útil para las notas (cálculo del revisor, cota inferior bdd = 0): pasar de AAP con PCT a PECARN cuesta unos COP 8.760 millones por muerte esperada evitada (≈ USD 2,5 millones).
10. Diap. 19: "Tiempo de fiebre: la PCT sola detecta menos IBI en las primeras horas". Citar la cifra (menos de 40 % con fiebre de menos de 2 h; 60 % tras 12 h; Velasco, citado en MS1).
11. Diap. 20: "indicaciones de poco valor" debe decir "potencialmente de bajo valor" (término de MS3). En "Se puede decir", precisar "estimación puntual 92 a 95 %; límite inferior 80,8 %". Añadir a "No se puede decir": "que la ruta con PCT sea segura sin evaluación completa en menores de 28 días (4 de 66 IBI clasificadas como bajo riesgo)".
12. Formato de números inconsistente: "8654", "13 156", "2.018", "91.951", "1.284". Unificar al estilo español (punto de miles: 8.654; 13.156) o al espacio fino, pero uno solo.
13. Notas del orador con marcadores pendientes: diap. 4 "[verificar unidad ... PMC9682842]", diap. 10 "[verificar]", diap. 13 "[verificar]" y diap. 2 "Pendiente de confirmar". Resolverlos o borrarlos antes de la charla. Las líneas "FUENTES:" están bien como notas privadas, pero no deben verse si se comparten las notas.
14. Pies de fuente a 14 pt: aceptable para referencias, pero ningún mensaje debe ir en ese tamaño. En la diap. 16 el asterisco de muertes está en el pie de 14 pt; si se mantiene el panel, el rótulo "cota inferior" debe ir en el título del panel.
15. Diap. 15: el pie queda pegado al número de página. Subirlo.
16. Diap. 21 (respaldo): correcta. Las cifras coinciden con el docx (5.763; 85,1 %; 34,1 a 87,5 %; 264, 1.156 y 2.053).
17. MS4 (para el manuscrito, no para la charla): el encabezado de la Tabla 2 dice "False negatives, per 1,000 febrile infants", pero son acumulados de 3 cohortes con adopción media (unos 1100 lactantes manejados). Corregir el rótulo en el manuscrito.

## Cifras recalculadas o verificadas contra la fuente

Estado: ✓ coincide; ⚠ correcta pero con problema de presentación; ✗ error u omisión.

| # | Diap. | Cifra en la diapositiva | Fuente | Recálculo / comprobación | Estado |
|---|---|---|---|---|---|
| 1 | 4 | n = 137, 0-36 m, 2015-2017 | PubMed 36148668 (abstract) | consta literal | ✓ |
| 2 | 4 | 41 (29,9 %; IC 22-38) | PubMed | 41/137 = 29,93 %; IC Wald 22,3-37,6 | ✓ |
| 3 | 4 | ITU 78 % de los 41 | PubMed | literal | ✓ |
| 4 | 4 | OR PCR > 80: 2,79 (1,14-6,86); días de fiebre 2,56 (1,81-3,62) | PubMed | literal | ✓ |
| 5 | 5 | Edades 36/15/11/36/16/10 m; fiebre 18/48/18/20/19/48 h | PDF Trop Doct, Tabla 2 | pdftotext | ✓ |
| 6 | 5 | PCR 111/142/73,7/3,99/4,89/9,2; gérmenes | PDF Tabla 2 | pdftotext | ✓ |
| 7 | 5 | 4,4 % | cálculo | 6/137 = 4,38 % | ✓ |
| 8 | 5 | PCR < 10 en 3; sin muertes; 1 UCI | PDF Tabla 2 y p. 546 | 3,99; 4,89; 9,2 | ✓ |
| 9 | 6 | 25 IBI por 1000 | MS1 Tabla 2 | 95/3838 × 1000 = 24,75 | ✓ |
| 10 | 6 | 24 detectados; 406 sanos en bajo riesgo; 569 en alto riesgo | MS1 Tabla 2 | 24,75 × 0,952 = 23,6; 975 × 0,416 = 405,6 | ✓ |
| 11 | 7 | PECARN 95,2 (87,7-98,2) / 41,6 (31,6-52,3), k = 5, n = 3838, 95 | MS1 Tabla 2 | literal | ✓ |
| 12 | 7 | Step-by-Step 92,3 (85,4-96,1) / 39,0 (18,7-64,0) | MS1 Tabla 2 | literal | ⚠ (menor 5) |
| 13 | 7 | AAP con PCT 92,9 (80,8-97,6) / 52,8 (41,1-64,2), n = 11 857, 319 | MS1 Tabla 2 | literal | ✓ |
| 14 | 8 | PCT sola Se 50,8 / Sp 93,5 (n = 904, 142); OR 8,36 y 0,11 | MS1 Tablas 2 y 3 | literal | ✓ |
| 15 | 9 | 97,1/40,1; 99,1/62,3; 92,4/63,4; PECARN ≤ 28 d 92,9/42,7 (66 IBI); 4 de 66 | MS1 Tabla 2 y Discusión | literal | ✓ |
| 16 | 10 | 9; 229; 1373; 2018; 6998 | ms3 S3_share_by_year.csv | literal (incluye COVID en el total) | ⚠ (M8) |
| 17 | 10 | Total 13 156 | MS3 v5, Tabla 1 | literal | ✓ |
| 18 | 11 | 30,7 %; rango 14,1-32,5 % | S11_headline_2015_2024.csv | 1890/6158 = 30,69 %; 1140/8096 = 14,08 % | ✓ |
| 19 | 11 | Barras 39,8/33,5/12,9/4,6/2,9/1,8/1,2 % | S16 | literal (2015-2025) | ⚠ (M7: 33,5 > 32) |
| 20 | 11 | Tasas 2024: 26,3; 2,4; 4,4 por 1000; "unas 6 veces" | S13 | 26,289/4,37 = 6,02 | ✓ |
| 21 | 12 | Costos 554/582/584/590/609/889; IBI 2,4/2,1/4,6/1,4/1,0/0; ingresos 459/.../1000 | MS2 Tabla 2 | literal | ✓ |
| 22 | 12 | ICER 91 951; 118 700; 828 891; "más de 10 veces el umbral" | MS2 Tabla 2 | 91 951/8654 = 10,6; 118 700/8654 = 13,7 | ✓ |
| 23 | 12 | Step-by-Step "dominada"; ICER con "referencia" | MS2 Tabla 2 | MS2: "extendedly dominated"; ICER frente a la no dominada previa | ✗ (M3) |
| 24 | 12 | (omitida) muertes por 1000 | MS2 Tabla 2 | 0,39/0,39/0,43/0,38/0,37/0,36 | ✗ (M3) |
| 25 | 13 | 32 de 36; 85,2 % de 3000; 81 % y 39 % | MS2 Resultados y Tabla S2 | literal; 36 filas en S2 | ✓ |
| 26 | 13 | USD 97,03 = 2,1 veces; diferencia de especificidad de 4 a 5 puntos | MS2 Resultados | 97,03/46,71 = 2,08 | ✓ |
| 27 | 14 | Adopción 20/40/50/55/60 % | MS4 Métodos | literal (año 4 interpolado) | ✓ |
| 28 | 15 | Gasto 1.284 (563-2.319); 2,6 IBI (1,3-4,4); 595 ingresos | bia_TratarATodos_menos_alternativa.csv (combinadas, media, 3 a) | 1283,61 (562,87-2318,52); 2,6125 (1,31-4,40); 594,63 | ✓ / ⚠ denominador (M2) |
| 29 | 15 | Denominador implícito | cálculo | 2,375 × 1,1 = 2,6125; 541 × 1,1 = 595: unos 1100 manejados con la ruta, no 3000 | ⚠ (M2) |
| 30 | 15 | Muertes 0,13 (0,02-0,35); 0,03 recalibrada | CSV y MS4 Tabla S12 | mediana 0,1309 (0,023-0,349); recalibrada: mediana 0,0335, punto 0,0212 | ✓ / ⚠ (M1) |
| 31 | 15 | Otras filas: PCR 1.070/468/1,0/0,05; PECARN 1.145/537/1,5/0,07; SbS 1.176/585/2,3/0,11; Rochester 1.173/482/5,1/0,26 | M4_F1_datos.csv = CSV MS4 | coinciden | ✓ |
| 32 | 15 (notas) | 9.081 → 7.798 M COP; unos USD 370.000 | CSV; MS2 (COP 3468,37/USD) | 9081,11 − 7797,50 = 1283,61; /3468,37 = USD 370.090 | ✓ |
| 33 | 16 | REVISE II 1.502/888; 682/395; 2,1/1,2. Individuales 1.057/1.263; 504/545; 3,4/0,4 | CSV y MS4 Tabla S12 | 1502,06/887,76; 681,96/394,61; 2,095/1,165; 1056,94/1262,59; 504,40/544,58; 3,377/0,353 | ✓ |
| 34 | 16 | Muertes 0,038/0,015; 0,030/0,017; 0,049/0,005 | CSV, punto con bdd = 0 | 0,0375/0,0150; 0,0301/0,0167; 0,0485/0,0051 | ✓ / ⚠ (M1) |
| 35 | 17 | Frontera: PCT 1.873,1 M y 0,0341; PECARN 1.998,9 y 0,0198; PCR 2.066,4 y 0,0136; TaT 3.039,0 y 0 | umbral_frontera_costo_muertes.csv | literal | ✓ |
| 36 | 17 | Step-by-Step y Rochester "dominadas" | mismo CSV | SbS (1.971,2; 0,0298) por encima de la recta PCT-PECARN (0,0230 a ese costo): dominancia extendida. Rochester (1.974,3; 0,0661) dominada por SbS | ✓ |
| 37 | 18 | 110,2 M (−54,5 a 343,7); p = 0,87; 2,45 IBI (0,09-5,61); 112 ingresos | MS4 Tabla S6; umbral_psa_mortalidad.csv (P = 0,877) | literal | ✓ |
| 38 | 18 | (omitida) muertes frente a Rochester | MS4 Tabla S6 | 0,114 menos (0,002-0,412); punto 0,035 | ✗ (M3) |
| 39 | 18 | Umbral de Se de Rochester 0,905 | MS4; Tabla S5A | igual a la Se del modelo para AAP con PCT (0,905) | ✓ (explicar) |
| 40 | 7 vs 12-15 | Se de AAP con PCT | MS1 Tabla 2 frente a MS4 Tabla S5A | 92,9 % (MS1) frente a 90,5 % en el modelo | ⚠ (M4) |
| 41 | 19 | PCT USD 46,71, sin tarifa SOAT | MS2 Métodos | literal | ✓ |
| 42 | 21 | 5.763; 85,1 %; 34,1-87,5 %; 264/1.156/2.053 | docx "último manuscrito" | literal | ✓ |
| 43 | 3 | 1 a 2 % de IBI a los 29-60 días | MS2 Introducción | literal | ✓ |
| 44 | guion | Duración "27,5 min" | guion v2 | suma de las diap. 1-20 = 29,0 min | ✗ (M5) |

Resumen: ninguna cifra transcrita es errónea. Los errores son de etiquetado (dominancia, referencia del ICER), de omisión (muertes en las diap. 12 y 18), de denominador (diap. 15) y de criterio (muertes, diap. 15 a 17).

## Lista cerrada de correcciones obligatorias para la ronda 2

1. **Muertes (M1):** criterio único en las diap. 15 a 17. Rango de medianas PSA 0,03 a 0,13 "por tratamiento tardío"; el valor con bdd = 0 solo rotulado como "cota inferior, sin muertes por bacteriemia tardía". Diap. 16 sin panel de muertes (o con el panel titulado "cota inferior"). Diap. 17 con el eje rotulado y sin el panel recalibrado.
2. **Denominador (M2):** diap. 15 con "unos 1100 manejados con la ruta" y la equivalencia por 1000 manejados (2,4 IBI; 541 ingresos), enlazada con MS2.
3. **Diap. 12 (M3):** título con la consecuencia clínica; columna de muertes por 1000; "dominancia extendida" para Step-by-Step; pie del ICER "frente a la estrategia no dominada previa"; "de la Tabla 2".
4. **Diap. 18 (M3):** añadir las muertes esperadas frente a Rochester (0,11 menos; 0,002 a 0,41) y la explicación del umbral 0,905.
5. **Balance PCT/PCR (M4):** línea visible con la exactitud de la ruta con PCR (Montreal 38/38, Sp 50,7 %; REVISE II Sp 36,7 frente a 63,4 %) y definición de REVISE II. Colores neutros en la figura 15. Pie de la diap. 16 sobre el 77/78 no trazable. Nota de que el modelo usa Se 90,5 % / Sp 55,2 % para AAP con PCT.
6. **Tiempo (M5):** recortar a 27,5 min o menos (fundir 4+5 y 14+15; la 9 pasa a respaldo si hace falta) y rehacer los tiempos del guion.
7. **Conflictos (M6):** diap. 2 con la naturaleza del acuerdo (honorarios sí/no; si el patrocinador revisó o no el contenido), salvedad del IETS y retirada de "sin vínculos laborales" o su sustitución por un texto preciso. Registrar en el guion la acción pendiente del autor de actualizar la declaración de conflictos de MS1, MS2 y MS4.
8. **Diap. 11 (M7):** título coherente con la figura (mismo periodo o rango que incluya 33,5 %), en dos líneas como máximo.
9. **Diap. 10 (M8):** título sin ambigüedad; eje "recuentos de PCT"; 2025 fuera o atenuada; dato R50 en menores de 1 año (128 en 2024; 426 entre 2015 y 2024); frase de guía nacional con fuente o retirada.
10. **Hilo (M9):** caja A "Exactitud diagnóstica", caja C "Adopción: costos y consecuencias", caja D "Implementación: lo que falta medir"; cadena explicada en las notas de la diap. 3.
11. **Publicaciones propias (M10):** Biomédica 2016 y BMC Pediatr 2022 en una línea o en respaldo, con cifras verificadas en PubMed.
12. **Menores de obligado cumplimiento:** desenlace explícito en la diap. 6 (infección bacteriana grave frente a IBI); título de la diap. 5 (posibles contaminantes); "potencialmente de bajo valor" en la diap. 20; estado de MS1 unificado (diap. 3 frente a figuras); pies duplicados eliminados en las diap. 6 a 9; marcadores [verificar] y "pendiente" resueltos o retirados de las notas; formato de miles unificado; umbral de 0,86 PIB marcado en la curva de la diap. 13.

Fuera del alcance de la ronda 2 (recomendado si hay tiempo): rehacer las figuras de v1 (diap. 6 a 9) con texto de 18 pt o más; añadir los marcadores de fuentes de exactitud al mapa bidireccional de la diap. 13.
