# Revisión crítica BIA MS4, ronda 1 (13/12/2026)

Alcance: handoffs/S1.md, ms4/code/{ms2_model_bia.py, ms4_bia.py, verify_ms4_bia.py}, ms4/outputs/bia/*, README, BIA_protocolo.md y el modelo fuente /home/claude/ms/code/ms2_cua_analysis.py. No se editó ningún archivo del programador.

Método de verificación: reimplementé desde cero, sin importar el código del programador, las tarifas SOAT 2026, la tabla de vida Gompertz-Makeham, el Markov de secuelas, el árbol de las seis estrategias y un motor de cohortes BIA propio. Además ejecuté `ms4_bia.py --final` para comprobar que falla con la población PLACEHOLDER.

## Veredicto

La aritmética es correcta: reproduje sin diferencias todas las celdas que recalculé. Los resultados aún no son publicables ni presentables a un decisor, por tres bloqueantes:
1. El escenario actual se definió con una regla económica, no con la práctica observada.
2. Faltan los escenarios de especificidad que exige el protocolo, y en uno de ellos el signo cambia.
3. El desenlace principal "por 1000, a 3 años" está mal rotulado como acumulado.

---

## A. Exactitud de los cálculos (verificada)

**A1. Reproducción de MS2. Sin hallazgo.** En mi implementación independiente, el costo de por vida descontado da USD 554,05 / 582,20 / 584,19 / 589,90 / 609,15 / 889,15 (AAP-PCT / Step-by-Step / Rochester / PECARN / AAP-PCR / tratar a todos). Las pérdidas por 1000 dan 2,375 / 2,075 / 4,600 / 1,375 / 0,950 / 0, y los ingresos 459 / 469 / 562 / 512 / 574 / 1000. Todo coincide con MS2 y con el handoff.

**A2. Costos del BIA sin descontar y sin doble conteo. Sin hallazgo.** Recalculé el costo del año de la consulta (COP), que excluye las secuelas de por vida:

| Estrategia | COP | USD |
|---|---|---|
| AAP-PCT | 1.851.567,9 | 533,8 |
| Step-by-Step | 1.949.860,9 | |
| Rochester | 1.951.213,0 | |
| PECARN | 1.978.084,7 | |
| AAP-PCR | 2.045.800,0 | |
| Tratar a todos | 3.019.044,4 | |

Estos valores coinciden con `data/base_bia_per_infant.csv` al céntimo. La diferencia frente a MS2 equivale exactamente a los términos de secuelas descontadas (ct, cd), que `run_bia` retira y reemplaza por un flujo anual médico sin descontar. Ese flujo excluye el componente no médico de COP 2.093.238. En el año 0 vale COP 4.333 por lactante en AAP-PCT, igual al del programador. No hay doble conteo de secuelas.

Signos: positivo = nuevo − actual, aplicado de forma consistente en costo, IBI e ingresos.

**A3. Celdas recalculadas. Coinciden 15 de 15**, con diferencia relativa menor de 1e-6. Se usó adopción 25/50/75/100/100.

| Celda | Mío (COP por 1000) | Programador | Δ IBI perdidas/1000 | Δ ingresos/1000 |
|---|---|---|---|---|
| A f=0,35, H1 | −118.367.434 | −118.367.434 | −0,154 | −63,9 |
| A f=0,35, H3 | −236.762.558 | igual | −0,308 | −127,8 |
| A f=0,35, H5 | −331.511.863 | igual | −0,431 | −178,9 |
| A f=0,50, H1 | −158.387.659 | igual | +0,019 | −80,3 |
| A f=0,50, H3 | −316.771.940 | igual | +0,038 | −160,7 |
| A f=0,50, H5 | −443.475.316 | igual | +0,053 | −224,9 |
| A f=0,75, H1/H3/H5 | −225,1 / −450,1 / −630,1 M | igual | +0,31 / +0,61 / +0,86 | −107,7 / −215,5 / −301,7 |
| A f=1,00, H1/H3/H5 | −291,8 / −583,5 / −816,7 M | igual | +0,59 / +1,19 / +1,66 | −135,1 / −270,3 / −378,4 |
| B, H1/H3/H5 | −48,5 / −97,0 / −135,6 M | igual | +0,36 / +0,71 / +1,00 | −28,8 / −57,5 / −80,5 |

Otras celdas verificadas:
- Tabla nacional, A f=0,5, población central: años 2027-2031 = −3.167,8 / −6.335,5 / −9.503,1 / −12.670,7 / −12.670,5 M COP. Coincide.
- `bia_sens_residual`, residual AAP-PCR f=0,5 H3: −340.212.454 y +0,95 IBI. Coincide.
- USD de B H3: −27.954,06. Coincide.
- Tornado, precio de la PCT: −349,17 / −229,56 M. Coincide (base −316,77 ± Δprecio × 0,5 de adopción media × 1000).

**A4. Moneda. Sin mezcla de años en los costos que entran al BIA.** MS2 calcula de forma nativa en COP de 2026 (tarifas SOAT 2026), y el USD es simplemente COP / 3468,37. El único insumo de otro año, el costo no médico (USD de 2012 inflados con IPC), queda excluido del BIA. No hay inflación implícita entre 2027 y 2031: se usan COP constantes de 2026, lo cual es correcto, pero debe declararse. Ver la observación menor m2 sobre la TRM.

---

## B. Hallazgos

### R1. BLOQUEANTE: el escenario actual (comparador A) no representa la práctica; la elección del residual decide el signo clínico

Evidencia:
- **La regla "residual = estrategia sin PCT de menor costo" es un criterio económico, no una descripción de la práctica.** Además, la "regla literal" que cita S1 ("menor uso de recursos entre las seis") no está en el protocolo: la sección 1.5 define las mezclas A, B y C. Esa regla eligió Rochester, que es la estrategia de peor sensibilidad (4,60 IBI perdidas por 1000). El resultado es conservador en costo pero anticonservador en seguridad: hace que AAP-PCT parezca reducir las IBI perdidas.
- **El signo cambia con el residual.** Recalculado en el año de adopción plena (por 1000, por año), con f=0,5:
  - Residual Rochester: Δcosto −633,6 M; ΔIBI **+0,075**.
  - Residual AAP-PCR: Δcosto −680,6 M; ΔIBI **+1,90**.
  - Con f=0,35 y Rochester: ΔIBI −0,615.
- **Los datos locales invocados no informan el residual:**
  - **Rionegro:** los 137 registros tienen diahosp ≥1. Es una muestra de hospitalizados por construcción, así que el "100% de hospitalización" es un artefacto de selección. La unidad de edad no está documentada y solo 5 registros tienen ≤60 días por fechas (H1_notas, puntos 5 y 6). Tampoco puede usarse como tasa de antibiótico de 29-60 días.
  - **Bogotá 2007-2008 (Gutiérrez 2012):** 33,7%, 29% y 71,7% figuran como "NO ENCONTRADO" en H1_datos.csv. No pueden usarse hasta verificarlos en el PDF.
  - **Incompatibilidad estructural:** aun si se verificara, una hospitalización del 34% no puede representarse en el árbol. El mínimo de cualquier estrategia es 459 por 1000 (AAP-PCT) y el árbol asume ingreso con PL y antibiótico para todo falso positivo. Las f de la grilla (35-100% con Rochester) implican una hospitalización actual de 715 a 1000 por 1000, sin dato que lo respalde.

Corrección pedida:
1. Redefinir el residual del caso base como **"manejo no protocolizado basado en PCR"**: hemograma + PCR + uroanálisis + hemocultivo, con costo de pruebas igual al de AAP-PCR y Se/Sp de AAP-PCR como caso base. Justificación: es el paquete de laboratorio que se usa en Colombia sin guía, la PCT casi no aparece en RIPS y la PCR está disponible en todos los niveles. Rochester (Se 0,816) queda como escenario de cota inferior de sensibilidad. Reportar ambos en la tabla principal, con el mismo peso.
2. Parametrizar la mezcla actual por **tasa de hospitalización observada h**, no por f: f = (h − h_R)/(1000 − h_R). Por ejemplo, con residual AAP-PCR, h=850 da f=0,648. Reportar los resultados en función de h (por ejemplo, 600-1000 por 1000) y declarar explícitamente que valores de h por debajo de 459 por 1000 quedan fuera del dominio del modelo.
3. Implementar las mezclas A, B y C del protocolo (sección 1.5) y renombrar los comparadores del código para que no choquen con esa nomenclatura (ver m3).
4. No citar Rionegro ni Bogotá como calibración hasta que (a) se verifiquen las cifras de Gutiérrez en el PDF y (b) se restrinja Rionegro a 29-60 días con una edad validada.

### R2. BLOQUEANTE: faltan los escenarios de especificidad obligatorios (protocolo 2.2), y uno invierte el signo del comparador B

Evidencia (recalculado, año de adopción plena, AAP-PCT − AAP-PCR por 1000 lactantes):

| Especificidades | Δcosto (M COP) | ΔIBI perdidas | Δingresos |
|---|---|---|---|
| Combinadas (caso base) | −194,2 | +1,42 | −115 |
| REVISE II, 29-60 d | −558,7 | +0,85 | −261 |
| Cohortes individuales (Velasco / Montreal) | **+186,3** | **+2,75** | **+37** |

Con cohortes individuales, AAP-PCT cuesta más, pierde más IBI y genera más ingresos que AAP-PCR: queda dominada en términos de BIA. La "probabilidad de ahorro 99,5%" del comparador B solo vale con las especificidades combinadas.

Corrección pedida: implementar los tres juegos de especificidad (combinadas, REVISE II, cohortes individuales) para todos los comparadores y horizontes. Reportar el cambio de signo en la tabla principal y en el resumen.

### R3. BLOQUEANTE: el desenlace principal está mal rotulado

Evidencia: "por 1000, horizonte H" es en realidad el acumulado del horizonte dividido entre H cohortes. Es decir, es un promedio anual diluido por la rampa de adopción, no un acumulado. Para una cohorte de 1000 por año, el acumulado real es H veces mayor:

| A f=0,5 | Reportado | Acumulado real |
|---|---|---|
| H3 | −316,8 M | −950,3 M |
| H5 | −443,5 M | −2.217,4 M |

A pesar de eso, el eje del tornado, el título de `fig_consecuencias_por_f.png` y S1 lo llaman "acumulado a 3 años". Además, la métrica mezcla la adopción con el efecto por lactante: el valor de H5 es mayor que el de H3 solo porque la adopción sube.

Corrección pedida: reemplazar la métrica por tres salidas explícitas:
- (i) impacto anual por año (año 1 a 5) por cada 1000 lactantes elegibles por año, que es el formato ISPOR/IETS;
- (ii) acumulado a 1, 3 y 5 años para esa misma cohorte anual;
- (iii) diferencia por lactante con adopción plena (sin rampa), para separar el efecto de la adopción.

Rotular todas las figuras en consecuencia.

### R4. MAYOR: la adopción del caso base es más rápida que el escenario "rápido" del protocolo

Evidencia: el protocolo (1.6) define adopción lenta 10/20/30/40%, media 20/40/50/60% y rápida 40/60/70/80%. El programador usa 25/50/75/100/100 como caso base, y en el tornado 10-40 como lenta y 50-100 como rápida. Es una desviación no declarada que infla el impacto de los años 3 a 5.

Corrección pedida: usar el escenario medio del protocolo como caso base y el lento y el rápido como escenarios. Llevar la adopción al análisis de escenarios, no al tornado.

### R5. MAYOR: el resumen presenta "ahorro" con una probabilidad del 100% que es estructural, y la tabla de consecuencias está incompleta

Evidencia:
- **El 100% es estructural.** AAP-PCT es la estrategia más barata a 1 año de las seis (COP 1.851.568, frente a 1.949.861 de la siguiente). Por eso cualquier mezcla actual produce ahorro. El PSA no varía f, el residual, la adopción, la población ni las especificidades alternas, de modo que "P(ahorro) = 100%" es una propiedad del supuesto, no un hallazgo.
- **Faltan desenlaces obligatorios del protocolo (sección 3):** punciones lumbares, días-cama, días de antibiótico, muertes (ddeaths existe en el CSV pero no aparece en el resumen) y el indicador de compromiso.
- **El indicador de compromiso, recalculado (adopción plena):**
  - Comparador B: se ahorran **COP 136 M (unos USD 39.300) por cada IBI adicional no detectada**, y se evitan 115 ingresos por cada 1,42 IBI adicionales perdidas por 1000.
  - Comparador A con f=1: COP 491 M por IBI adicional perdida, a cambio de 2,4 IBI perdidas más por 1000.

Corrección pedida:
1. Eliminar "probabilidad de ahorro" del resumen o condicionarla explícitamente ("dadas las especificidades combinadas y una mezcla actual fija").
2. Añadir la tabla de consecuencias completa por año: ingresos, PL, días-cama y camas-año, días de antibiótico, IBI perdidas, muertes y secuelas.
3. Añadir el cociente COP por IBI adicional perdida y COP por ingreso evitado.
4. En S1 y en el README, cada cifra de ahorro debe ir en la misma frase que su ΔIBI y su Δmuertes.

### R6. MAYOR: el tornado usa rangos y parámetros incorrectos

Evidencia:
- **Precio de la PCT:** el extremo alto es USD 97 (COP 336.432, +108%). Ese valor es el umbral de empate de MS2 frente a AAP-PCR, no un rango de incertidumbre. El protocolo y MS2 usan ±40% (COP 97.200-226.800).
- **Parámetros ausentes:** especificidad de AAP-PCR (determinante para el comparador B), estancia de falsos positivos (2-6 días), prevalencia de IBI (0,015-0,04), tarifa de cama y sensibilidades.
- **Variables de escenario mezcladas:** f y la adopción son variables de escenario, no parámetros, y no deberían estar en el tornado.
- **Cobertura:** hay un solo tornado (A, f=0,5); falta uno para B.

Corrección pedida: precio de la PCT ±40%; agregar los parámetros de MS2 (sección 3 de ms2_cua_analysis.py) con sus mismos rangos; hacer un tornado por comparador; sacar f y la adopción del tornado.

### R7. MAYOR: el PSA cubre solo una parte de la incertidumbre

Los 3000 sorteos son idénticos a los de MS2, así que eso es correcto. Lo que falta: no hay distribuciones para la población (embudo), las participaciones (Dirichlet) ni el residual, y las tarifas SOAT son fijas. Corrección pedida: implementar lo que dice la sección 2.4 del protocolo, o rotular los IC como "solo incertidumbre clínico-económica de MS2".

---

## C. Observaciones menores

**m1. Población PLACEHOLDER.** `--final` falla correctamente: lo verifiqué y termina con exit=1 antes de escribir salidas. Laguna: un H1_datos.csv con las columnas year, n_low, n_central y n_high pero sin columna `status` pasaría aunque los valores fueran inventados. Pedido: exigir una columna `fuente` no vacía por fila y rechazar el archivo si alguna fila dice NO ENCONTRADO o PLACEHOLDER. Además, sin `--exploratory` no deberían generarse la tabla ni la figura nacionales.

**m2. TRM 3468,37 sin documentar.** No hay fecha ni fuente (¿promedio 2026 del BanRep? ¿fecha de corte?). Una búsqueda rápida no permitió confirmarla y no la verifiqué. Pedido: documentar la fuente y declarar que el USD es solo de referencia. Además, la cifra de MS2 "USD 554" es de por vida y descontada y no debe aparecer en el texto del BIA; el equivalente correcto a 1 año sin descontar es USD 533,8.

**m3. Nomenclatura.** Los comparadores "A" y "B" del código chocan con las mezclas A, B y C del protocolo. Renombrar, por ejemplo, a "Actual→PCT" y "PCR→PCT".

**m4. verify_ms4_bia.py no es una verificación independiente fuerte.** Recalcula 3 celdas, solo de H1, con tolerancia de 0,2% y secuelas aproximadas. Pedido: comprobar exactamente las secuelas (con supervivencia) y cubrir H3 y H5 y el comparador B. Mi recálculo de 15 celdas puede servir de referencia.

**m5. Argumento `--seed` sin uso.** `rng` se crea pero nunca se usa; el PSA viene de los sorteos guardados. Eliminar el argumento o documentarlo.

**m6. Secuelas en el año índice.** Se imputa el costo anual completo en el año de la cohorte, aunque la meningitis ya incluye 21 días de estancia. El efecto es menor del 1% del costo, pero debe declararse. La muerte no se costea; también declararlo.

**m7. Definición de "ingresos".** "Ingresos" (verdaderos + falsos positivos) excluye la reconsulta con hospitalización de los falsos negativos, que está en `hosp_total`. En la tabla de consecuencias, usar hosp_total o reportar ambos.

---

## Resumen de correcciones requeridas antes de la ronda 2

1. **R1:** residual del caso base = manejo no protocolizado basado en PCR; mezcla actual parametrizada por tasa de hospitalización h; mezclas A, B y C del protocolo; Rochester como escenario.
2. **R2:** tres juegos de especificidad en todos los comparadores, con el cambio de signo en el resumen.
3. **R3:** impacto anual por año, acumulado real y diferencia por lactante con adopción plena; figuras corregidas.
4. **R4:** adopción del protocolo (media como caso base).
5. **R5:** tabla de consecuencias completa, indicador de compromiso y "ahorro" nunca sin su costo clínico.
6. **R6 y R7:** tornado y PSA según el protocolo.
