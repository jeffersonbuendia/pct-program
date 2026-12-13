# Guion de la charla: Procalcitonina en fiebre sin foco en niños, del camino de la evidencia a la implementación

Dr. Jefferson Buendía. 17/12/2026, 30 min, en español, pediatras. Estado: GUION APROBADO por el autor el 13/12/2026 (con las modificaciones indicadas abajo).

Convenciones
- Rutas abreviadas: MS1 = /home/claude/ms/ms1_en_sections.py y /home/claude/ms/code/ms1_outputs/; MS2 = /home/claude/ms/ms2_en_sections.py y /home/claude/ms/code/ms2_outputs/; MS3 = /home/claude/ms/ms3_en_sections.py y /home/claude/ms/code/ms3_outputs/.
- Estado de los manuscritos (13/12/2026): MS1 enviado a BMC Pediatrics y MS2 enviado a Cost Effectiveness and Resource Allocation; ambos con autorización de preprint (decir 'en revisión'). MS3 en preparación para envío (decir 'no publicado'). MS4 sin datos (SISPRO pendiente).
- [verificar] = cifra o dato que no pude rastrear a un archivo local (o solo consta en el encargo). No presentar sin verificar.
- Tono: sobrio. No usar "revolucionario", "imprescindible", "mejora" sin cifra. La PCT se presenta como un componente de una regla, no como una prueba independiente.
- Presupuesto de tiempo total: 30 min (28 de exposición + 2 de preguntas). Tiempos por diapositiva entre paréntesis.

---

## Bloque 0. Apertura (3 min)

### Diapositiva 1. Título (0:30)
Título-mensaje: "Procalcitonina en fiebre sin foco: qué dice la evidencia, qué hacemos en Colombia y cuánto cuesta".
Visual: título, nombre, afiliaciones (Universidad de Antioquia; IETS) [verificar qué afiliaciones quiere mostrar en una charla patrocinada], fecha. Diseño propio, sin plantilla de Thermo Fisher.
Nota del orador: Presento una ruta de tres tramos: lo que sabemos sobre exactitud diagnóstica, lo que ocurre en la práctica colombiana y qué dice la economía. Gran parte de lo que muestro son análisis propios: los manuscritos 1 y 2 están en revisión y el 3 aún no está publicado; lo diré cada vez.
Fuentes: PROJECT.md (fecha, duración, idioma).
Figuras: ninguna.

### Diapositiva 2. Declaración de conflictos de interés (1:00)
Título-mensaje: "Esta charla está patrocinada por Thermo Fisher Scientific; el contenido y las conclusiones son del autor".
Visual: lista corta y legible.
- Patrocinio: esta charla es patrocinada por Thermo Fisher [verificar texto exacto del acuerdo: si cubre honorarios, logística o ambos; si Thermo Fisher revisó o no el contenido].
- Sin vínculos laborales actuales con la industria [confirmado por el autor].
- Vínculo previo a declarar: modelador de economía de la salud para AbbVie (equipo global de HTA, contratista independiente, remoto, mar 2024-mar 2025). No relacionado con procalcitonina [verificar que no hubo trabajo relacionado].
- Los análisis presentados (MS1, MS2, MS3) no recibieron financiación de Thermo Fisher ni de otra entidad; se hicieron desde la Universidad de Antioquia [confirmado por el autor].
- Rol institucional: profesor titular UdeA; asesor metodológico sénior IETS. Las opiniones no representan al IETS [verificar si se desea esta salvedad].
Nota del orador: Declaro primero el patrocinio de Thermo Fisher. La empresa fabrica pruebas de procalcitonina. Por eso voy a mostrar también lo que la prueba no hace y los resultados que dependen de supuestos. Los datos y el análisis son míos y no recibieron financiación de Thermo Fisher.
Fuentes: PROJECT.md ("Declarar patrocinio Thermo Fisher"); memoria del autor para vínculos (no hay archivo de verificación).
Figuras: F0 (diapositiva de texto, sin figura).

### Diapositiva 3. Hoja de ruta y la pregunta (1:00)
Título-mensaje: "Tres preguntas: ¿funciona?, ¿se usa donde debe?, ¿vale lo que cuesta?"
Visual: tres tramos (A evidencia, B implementación, C economía) con un hilo conductor: "evidencia -> práctica -> costo". Una frase de definición: lactante febril sin foco, 0-90 días en MS1; 29-60 días en MS2.
Nota del orador: Fiebre sin foco en lactantes: la mayoría tiene infección viral, pero entre 1% y 2% de los de 29-60 días tiene infección bacteriana invasiva (bacteriemia o meningitis). El problema es identificar a esos pocos sin hospitalizar a todos. Mi pregunta para hoy no es si la PCT es "buena" sino dónde cabe y qué se paga por ello.
Fuentes: MS2 intro (1% a 2% IBI en 29-60 días; bacteriemia 1,1% y meningitis 0,2% en PECARN, Powell) en /home/claude/ms/ms2_en_sections.py, sección 'intro'.
Figuras: F1 (esquema de hoja de ruta).

---

## Bloque A. Evidencia (12 min; 6B nueva, tiempos recortados en 3, 6, 8, 9 y 15)

### Diapositiva 4. Rionegro: la carga local de infección bacteriana grave (1:30)
Título-mensaje: "En una cohorte de Rionegro, casi 3 de cada 10 niños febriles sin foco tenían infección bacteriana grave, sobre todo urinaria".
Visual: 3 cifras grandes: n=137 (0-36 meses); IBG 29,9%; 78% urinaria. Barras: predictores PCR >80 mg/L (OR 2,79) y días de fiebre (OR 2,56).
Nota del orador: Esta es una cohorte hospitalaria local; la prevalencia de 29,9% es alta porque es una población de referencia y definida como IBG (no solo invasiva). La mayoría eran urinarias. La PCR y los días de fiebre se asociaron con IBG. Advierto: es un estudio pequeño y no midió PCT.
Fuentes: Turk Arch Pediatr 2022: n=137, 0-36 meses, 29,9%, 78% urinaria, OR 2,79 y 2,56 [verificar: solo constan en el encargo; la publicación no se localizó en PubMed (deck/guion/inventario_publicaciones.md, fila d); falta DOI/PDF; verificar IC 95%, definición de IBG, año de enrolamiento].
Figuras: F2.

### Diapositiva 5. Rionegro: bacteriemia oculta, incluso en vacunados (1:30)
Título-mensaje: "Seis bacteriemias ocultas (4,4%), incluso en niños vacunados; la PCR no las descartó siempre".
Visual: 6 puntos (pacientes) con PCR (<10 mg/L en 3 de 6) y horas de fiebre (18-48 h en todos). Recuadro destacado: "La cohorte no midió PCT. Esto es una hipótesis, no un hallazgo".
Nota del orador: Seis de 137 niños tuvieron bacteriemia oculta (4,4%), también los vacunados contra neumococo. Tres de los seis tenían PCR menor de 10 mg/L, y todos llevaban entre 18 y 48 horas de fiebre. Lo que sigue es una hipótesis apoyada en literatura: un marcador más precoz podría ayudar; pero en Rionegro no medimos PCT y no puedo decir qué habría pasado. De hecho, la literatura muestra que la PCT también tiene menor sensibilidad con fiebre de pocas horas (siguiente bloque).
Fuentes: Trop Doct 2022 (52(4):543-546): 6 bacteriemias, 4,4% (6/137), 3 de 6 con PCR <10 mg/L, 18-48 h de fiebre [verificar: solo consta en el encargo; el abstract de PubMed no reporta cifras, ver inventario_publicaciones.md fila c]. Apoyo en literatura: MS1 discusión (PCT sola detectó <40% de IBI con fiebre <2 h y 60% tras 12 h, Velasco) en /home/claude/ms/ms1_en_sections.py, 'discussion' [verificar con la fuente primaria; es cifra de un estudio incluido, no propia].
Figuras: F3.

### Diapositiva 6. Manuscrito 1: qué se hizo (0:30)
Título-mensaje: "Actualizamos la revisión de Norman-Bruce: 29 estudios, 15 nuevos, pero sin ninguno de Latinoamérica".
Visual: diagrama PRISMA simplificado (501 registros, 202 cribados, 38 informes, 15 nuevos, 29 en total) y banda de "advertencias": riesgo de sesgo alto en selección en 11 de 15; ninguno de Latinoamérica; Embase no buscado; segundo revisor fue un agente de IA.
Nota del orador: Replicamos la búsqueda de Norman-Bruce desde junio de 2023 hasta diciembre de 2026. La novedad es que no solo agrupamos la PCT sola sino las reglas que la contienen: PECARN, Step-by-Step y la guía AAP 2021. Hay limitaciones: sesgo alto, sin estudios latinoamericanos y está en revisión en BMC Pediatrics (con preprint) y no tiene protocolo registrado.
Fuentes: MS1 results1 (501 registros, 202, 38, 15 nuevos, 29 totales; 11 de 15 sesgo alto en selección; ninguno de Latinoamérica) y methods (sin registro; Embase no buscado; segundo revisor agente de IA) en /home/claude/ms/ms1_en_sections.py. Diagrama: /home/claude/results/PRISMA_PCT_update_v6_en.png.
Figuras: F4 (PRISMA traducido al español, existente en inglés).

### Diapositiva 6B (nueva). Cómo leer sensibilidad y especificidad: 1000 lactantes (2:00)
Título-mensaje: "Sensibilidad: de los enfermos, cuántos detecto. Especificidad: de los sanos, cuántos descarto".
Visual: animación de 1000 lactantes (matriz de iconos) con la regla PECARN: cuántos tienen infección invasiva, cuántos se detectan, cuántos se escapan, cuántos sanos quedan en alto riesgo. Luego F5B: PCT sola frente a regla, lado a lado ("específica pero deja escapar a la mitad" frente a "sensible pero con muchos falsos positivos"). Cohorte hipotética con la prevalencia observada en los estudios incluidos.
Nota del orador: Antes de mostrar los resultados, quiero que todos lean igual estas dos palabras. Tomo 1000 lactantes con la prevalencia de los estudios. La regla detecta casi a todos los enfermos, pero a costa de marcar como alto riesgo a más de la mitad de los sanos. La PCT sola hace lo contrario: casi no da falsos positivos, pero deja escapar a la mitad de los enfermos con infección bacteriana grave. Es la razón de usar la PCT dentro de una regla.
Fuentes: table2_pooled_accuracy.csv (PECARN validación IBI: n=3838, 95 casos, Se 95,2%, Sp 41,6%; PCT >=0,5 SBI: n=904, 142 casos, Se 50,8%, Sp 93,5%); los conteos por 1000 se calculan con la prevalencia de cada fila (cohorte hipotética).
Figuras: F5A (animación GIF/MP4 y 5 paneles), F5B.

### Diapositiva 7. Las reglas con PCT detectan más de 92% de las infecciones invasivas (2:00)
Título-mensaje: "PECARN, Step-by-Step y AAP con PCT: sensibilidad de 92-95% para infección invasiva, con especificidad cercana a 50%".
Visual: forest plot / puntos con IC 95% de sensibilidad y especificidad por regla (IBI): PECARN, Step-by-Step, AAP con PCT. Texto: "La mitad de los no infectados se clasifica como alto riesgo".
Cifras (IBI):
- PECARN validación: k=5, n=3838, 95 casos; Se 95,2% (87,7-98,2); Sp 41,6% (31,6-52,3); sin FIDO Sp 49,9% (47,3-52,4).
- Step-by-Step: k=3, n=3298, 107 casos; Se 92,3% (85,4-96,1); Sp 39,0% (18,7-64,0); sin FIDO Sp 54,3%.
- AAP con PCT: k=2, n=11 857, 319 casos; Se 92,9% (80,8-97,6); Sp 52,8% (41,1-64,2); I2 de especificidad 99%.
Nota del orador: Las tres reglas detectan entre 92% y 95% de las infecciones invasivas. El costo es la especificidad: cerca de la mitad de los lactantes sin infección invasiva queda en alto riesgo. La heterogeneidad es grande y se explica sobre todo por el espectro de pacientes: en FIDO la mayoría tenía aspecto tóxico o foco. Los intervalos son amplios: el límite inferior de AAP con PCT es 80,8%. "Más de 92%" es la estimación puntual, no una garantía.
Fuentes: /home/claude/ms/code/ms1_outputs/table2_pooled_accuracy.csv, filas "PECARN (validation), IBI", "PECARN without FIDO, IBI", "Step-by-Step, IBI", "Step-by-Step without FIDO, IBI", "AAP with PCT, IBI". FIDO y espectro: MS1 discusión.
Figuras: F5.

### Diapositiva 8. La PCT sola no sirve para descartar (1:00)
Título-mensaje: "La PCT sola no descarta infección bacteriana grave: sensibilidad de 51%; dentro de una regla, la sensibilidad mejora".
Visual: dos paneles. (1) PCT >=0,5 ng/mL para SBI: Se 50,8% (31,8-69,6), Sp 93,5% (86,5-97,0), k=2, n=904, 142 casos. (2) Metarregresión: regla con PCT vs PCT sola, OR de sensibilidad 8,4 (2,7-26,2); OR de especificidad 0,11 (0,06-0,20). Nota al pie: PCT sola vs IBI, un estudio (6 IBI): Se 83,3% (36,9-97,7).
Nota del orador: PCT sola es específica pero poco sensible para infección bacteriana grave, en parte porque la infección urinaria eleva menos la PCT que la bacteriemia. Dentro de una regla, la sensibilidad sube, pero la especificidad cae en proporción similar. La metarregresión no era prespecificada y mezcla reglas y estudios muy diferentes; léanla como descripción, no como efecto causal. Para IBI solo hay un estudio nuevo con 6 casos.
Fuentes: table2_pooled_accuracy.csv filas "PCT >=0.5 ng/mL, SBI" y "PCT >0.5 ng/mL, IBI"; /home/claude/ms/code/ms1_outputs/table3_metaregression.csv, filas "multivariable / sensitivity / rule vs PCT alone" (OR 8,36; 2,66-26,22) y "specificity" (OR 0,112; 0,064-0,195). Norman-Bruce (Se 78%, Sp 85% para IBI a 0,5 ng/mL): MS1 intro, sección 'intro' [verificar en el artículo original].
Figuras: F6.

### Diapositiva 9. Edad: la sensibilidad se mantiene, la especificidad no (1:00)
Título-mensaje: "Por edad la sensibilidad es similar; en 8-21 días la especificidad de la guía AAP con PCT cae a 40%".
Visual: barras por edad. PECARN <=28 d: Se 92,9% (83,4-97,2), Sp 42,7%, k=3, n=1443, 66 IBI (4 no detectadas). AAP con PCT: Sp 40,1% (8-21 d), 62,3% (22-28 d), 63,4% (29-60 d); Se 97,1%, 99,1%, 92,4%. Cierre: "Faltan datos de Latinoamérica".
Nota del orador: Los datos por edad provienen de pocas cohortes, con una sola cohorte por estrato en varios casos. En menores de 28 días, 4 de 66 infecciones invasivas fueron clasificadas como bajo riesgo: es un punto a discutir con la familia, no a ignorar. En 8-21 días la guía ya recomienda evaluación completa, así que la consecuencia práctica es pequeña.
Fuentes: table2_pooled_accuracy.csv filas "PECARN, <=28 days, IBI", "AAP with PCT, 8-21 d, IBI", "AAP with PCT, 22-28 d, IBI", "AAP with PCT, 29-60 d, IBI". "4 de 66": MS1 discusión (/home/claude/ms/ms1_en_sections.py). Sensibilidades por edad AAP con PCT: MS1 results2 (97,1%, 99,1%, 92,4%).
Figuras: F7.

---

## Bloque B. Implementación (7 min)

### Diapositiva 10. El uso de PCT en niños colombianos crece de forma sostenida (1:30)
Título-mensaje: "De 9 personas en 2015 a 6998 en 2025: el uso de PCT en niños se multiplicó, con un salto en 2022".
Visual: serie de personas con PCT por año (2015: 9; 2019: 229; 2024: 2018; 2025: 6998). Sombrear 2025 con la etiqueta "posible artefacto de reporte". Marcar la línea 2022. Total del periodo: 13 156 personas (0-17 años, sin fiebre inespecífica R50).
Nota del orador: Estos son datos administrativos nacionales (RIPS/SISPRO), personas con una PCT registrada. Atención: 2025 aporta 53,2% del total y coincidió con un aumento de los denominadores en casi todos los grupos, por lo que puede reflejar cambios de reporte. Por eso el análisis de tendencia anualizada llega hasta 2024.
Fuentes: MS3 results: 9 (2015), 229 (2019), 2018 (2024), 6998 (2025), 13 156 total, 53,2% en 2025, en /home/claude/ms/ms3_en_sections.py, 'results'. [verificar: no hay CSV local con conteos anuales totales; las cifras provienen del texto del manuscrito; contrastar con /home/claude/ms/code/rips_pct_long_v3.csv antes de mostrar].
Figuras: F8.

### Diapositiva 11. El salto de 2022 ocurrió en todas las indicaciones a la vez (1:30)
Título-mensaje: "En 2022 las tasas de uso subieron simultáneamente en diagnósticos de alta, intermedia y baja pertinencia".
Visual: tasas por 1000 atendidos, por nivel (escala logarítmica), 2015-2024; 2022 resaltado.
- Alta pertinencia: 5,48 (2021) -> 14,91 (2022) -> 26,29 (2024)
- Intermedia: 0,26 -> 1,53 -> 2,41
- Bronquiolitis (valor bajo): 0,44 -> 2,45 -> 4,37
APC 2015-2024: 42,6% (29,6-56,9) alta; 70,1% (55,7-85,9) intermedia; 73,0% (55,7-92,2) bronquiolitis.
Nota del orador: El patrón común sugiere que el cambio no es una decisión clínica específica de una indicación sino algo que afecta a todas por igual. Qué lo causó no lo sabemos. La pandemia no explica el cambio: el modelo segmentado en 2020 no mostró cambio de nivel ni pendiente. No hemos probado formalmente un quiebre en 2022.
Fuentes: /home/claude/ms/code/ms3_outputs/table2_rates.csv (2021, 2022, 2024) y /home/claude/ms/code/ms3_outputs/apc.csv (filas High, Intermediate, Low value). Segmentado 2020: MS3 results (RR de nivel 0,63 [0,32-1,24]; pendiente 1,05 [0,83-1,34]). Quiebre 2022 no probado: sin análisis local [verificar si se hará un análisis de punto de cambio antes de la charla].
Figuras: F9 (tasas por nivel; se puede reutilizar /home/claude/results/rips_fig1_appropriateness_en.png, panel a, traducido).

### Diapositiva 12. ¿Dónde se usa? Mucho volumen en bronquiolitis, pero por paciente se pide más en infecciones graves (1:30)
Título-mensaje: "Entre 14% y 32% de las PCT se asocia a bronquiolitis o IRA baja; por niño atendido, la prueba se pide unas 6 veces más en infecciones graves".
Visual: barras por diagnóstico (neumonía, bronquiolitis/IRA baja, ITU, sepsis, meningitis, osteomielitis, artritis séptica; cifras de table1_by_group.csv, 2015-2025) y, al lado, tasas 2024 por 1000 atendidos: alta plausibilidad 26,3; intermedia 2,4; bronquiolitis/IRA baja 2,5-4,4 según el numerador. Destacar: razón de tasas 0,17 (0,10 si solo menores de 1 año).
Nota del orador: Mucha PCT cae en bronquiolitis porque muchísimos niños se atienden con ese diagnóstico, no porque se pida más en cada uno. Por niño atendido, en 2024 se pidió unas 6 veces más en diagnósticos de alta plausibilidad. Entre 14% y 32% de las PCT se asocia a bronquiolitis o IRA baja, según cómo se defina. Aun así, la guía de bronquiolitis no aconseja análisis de sangre de rutina; por eso lo llamo uso potencialmente de bajo valor y no de bajo valor: el diagnóstico se registra a menudo después de pedir la prueba. Se excluyó R50: estos datos no muestran el uso en lactantes febriles sin foco.
Fuentes: MS3 v4 (ms3/MS3_v4.docx, Results; ms3/outputs_v4/); table1_by_group.csv; rangos y razón de tasas: ms3/outputs_v4/ [verificar contra los CSV antes de mostrar]. MS3 aún no está enviado: decir "no publicado".
Figuras: F10 (rehacer con cifras 2015-2024 y tasas 2024).

### Diapositiva 13. Por qué se pide más: lo que muestran los datos y lo que es hipótesis (1:00)
Título-mensaje: "Los datos muestran un aumento generalizado con un escalón en 2022; las causas son hipótesis".
Visual: dos columnas.
Lo que muestran los datos: aumento sostenido 2015-2024; escalón en 2022 en todos los grupos, mayor en respiratorios (x5,6 a x5,9 en tasas) que en alta plausibilidad (x2,7); la razón de tasas pasa de 0,05 (2015-2021) a 0,16-0,18 (desde 2022); 2025 coincide con denominadores que se duplican.
Hipótesis no comprobadas: disponibilidad del test (99,1% de ensayos automatizados); guías (AAP 2021, Step-by-Step) en lactantes: en fiebre sin foco el salto fue solo x2,7, lo que pesa en contra de esta explicación; cambios de reporte o facturación; la facturación electrónica (Res. 2275/2023) explicaría 2025, no 2022; práctica defensiva.
Nota del orador: Izquierda, resultados; derecha, explicaciones posibles. Una guía de 2021 sobre lactantes no explica por sí sola un salto mayor en enfermedades respiratorias de niños mayores. La disponibilidad del test encaja mejor, pero no la hemos medido. Por eso necesitamos el estudio de la diapositiva siguiente.
Fuentes: MS3 v4 (Results y Discussion); R2: ms3/review_R2.md. Res. 2275/2023: pendiente de verificar en el texto oficial [verificar].
Figuras: F11 (cuadro de dos columnas, a rehacer).

### Diapositiva 14. Manuscrito 4 (en curso): ¿cambió la guía AAP 2021 el uso de PCT en lactantes? (1:00)
Título-mensaje: "Estudio en curso: un experimento natural alrededor de la guía AAP 2021, todavía sin resultados".
Visual: esquema de diferencias en diferencias. Pregunta: ¿el uso de PCT en lactantes de 8-60 días cambió tras la guía AAP 2021 en comparación con grupos de control? Diseño: DiD con grupo expuesto (lactantes 8-60 días) y control negativo (bronquiolitis, que la guía excluye); requiere datos mensuales con edad fina (pendientes de SISPRO). Recuadro rojo: "Sin datos ni resultados todavía".
Nota del orador: No tengo resultados. Con los datos anuales actuales el estudio no es identificable; por eso pedimos el cubo mensual con edad fina. Presento la pregunta y el diseño para mostrar cómo se pondría a prueba una de las hipótesis de la diapositiva anterior. Un resultado nulo también sería informativo.
Fuentes: PROJECT.md; ms4/plan_analisis.md (T3: la guía cubre 8-60 días y excluye bronquiolitis; potencia limitada: solo se detectarían efectos de 2 veces o más) [verificar texto completo de la guía en publications.aap.org].
Figuras: F12 (esquema DiD ilustrativo, sin datos; rotular "ilustrativo").

---

## Bloque C. Economía (8 min)

### Diapositiva 15. Los primeros modelos económicos (1:00)
Título-mensaje: "Dos modelos colombianos previos llegaron a conclusiones distintas, según el comparador y la prevalencia".
Visual: tabla de dos filas.
- Biomédica 2016: árbol de decisión, 10 000 niños hipotéticos, 4 estrategias. Rochester + PCR más costo-efectiva (USD 784 por caso correctamente diagnosticado; Rochester + PCT 839; observación 1116; Rochester 1193). Con probabilidad de IBG <=14% la preferida fue la observación.
- BMC Pediatr 2022: Monte Carlo, 10 000, tercer pagador. Detección correcta: PCT 79%, PCR 75%, Rochester 68%. Costo por paciente: PCT USD 645, PCR 653, Rochester 804; PCT domina.
Nota del orador: Estos modelos son míos, y los resultados no coinciden por una razón: el segundo evaluó PCT frente a PCR con otros supuestos de precio y exactitud; no son modelos hechos con las reglas actuales. Ambos usan "casos correctamente diagnosticados" y no años de vida. Hay que leerlos como antecedentes, no como la respuesta.
Fuentes: /home/claude/pct-program/deck/guion/inventario_publicaciones.md filas (a) y (b) (T1; datos del abstract en PubMed) [verificar: IC 95% invertidos en el abstract de BMC Pediatr; discrepancia de edad en Biomédica (<2 años vs 1-3 meses)]. La explicación de por qué difieren es mi inferencia, no consta en las fuentes [verificar con el autor].
Figuras: F13.

### Diapositiva 16. Manuscrito 2: costo-utilidad de seis estrategias (29-60 días) (2:00)
Título-mensaje: "En el modelo, la guía AAP con PCT fue la estrategia menos costosa: USD 554 por lactante".
Visual: tabla del caso base.
| Estrategia | Costo USD | Perdidas por 1000 | Admitidos por 1000 | ICER USD/AVAC |
| AAP con PCT | 554 | 2,37 | 459 | referencia |
| Step-by-Step | 582 | 2,07 | 468 | dominada |
| Rochester | 584 | 4,60 | 562 | dominada |
| PECARN | 590 | 1,38 | 512 | 91 951 |
| AAP con PCR | 609 | 0,95 | 574 | 118 700 |
| Tratar a todos | 889 | 0,00 | 1000 | 828 891 |
Umbral: USD 8654 por AVAC. Menos de 1% de diferencia en AVAC entre estrategias; se anota "perdidas" = infecciones invasivas no detectadas por 1000.
Nota del orador: El modelo favorece la guía AAP con PCT porque tiene mejor especificidad y por tanto menos ingresos, no porque detecte más. De hecho detecta menos infecciones invasivas que PECARN o AAP con PCR: 2,4 perdidas por 1000 frente a 1,4 y 0,95. Las estrategias más sensibles cuestan más de diez veces el umbral por AVAC. En 22-28 días, AAP con PCT domina todas excepto tratar a todos. Es un modelo, con datos de exactitud de pocas cohortes.
Fuentes: /home/claude/ms/code/ms2_outputs/table2_base_case.csv; 22-28 d: /home/claude/ms/code/ms2_outputs/table2_subgroup_22_28.csv (USD 530; perdidas 0,34 vs 1,22 PECARN y 1,93 AAP con PCR). Umbral USD 8654, 5% descuento: MS2 abstract (/home/claude/ms/ms2_en_sections.py). "Más de diez veces el umbral": MS2 discusión (91 951 y 118 700 contra 8654, cálculo directo).
Figuras: F14.

### Diapositiva 17. La conclusión depende de un supuesto: la especificidad de dos rutas AAP (2:30)
Título-mensaje: "AAP con PCT es la óptima en 32 de 36 escenarios y 85,2% de simulaciones, pero depende de la especificidad".
Visual: tres elementos. (1) 32/36 escenarios; 85,2% de 3000 simulaciones (PECARN 5,1%, AAP con PCR 4,7%). (2) Mapa bidireccional: AAP con PCT preferida si su especificidad supera la de AAP con PCR en unos 4-5 puntos porcentuales; con cohortes únicas (Velasco y Montreal), la PCR fue óptima. (3) Precio de PCT: preferida hasta USD 97,03 (2,1 veces el actual). Curva de aceptabilidad: probabilidad de 81% a 1 vez el PIB per cápita y 39% a 3 veces.
Nota del orador: Pidan la letra pequeña. La ventaja depende de que la especificidad de la ruta con PCT sea mayor que la de la ruta con PCR, y esa diferencia viene de un único estudio que comparó ambas en los mismos lactantes (REVISE II: 63,4% vs 36,7% a 29-60 días); en la cohorte de Montreal la ruta con PCR tuvo 50,7%. Con otros insumos gana la PCR. Hace falta un estudio comparativo directo prospectivo; el valor esperado de información perfecta es bajo (USD 1,54 por lactante), lo que dice que la decisión errónea costaría poco. No deben decir "la PCT es costo-efectiva" en general: solo dentro de la ruta AAP y en este modelo.
Fuentes: MS2 abstract y results (/home/claude/ms/ms2_en_sections.py): 32/36, 85,2%, 5,1%, 4,7%, 2,1 veces/USD 97,03, 81% a 39%, EVPI USD 1,54, 4-5 puntos porcentuales. Cifras REVISE II y Montreal: MS2 discusión y MS1 discusión (Montreal 50,7%; 63,4% vs 36,7%). Datos de apoyo: /home/claude/ms/code/ms2_outputs/tableS2_scenarios.csv, fig3_ceac.csv, fig2_two_way_optimal_index.csv, psa_draws.csv [verificar los 36 escenarios contando la tabla antes de mostrar].
Figuras: F15 (mapa bidireccional y CEAC, traducidos).

---

## Bloque D. Cierre (1 min de exposición + preguntas)

### Diapositiva 18. Mensajes finales y límites (1:00 + 2:00 preguntas)
Título-mensaje: "Qué se puede decir hoy, y qué no".
Visual: dos columnas.
Se puede decir: (1) las reglas con PCT detectan más de 92% de IBI con especificidad cercana a 50%, sin regla la PCT sola no descarta infección bacteriana grave; (2) el uso de PCT crece rápido en Colombia; entre 14% y 32% se asocia a bronquiolitis o IRA baja, pero por niño atendido se pide más en infecciones graves; (3) en un modelo, la guía AAP con PCT es menos costosa, pero el resultado depende de un supuesto de especificidad.
No se puede decir: que la PCT habría detectado las bacteriemias de Rionegro; que la guía AAP 2021 causó el aumento; que el aumento de 2025 sea real; que el uso en bronquiolitis sea inapropiado en cada caso; que la PCT sea costo-efectiva fuera de la ruta AAP.
Siguiente paso: estudio comparativo directo de ambas rutas AAP (prospectivo, en Latinoamérica) y manuscrito 4.
Nota del orador: Cierro con lo que cambia en la consulta: usar la PCT como parte de una ruta validada, con resultado rápido y seguimiento asegurado, y no como prueba aislada ni en bronquiolitis sin indicación. Declaro de nuevo que esto fue una charla patrocinada y que los límites están en las diapositivas.
Fuentes: síntesis de diapositivas 5, 7-8, 10-13, 16-17.
Figuras: F16 (cuadro de dos columnas).

---

## Lista de figuras a producir (T3/figuras; carpeta /home/claude/pct-program/deck/figuras/)

Todas en español, estilo sobrio, sin sello visual de IA, colores accesibles; fuentes de datos en la columna 3.

| ID | Diap. | Fuente de datos | Observaciones |
|----|-------|-----------------|---------------|
| F1 | 3 | ninguna | Hoja de ruta de tres tramos |
| F2 | 4 | Turk Arch Pediatr 2022 [verificar] | Cifras grandes y barras de OR (2,79; 2,56) con IC [verificar] |
| F3 | 5 | Trop Doct 2022 [verificar] | Puntos de 6 pacientes: PCR y horas de fiebre [verificar datos individuales; si no hay datos por paciente, usar solo texto] |
| F4 | 6 | /home/claude/results/PRISMA_PCT_update_v6_en.png | Traducir al español |
| F5 | 7 | /home/claude/ms/code/ms1_outputs/table2_pooled_accuracy.csv | Puntos con IC; /home/claude/ms/code/forest_IBI_en.png como referencia |
| F6 | 8 | table2_pooled_accuracy.csv; table3_metaregression.csv | Dos paneles |
| F7 | 9 | table2_pooled_accuracy.csv (filas por edad) | Barras de Se y Sp por edad |
| F8 | 10 | MS3 texto; /home/claude/ms/code/rips_pct_long_v3.csv [verificar] | Serie anual con 2025 sombreado |
| F9 | 11 | /home/claude/ms/code/ms3_outputs/table2_rates.csv; apc.csv | Escala log; 2022 resaltado |
| F10 | 12 | /home/claude/ms/code/ms3_outputs/table1_by_group.csv | Barras por diagnóstico |
| F11 | 13 | ninguna | Cuadro de dos columnas (datos vs hipótesis) |
| F12 | 14 | ninguna | Esquema DiD ilustrativo, rotulado "sin datos" |
| F13 | 15 | inventario_publicaciones.md filas (a),(b) | Tabla |
| F14 | 16 | /home/claude/ms/code/ms2_outputs/table2_base_case.csv | Tabla o plano costo-efectividad |
| F15 | 17 | ms2_outputs/fig2_two_way_optimal_index.csv, fig3_ceac.csv; figuras existentes /home/claude/results/cua_fig2_twoway_en.png, cua_fig3_ceac_en.png | Traducir |
| F16 | 18 | ninguna | Cuadro de dos columnas |

## Pendientes de verificación antes del 15/12 (resumen)
1. Turk Arch Pediatr 2022 y Trop Doct 2022: todas las cifras de Rionegro solo constan en el encargo; no hay PDF ni PubMed para el primero (inventario, T1).
2. Texto exacto del patrocinio de Thermo Fisher y si financió algún análisis.
3. Conteos anuales de MS3 (2015, 2019, 2024, 2025) contra rips_pct_long_v3.csv; no hay CSV de totales en ms3_outputs.
4. Quiebre de 2022 no probado formalmente.
5. Fecha y alcance de la guía AAP 2021 (T3).
6. Norman-Bruce Se 78% y Sp 85% vienen del texto de MS1, no del artículo.
7. MS1 y MS2 están en revisión (preprint autorizado): decir "en revisión". MS3 no publicado.
