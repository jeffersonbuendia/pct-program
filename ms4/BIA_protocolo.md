# Manuscrito 4 (nuevo): Análisis de impacto presupuestal de implementar la ruta AAP 2021 con procalcitonina para lactantes febriles de 29-60 días en Colombia

Protocolo v0.1 (13/12/2026). Tarea T5. Estado: borrador para decisión del autor. No contiene resultados: las cifras de MS2 se citan solo para dimensionar y deben recalcularse (ver 2.6).

Nota de numeración: el antiguo MS4 (diferencias en diferencias sobre la guía AAP 2021) pasa a ser MS5, en espera del cubo SISPRO con mes y edad fina.

---

## 0. Resumen del protocolo

| Elemento | Decisión propuesta |
|---|---|
| Pregunta | ¿Cuál es el impacto anual sobre el presupuesto del SGSSS (UPC/ADRES) de adoptar la ruta AAP 2021 con procalcitonina (PCT) para lactantes febriles de 29-60 días con buen aspecto, frente a la práctica actual, y qué consecuencias clínicas acompañan ese impacto? |
| Marco metodológico | ISPOR BIA Good Practice II (1), manual IETS de AIP (2), ISPOR 2007 (3); CHEERS 2022 solo en los ítems que aplican (4) |
| Perspectiva | Tercer pagador: SGSSS (recursos de la UPC y ADRES) |
| Horizonte | 1, 3 y 5 años (2027-2031); años 1-3 como horizonte principal según IETS (2), año 5 como extensión |
| Descuento | Ninguno (1) |
| Moneda | Pesos colombianos (COP) constantes de 2026; USD a la TRM usada en MS2 (COP 3468,37/USD) solo como referencia |
| Modelo | Calculadora de costos por cohortes anuales incidentes (cost calculator), alimentada por el árbol de decisión de MS2 con costos sin descontar |
| Población | Lactantes de 29-60 días, a término, con buen aspecto, que consultan por fiebre ≥38 °C en el SGSSS |
| Escenario actual | Mezcla de estrategias desconocida: tres mezclas de referencia + acotamiento con RIPS + consulta estructurada a expertos |
| Escenario nuevo | Captura gradual de AAP-PCT; escenario alterno con AAP-PCR (y mixto) |
| Desenlaces acompañantes | Ingresos, punciones lumbares, días-cama, días de antibiótico, IBI no detectadas, muertes y secuelas, por año y por 1000 lactantes |

---

## 1. Pregunta, perspectiva, horizonte y población

### 1.1 Pregunta de decisión (formato PICO-presupuestal)

- **Población:** lactantes de 29-60 días con fiebre ≥38 °C, a término, con buen aspecto, sin enfermedad crónica, atendidos en el SGSSS (la misma población de MS2 y del algoritmo 29-60 días de la guía AAP 2021 (5)).
- **Intervención:** ruta AAP 2021 con PCT como marcador inflamatorio (hemograma con RAN, uroanálisis, hemocultivo, PCT; los mismos componentes que MS2).
- **Comparador:** la práctica actual en Colombia (mezcla de estrategias; ver 1.5).
- **Desenlace principal:** diferencia de gasto anual del pagador (escenario nuevo − escenario actual), por año y acumulada; valores positivos = esfuerzo financiero, negativos = ahorro, siguiendo la convención del manual IETS (2).
- **Desenlaces acompañantes obligatorios:** ver sección 3.

Pregunta secundaria (recomendada, ver auditoría): impacto presupuestal de AAP-PCT frente a AAP-PCR, porque esa es la decisión real de un pagador que ya adoptó la guía AAP: pagar PCT o pagar PCR.

### 1.2 Perspectiva

Tercer pagador: SGSSS, con costos financiados por la UPC (régimen contributivo y subsidiado) y, si procede, ADRES. El manual IETS de AIP fija la perspectiva del tercer pagador (SGSSS) y permite adaptarla al asegurador o al prestador (2). Se excluyen costos de bolsillo, transporte y productividad.

Acción del autor: verificar si el procedimiento PCT (CUPS 906841 / 906847, los códigos usados en MS3) está financiado con la UPC en la resolución vigente de procedimientos del plan de beneficios. Si no lo está, el impacto recae en un mecanismo distinto (presupuestos máximos/ADRES) y el texto debe decirlo. No se encontró en esta tarea la resolución vigente; no se cita.

### 1.3 Horizonte

- Principal: 1 y 3 años. El manual IETS recomienda por lo general un horizonte de uno a tres años, considerando cambios de población y costos en cada año (2).
- Extensión: 5 años, solicitada por el autor; se presenta como análisis complementario, porque la incertidumbre sobre captura y precios crece con el horizonte.
- Año 1 = 2027. Cada año entra una cohorte nueva de lactantes elegibles; los costos de secuelas de las cohortes previas se arrastran dentro del horizonte (ver 1.7).

### 1.4 Población elegible: estimación con datos disponibles

Estructura multiplicativa (embudo), con cada factor como parámetro con distribución:

N_elegible(año t) = Nacimientos(t) × p_término × p_fiebre_29-60 × p_consulta × p_buen_aspecto × p_SGSSS

| Factor | Fuente verificable existente | Estado | Supuesto a declarar |
|---|---|---|---|
| Nacimientos | DANE, Estadísticas Vitales: 453.901 nacimientos en 2024 (definitivo) y 433.678 en 2025 (preliminar), una caída de 4,5% (6) | Verificado en esta tarea | Proyección 2027-2031: tendencia lineal o log-lineal de 2015-2025, o proyecciones DANE si existen; escenario de caída sostenida |
| p_término | Microdatos de nacimientos DANE (variable tiempo de gestación) | Disponible, no extraído | Excluir <37 semanas, como MS2 y la guía AAP |
| p_fiebre_29-60 (incidencia acumulada de fiebre ≥38 °C entre los días 29 y 60) | No se encontró en esta búsqueda una cifra poblacional verificable; existen cohortes de nacimiento de países de ingreso alto | **Brecha principal** | Tarea de agente: revisión dirigida (cohortes de nacimiento y registros poblacionales); no usar cifra de memoria |
| p_consulta (fracción de febriles que consulta en un servicio con capacidad de laboratorio) | Sin fuente colombiana | Brecha | Juicio de expertos + rango amplio |
| p_buen_aspecto | Cohortes de validación de MS2 (fracción de mal aspecto excluida) | Disponible en literatura de MS2 | Tomar de las cohortes ya usadas en MS2 |
| p_SGSSS (afiliación) | BDUA/ADRES | Disponible públicamente | El manual IETS recomienda la BDUA para la población total y el crecimiento DANE para los años siguientes (2) |

**Triangulación con RIPS (datos agregados, <1 año y 1-17 años):** el cubo usado en MS3 permite un control de orden de magnitud, no una estimación directa:
- Personas <1 año atendidas por IVU, sepsis, fiebre no especificada (R50) por año (denominadores de MS3).
- Para pasar de <1 año a 29-60 días se requiere una fracción por edad tomada de la literatura (distribución por edad de la fiebre en el primer año) o del cubo con edad fina (MS5, pendiente).
- Regla de validez aparente: N_elegible del embudo debe ser compatible con los atendidos <1 año en RIPS × fracción 29-60 días. Si difieren en más de un factor de 2, se reporta y se usa como escenario.

Resultado esperado del embudo: no un número sino un rango (escenarios bajo-central-alto) que entra en el análisis de escenarios y en el probabilístico.

### 1.5 Escenario actual (mezcla de estrategias hoy en Colombia)

No hay datos sobre qué estrategia se usa hoy. Tres vías complementarias, en orden de prioridad:

1. **Mezclas de referencia (obligatorias, sin datos nuevos):**
   - A "conservadora/hospitalaria": predominio de tratar a todos (ingreso + punción lumbar + antibiótico) con fracción de Rochester o criterios locales.
   - B "intermedia": mezcla de Rochester, tratar a todos y rutas basadas en PCR (aproximadas con AAP-PCR).
   - C "moderna": predominio de rutas tipo AAP-PCR o PECARN.
   Cada mezcla se define como un vector de participaciones que suma 1 sobre las 6 estrategias de MS2.
2. **Acotamiento con RIPS:** la PCT registrada en lactantes <1 año con fiebre es muy baja (del orden de decenas a pocos centenares de personas por año en el cubo de MS3, sumando estratos), frente a cientos de miles de nacimientos. Esto acota la participación actual de estrategias basadas en PCT (Step-by-Step, PECARN, AAP-PCT) cerca de cero, con la salvedad de subregistro de procedimientos de laboratorio en RIPS. RIPS no permite separar las demás estrategias.
3. **Consulta estructurada a expertos:** el manual IETS construye las participaciones de mercado mediante consulta a expertos (2). Propuesta: Delphi modificado de 2 rondas o encuesta breve a jefes de urgencias pediátricas de IPS de distinta complejidad y región (n objetivo 20-40), preguntando por la proporción de lactantes de 29-60 días con buen aspecto que reciben punción lumbar, ingreso y antibiótico empírico, y qué marcador usan. Requiere aval de comité de ética (riesgo mínimo) y tiempo; es el único insumo genuinamente nuevo del manuscrito.

### 1.6 Escenario nuevo: captura de AAP-PCT

- Captura gradual (participación de AAP-PCT en el año 1/2/3/5): lenta 10/20/30/40%; media 20/40/50/60%; rápida 40/60/70/80%. Rangos a validar con expertos; ninguno es dato.
- **Origen de la cuota capturada:** proporcional a la mezcla actual (supuesto de desplazamiento proporcional) en el caso base; escenarios de desplazamiento preferente de tratar a todos o de rutas PCR. El manual IETS ilustra desplazamiento de las tecnologías actuales y mercado compartido (2).
- **Restricción de acceso:** fracción de IPS con capacidad de PCT; en IPS sin PCT la guía permite PCR. Escenario mixto: AAP-PCT donde hay PCT, AAP-PCR donde no.

### 1.7 Costos incluidos

Todos los costos de MS2 (tarifas SOAT 2026, microcosteo), recalculados sin descuento y asignados al año en que ocurren:

| Componente | Fuente en MS2 | Tratamiento en el BIA |
|---|---|---|
| Consulta de urgencias y pruebas iniciales (hemograma, uroanálisis, hemocultivo, PCT o PCR) | SOAT 2026; PCT COP 162.000 | Año de la consulta |
| Episodio falso positivo (ingreso, punción lumbar, antibiótico empírico hasta cultivos negativos) | ep_fp | Año de la consulta |
| Bacteriemia tratada a tiempo; meningitis | ep_bact, ep_men | Año de la consulta |
| Infección no detectada (reconsulta, estudio repetido, estancia adicional) | ep_return + estancia adicional | Año de la consulta |
| Seguimiento de verdaderos negativos | SOAT fu | Año de la consulta |
| Secuelas de meningitis (costos anuales) | SEQ_ANNUAL (incluye un componente no médico) | Sin descontar, solo los años que caen dentro del horizonte; **excluir el componente no médico** (COP 2.093.238/año en secuelas graves) porque no lo paga el SGSSS |

Precio y ajuste:
- Año de precios: 2026 (como MS2). Si el autor decide actualizar al año de publicación, usar el IPC del DANE, como indica el manual IETS (2).
- Sin descuento: Sullivan et al. recomiendan presentar el BIA sin descontar como flujo de gasto por año (1).
- TRM: solo para la versión en USD; mantener COP como unidad principal porque el decisor es colombiano.
- Sensibilidad de tarifas: SOAT vs ISS 2001 + 30%, la aproximación que propone el manual IETS para procedimientos cuando no hay datos de aseguradoras (2), y precio PCT ±40% (rango de MS2).

---

## 2. Incertidumbre

### 2.1 Análisis de escenarios (principal, como recomienda ISPOR (1))
Matriz factorial reducida: 3 mezclas actuales (A/B/C) × 3 capturas × 3 tamaños de población × 2 escenarios de especificidad (abajo). Presentar como tabla y como gráfico de "abanico" del impacto acumulado a 3 años.

### 2.2 Supuesto crítico: especificidad de las rutas AAP
- En MS2 el parámetro más influyente fue la especificidad de AAP-PCT (0,388-0,706) y de AAP-PCR (0,305-0,576), y la conclusión cambia con estudios individuales (tabla S2 de MS2: en "Single cohorts: AAP-PCT Velasco, AAP-CRP Montreal" la óptima pasa a AAP-PCR).
- En el BIA, la especificidad determina los ingresos por falsos positivos, que son el principal componente de costo. Obligatorio: repetir todo el BIA con (a) especificidades combinadas (caso base de MS2), (b) REVISE II cabeza a cabeza 29-60 días, (c) cohortes individuales. Reportar si el signo del impacto AAP-PCT vs AAP-PCR cambia.

### 2.3 Análisis univariado
Tornado sobre el impacto acumulado a 3 años: población elegible (cada factor del embudo), participaciones actuales, velocidad de captura, precio PCT, especificidad/sensibilidad AAP-PCT y AAP-PCR, estancia de falsos positivos, prevalencia de IBI, tarifa de cama.

### 2.4 Análisis probabilístico
- **Advertencia técnica:** `psa_draws.csv` de MS2 no se puede reutilizar tal cual. Contiene costos por lactante de por vida descontados al 5% (incluyen el valor presente de secuelas) y no guarda los parámetros de cada simulación. Para el BIA hay que regenerar las 3000 simulaciones con la misma semilla (20261208) y la misma función `psa()`, guardando por simulación: parámetros, costos de episodio sin descontar por componente, desenlaces por 1000. Así se conserva la coherencia con MS2 sin heredar el descuento.
- Sobre esas simulaciones se añaden distribuciones para población (lognormal o triangular por factor) y participaciones (Dirichlet sobre la mezcla actual, centrada en la mezcla de expertos).
- Reportar mediana e intervalo del 95% del impacto anual y acumulado, y probabilidad de ahorro.

### 2.5 Validación
Validez aparente con 2-3 decisores (EPS/ADRES/IETS), verificación del cálculo con doble implementación (Python y hoja de cálculo), y comparación del gasto total del escenario actual con un orden de magnitud independiente (atenciones <1 año por IVU/sepsis/fiebre en RIPS × costo medio).

### 2.6 Coherencia con MS2
Por lactante (MS2, valores descontados de por vida, solo para dimensionar): AAP-PCT USD 554,05; Step-by-Step 582,20; Rochester 584,19; PECARN 589,90; AAP-PCR 609,15; tratar a todos 889,15. Las diferencias frente a AAP-PCT son de USD 28-55 salvo tratar a todos (USD 335). Consecuencia: el ahorro del BIA lo determinará casi por completo la fracción de tratar a todos en la mezcla actual, no el precio de la PCT. Esto debe decirse en el resumen.

---

## 3. Desenlaces no monetarios que acompañan al BIA

Ningún resultado de ahorro se presenta sin su costo clínico. Tabla obligatoria por año (y acumulada), escenario actual vs nuevo y diferencia:

| Desenlace | Fuente (MS2 por 1000) |
|---|---|
| Ingresos hospitalarios (n) y evitados | admitted_per_1000 (AAP-PCT 459; PECARN 512; AAP-PCR 574; tratar a todos 1000) |
| Días-cama pediátrica (y camas-año equivalentes = días/365) | ingresos × estancia (FP 4 d; bacteriemia 7 d; meningitis 21 d) |
| Punciones lumbares | derivado del árbol |
| Días de tratamiento antibiótico | derivado del árbol (3 dosis/día × días) |
| **IBI no detectadas** (n por año y por 1000) | missed_per_1000 (AAP-PCT 2,37; PECARN 1,38; AAP-PCR 0,95; tratar a todos 0) |
| Muertes y secuelas graves atribuibles al retraso | deaths_per_1000 y rama de meningitis tardía |
| Indicador de compromiso | Ahorro por IBI adicional no detectada (COP ahorrados / IBI adicionales perdidas) y por ingreso evitado |

Formato recomendado: una "tabla de consecuencias" de una página, en la línea del formato de resultados para decisores que propone ISPOR (1).

---

## 4. Estructura del manuscrito, revista y novedad

### 4.1 Estructura (máx. 3500 palabras, 3 tablas, 2 figuras)
1. Introducción: guía AAP 2021 (5), MS2 (costo-utilidad), brecha: ningún decisor colombiano conoce el gasto total ni la carga clínica de adoptar la ruta.
2. Métodos: marco ISPOR/IETS; población (embudo); mezcla actual (expertos + RIPS); captura; costos sin descontar; incertidumbre. Lista de verificación ISPOR BIA como suplemento; CHEERS 2022 solo para los ítems pertinentes (perspectiva, costos, moneda, incertidumbre, conflictos) (4).
3. Resultados: tabla 1 insumos; tabla 2 impacto por año 1-3-5 (y USD); tabla 3 consecuencias clínicas; figura 1 escenarios/abanico; figura 2 tornado.
4. Discusión: dependencia de la especificidad; mezcla actual; capacidad de laboratorio; lo que no responde el BIA (eficiencia: ver MS2).
5. Suplemento: código, embudo, cuestionario a expertos, PSA.

### 4.2 Revista candidata (orden recomendado)
1. **Value in Health Regional Issues:** publica BIA latinoamericanos y es la audiencia natural (ISPOR, decisores regionales).
2. **PharmacoEconomics Open:** acepta BIA; exige que el análisis sea autónomo y replicable.
3. **BMC Health Services Research:** útil si se enfatiza la encuesta de práctica actual y la capacidad hospitalaria.
4. Cost Effectiveness and Resource Allocation: no recomendada mientras MS2 esté en revisión allí (riesgo de verse como fragmentación ante el mismo editor).

### 4.3 Novedad frente a MS2
- MS2 responde "¿vale la pena por AVAC?"; el BIA responde "¿cuánto cuesta y qué pasa clínicamente en el país en 1-3-5 años?".
- Datos nuevos: población elegible nacional y mezcla actual estimada por expertos (si se hace la consulta).
- Desenlaces a escala de sistema: camas, antibióticos e IBI perdidas por año.
- Sin la consulta a expertos, la novedad se reduce a multiplicar MS2 por un N incierto.

---

## 5. Auditoría honesta

### 5.1 Qué tan defendible es
Metodológicamente estándar y fácil de ejecutar. Defendible como análisis complementario, pero débil como contribución independiente si se hace solo con los insumos actuales.

### 5.2 Qué lo debilita
1. **Hereda la dependencia de MS2:** la especificidad de las rutas AAP proviene de pocos estudios y la comparación AAP-PCT vs AAP-PCR depende de un solo estudio cabeza a cabeza. Si MS2 cambia en revisión, el BIA cambia.
2. **Mezcla actual desconocida:** el resultado está dominado por la fracción de tratar a todos en la práctica actual, que nadie ha medido en Colombia. Sin datos, el "ahorro" es una función del supuesto.
3. **Población elegible incierta:** la incidencia de fiebre en 29-60 días y la fracción que consulta no tienen fuente colombiana; es probable un rango de varias veces entre el escenario bajo y el alto. El impacto escala linealmente con N, así que el número absoluto será poco informativo; las cifras por 1000 lactantes y la dirección del efecto sí lo son.
4. **Costos de MS2 descontados y de por vida:** no sirven directamente; hay que reestructurar la salida del modelo (trabajo técnico, no conceptual).
5. **El ahorro frente a la alternativa clínicamente relevante es pequeño y tiene un costo clínico:** frente a AAP-PCR, AAP-PCT ahorra unos USD 55 por lactante (valor descontado de MS2) a cambio de unas 1,4 IBI más no detectadas por 1000. Un BIA que lo presente como "ahorro" sin esa contrapartida sería engañoso.
6. **Conflicto de interés:** el patrocinio de Thermo Fisher (fabricante de PCT) para la clase magistral ya está registrado en el tablero del programa; un BIA favorable a la PCT debe declararlo y, preferiblemente, presentar AAP-PCR con el mismo peso.
7. **Captura y acceso:** las curvas de adopción son supuestos; la disponibilidad de PCT fuera de IPS de alta complejidad es desconocida.

### 5.3 ¿Aporta o duplica MS2?
Duplica MS2 si se limita a multiplicar costos por N. Aporta si incluye (a) la estimación de la práctica actual con expertos, (b) la tabla de consecuencias clínicas a escala nacional y (c) la comparación AAP-PCT vs AAP-PCR como decisión explícita del pagador.

### 5.4 Decisiones del autor (con recomendación)
1. **Comparador y pregunta:** recomiendo dos preguntas: práctica actual → AAP-PCT (principal) y AAP-PCR → AAP-PCT (decisión del pagador), con AAP-PCR al mismo nivel que AAP-PCT en todas las tablas.
2. **Consulta a expertos sobre práctica actual:** recomiendo hacerla (Delphi corto o encuesta con aval ético). Sin ella, recomiendo no publicar el BIA como manuscrito independiente y reservarlo como análisis suplementario de MS2 en una revisión futura o como informe técnico.
3. **Desenlace y mensaje principal:** recomiendo reportar el impacto por 1000 lactantes y por año junto con IBI no detectadas e ingresos evitados, y el total nacional solo como rango; el título no debe decir "ahorro".
4. **Horizonte:** 1 y 3 años como principal (IETS), 5 años en suplemento.
5. **Revista:** Value in Health Regional Issues; no CERA mientras MS2 esté allí.
6. **Momento:** esperar la primera decisión editorial de MS2 antes de congelar insumos, para no tener que rehacer el BIA.

---

## 6. Plan de trabajo con tareas para agentes

| ID | Modelo | Tarea | ¿Requiere datos que no tenemos? |
|---|---|---|---|
| B1 | Haiku | Extraer de DANE nacimientos 2015-2025 por año (y gestación ≥37 semanas si está en cuadros publicados); guardar CSV con URL y fecha de consulta | No (pública); microdatos de gestación pueden requerir descarga del autor |
| B2 | Sonnet | Revisión dirigida de incidencia de fiebre ≥38 °C en lactantes de 29-60 días y fracción que consulta (cohortes de nacimiento, registros poblacionales); verificar cada cita en PubMed | No, pero puede no existir una cifra transferible |
| B3 | Sonnet | Refactorizar el modelo de MS2 (sin cambiar el caso base) para producir costos sin descontar por componente y por año, y regenerar el PSA (semilla 20261208) guardando parámetros; prueba de regresión que reproduzca exactamente table2_base_case.csv | No |
| B4 | Sonnet | Calculadora BIA por cohortes (Python + hoja de cálculo espejo), con embudo, mezclas, captura, tablas de consecuencias; probar con insumos ficticios rotulados | No (usar valores de prueba) |
| B5 | Haiku | Extraer de RIPS (cubo de MS3) personas <1 año por IVU, sepsis, R50 y con PCT por año; tabla de triangulación | Parcial: el cubo tiene solo <1 año; la edad fina es la de MS5 |
| B6 | Sonnet | Redactar cuestionario Delphi/encuesta (práctica actual, disponibilidad de PCT, captura esperada) y documento para comité de ética | Sí: respuestas de expertos (las obtiene el autor) |
| B7 | Haiku | Verificar la resolución vigente de procedimientos financiados con la UPC para CUPS 906841/906847 y la tarifa de PCT | Posiblemente: acceso a sitios de MinSalud bloqueado en este entorno |
| B8 | Opus | Revisión simulada del protocolo y del borrador (ronda tipo revisor de VHRI) | No |
| B9 | Sonnet | Lista de verificación ISPOR BIA + ítems CHEERS 2022 aplicables | No |

Datos que no tenemos y bloquean resultados finales: participaciones actuales de mercado (B6), incidencia y consulta en 29-60 días (B2, posible brecha permanente), cobertura UPC de la PCT (B7), y, para triangulación fina, el cubo SISPRO por edad fina (el mismo que espera MS5).

Orden sugerido: B3 → B4 (en paralelo B1, B2, B5, B7) → decisión del autor sobre B6 → B8.

---

## Referencias (orden de primera aparición)

1. Sullivan SD, Mauskopf JA, Augustovski F, Jaime Caro J, Lee KM, Minchin M, et al. Budget impact analysis-principles of good practice: report of the ISPOR 2012 Budget Impact Analysis Good Practice II Task Force. Value Health. 2014;17(1):5-14. doi:10.1016/j.jval.2013.08.2291. PMID: 24438712. (Verificada en PubMed.)
2. Instituto de Evaluación Tecnológica en Salud (IETS). Manual para la elaboración de análisis de impacto presupuestal. Bogotá D.C.: IETS; 2014. Disponible en: https://www.minsalud.gov.co/sites/rid/Lists/BibliotecaDigital/RIDE/INEC/IETS/manual-metodologico-analisis-impacto-presupuestal.pdf (contenido consultado mediante copia almacenada; descarga directa bloqueada en este entorno; el autor debe confirmar página y edición).
3. Mauskopf JA, Sullivan SD, Annemans L, Caro J, Mullins CD, Nuijten M, et al. Principles of good practice for budget impact analysis: report of the ISPOR Task Force on good research practices--budget impact analysis. Value Health. 2007;10(5):336-47. PMID: 17888098. (PMID verificado por concordancia de cita; coautores no verificados.)
4. Husereau D, Drummond M, Augustovski F, de Bekker-Grob E, Briggs AH, Carswell C, et al. Consolidated Health Economic Evaluation Reporting Standards 2022 (CHEERS 2022) statement. Value Health. 2022;25(1):3-9. PMID: 35031096. (PMID verificado por concordancia de cita; coautores no verificados.)
5. Pantell RH, Roberts KB, Adams WG, Dreyer BP, Kuppermann N, O'Leary ST, et al. Evaluation and management of well-appearing febrile infants 8 to 60 days old. Pediatrics. 2021;148(2):e2021052228. doi:10.1542/peds.2021-052228. PMID: 34281996. Corrección publicada: Pediatrics. 2021;148(5):e2021054063. (Verificada en PubMed.)
6. Departamento Administrativo Nacional de Estadística (DANE). Estadísticas Vitales: nacimientos y defunciones, II semestre 2025 preliminar. Boletín técnico. Bogotá: DANE; 20 de marzo de 2026. Disponible en: https://www.dane.gov.co/files/operaciones/EEVV/2026/20-mar-2026/bol-EEVV-IIsem2025pr.pdf

Referencias internas (no citables aún): MS2 (costo-utilidad, en revisión); MS3 (uso de PCT en RIPS).
