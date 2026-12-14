# BIA AAP+PCT, lactantes febriles de 29-60 días: análisis de umbrales, mortalidad y años de vida

Protocolo de revisión (economista senior). Fecha: 13/12/2026. No modifica código ni datos.

Insumos leídos:
- `ms4/code/ms2_model_bia.py` y `ms4/code/ms4_bia.py`;
- `ms4/data/base_bia_per_infant.csv` y `ms4/data/psa_bia_draws.csv`;
- `ms4/review_BIA_R1-R3.md`;
- `/home/claude/ms/audit_markov_report.md`.

Las cifras de este documento son cálculos exploratorios míos. Los hice importando `ms2_model_bia.run_bia()` sin modificarlo; las corridas quedaron registradas en el kernel de Claude Science. Unidades: por 1000 lactantes elegibles, adopción plena (100%), costo del año índice más el flujo médico de secuelas a 5 años, COP 2026 sin descuento. Sonnet debe reproducirlas en código. No son resultados del BIA.

---

## 0. Conclusiones que condicionan todo lo demás (leer primero)

1. **La premisa "práctica actual ≈ Rochester" es lo que hace que AAP+PCT gane en muertes. Fuera de esa premisa, no gana.** Comparación pura con las especificidades combinadas:
   - frente a Rochester: AAP+PCT pierde 2,23 IBI menos, tiene 0,032 muertes menos y cuesta 101 M COP menos por 1000. **Domina.**
   - frente a AAP-PCR, PECARN, tratar a todos y (marginalmente) Step-by-Step: AAP+PCT **ahorra pero agrega muertes**, porque su sensibilidad (90,5%) es menor.
2. **El umbral de muertes no depende de RRd ni de la letalidad. Depende solo de la sensibilidad.** En el árbol:

   ΔMuertes(PCT − actual) = prev · (Se_actual − Se_PCT) · [pm · mort · (RRd − 1) + (1 − pm) · bdd]

   - El corchete es ≥ 0 siempre. Es > 0 salvo que RRd = 1 y bdd = 0 a la vez, y entonces ΔMuertes = 0.
   - Por tanto, AAP+PCT reduce IBI perdidas **y** muertes si y solo si Se_actual < Se_PCT.
   - RRd, mort y bdd escalan la **magnitud**; nunca cambian el **signo**.
   - Lo verifiqué en una rejilla de 540 combinaciones: 3 juegos de especificidad × RRd {1,2; 2; 4} × mort {3,5; 7,08; 10; 14%} × bdd {0; 2; 5%} × 5 comparadores. El signo de ΔIBI y de Δmuertes coincidió en todas.
3. **Magnitud absoluta pequeña.** Frente a Rochester puro, el caso base da −0,032 muertes por 1000. Con N base = 4019 lactantes al año (SUPUESTO), eso es **≈ 0,13 muertes evitadas al año a nivel nacional** con adopción plena, unos 9,9 años de vida sin descuento. No es una cifra que se pueda "observar" en ningún registro. Hay que presentarla como **esperada (modelada)**, nunca como muertes contables.
4. **El PSA de MS2 infla la diferencia de muertes.** `bact_delay_death ~ U(0; 0,10)` tiene media 5%, y **el 73% (mediana) de la diferencia de muertes entre PCT y Rochester en el PSA viene de ese término**. Su base empírica es nula o contraria (sección 3). La mediana PSA es −0,104 por 1000 frente a −0,032 determinista. Hay que recalibrar este parámetro antes de reportar muertes del PSA (sección 3.4).

---

## 1. Diseño del análisis de umbrales

### 1.1 Objetos

Sea la práctica actual un vector de pesos w sobre las 6 estrategias, o una estrategia genérica con (Se_a, Sp_a, panel de pruebas a). Con el árbol de MS2, en el mismo horizonte y por lactante:

- **(a) IBI perdidas:** ΔIBI = prev · (Se_a − Se_PCT). Umbral: **Se_a* = Se_PCT.**
- **(b) Muertes:** el mismo umbral que en (a) (sección 0.2). Si RRd = 1 y bdd = 0, la diferencia es nula y **no se puede concluir nada sobre muertes**. Hay que declararlo así, no como "0 muertes evitadas".
- **(c) Costo:** es lineal en Se_a y en Sp_a, y lo domina **Sp_a**: cada falso positivo cuesta ep_fp. La sensibilidad casi no mueve el costo. Con el panel de Rochester (hemograma, uroanálisis, hemocultivo), el umbral de costo es Sp_a*, tal que C(Se_a, Sp_a*) = C_PCT:

| Juego de especificidad | Se_PCT (umbral de IBI y muertes) | Sp_a* de paridad de costo (Se_a 0,80 → 0,95) |
|---|---|---|
| Combinadas (MS2) | 0,905 | 0,487 → 0,484 |
| REVISE II 29-60 d | 0,924 | 0,570 → 0,566 |
| Cohortes individuales | 0,877 | 0,402 → 0,398 |

Regla de lectura:
- Si Sp_a < Sp_a* y Se_a < Se_PCT, AAP+PCT **domina**: ahorra y reduce muertes.
- Si Sp_a < Sp_a* y Se_a > Se_PCT, ahorra **pero agrega muertes**. Es el cuadrante SO y se reporta la razón ahorro/muerte adicional.
- Si Sp_a > Sp_a* y Se_a < Se_PCT, cuesta más y salva vidas. Es el cuadrante NE y se reporta el costo por muerte evitada.
- Si Sp_a > Sp_a* y Se_a > Se_PCT, AAP+PCT está **dominada**.

Sonnet debe programar `umbral_Sp(Se_a, panel, juego)` con brentq, como hice yo, y repetirlo con el panel de PCR y con el panel vacío (práctica "clínica" sin laboratorio).

### 1.2 Comparadores puros (combinadas; RRd 2; mort 7,08%; bdd 0)

| Actual | ΔIBI/1000 | ΔMuertes/1000 (RRd 1,2 / 2 / 4) | ΔCosto/1000 | Cuadrante |
|---|---|---|---|---|
| Rochester | −2,225 | −0,006 / −0,032 / −0,096 | −101 M | **PCT domina** |
| Step-by-Step | +0,300 | +0,001 / +0,004 / +0,013 | −98 M | SO (ahorra, más muertes) |
| PECARN | +1,000 | +0,003 / +0,014 / +0,043 | −126 M | SO |
| AAP-PCR | +1,425 | +0,004 / +0,021 / +0,061 | −193 M | SO |
| Tratar a todos | +2,375 | +0,007 / +0,034 / +0,102 | −1.166 M | SO |

Comparación con Rochester en los otros juegos de especificidad:
- REVISE II: −0,039 muertes y −300 M (domina).
- **Cohortes individuales: −0,022 muertes pero +105 M.** Está en el cuadrante NE, así que **con ese juego PCT no domina ni siquiera a Rochester.**

Probabilidad en el PSA (3000 simulaciones, `psa_bia_draws.csv`) de que AAP+PCT tenga menos muertes y menor costo a la vez:

| Comparador | P(menos muertes) | P(menor costo) | P(ambas) |
|---|---|---|---|
| Rochester | 0,978 | 0,877 | **0,857** |
| AAP-PCR | 0,020 | 0,995 | 0,020 |
| PECARN | 0,118 | — | 0,118 |
| Step-by-Step | 0,365 | — | 0,364 |
| Tratar a todos | 0,001 | — | 0,001 |

### 1.3 Mezclas "tratar a todos (TA) + Rochester" (escenario central del usuario)

En la mezcla, Se_mezcla = f · 1 + (1 − f) · 0,816. AAP+PCT reduce IBI y muertes solo si f < f*:

| Juego | f* (IBI y muertes) | h* equivalente (ingresos por 1000) | f de paridad de costo |
|---|---|---|---|
| Combinadas | **0,484** | **≈ 774** | 0 (ahorra con cualquier f) |
| REVISE II | 0,586 | ≈ 819 | 0 |
| Cohortes individuales | 0,333 | ≈ 708 | 0,099 |

h* = h_Rochester (561,5) + f* · (1000 − 561,5). Este es el número que hay que **medir**. Si en Colombia los lactantes febriles de 29-60 días bien aparentes se hospitalizan por encima de unos 774 por 1000 (o reciben antibiótico parenteral empírico), la práctica actual tiene mayor sensibilidad que AAP+PCT, y **AAP+PCT ahorra a costa de muertes esperadas adicionales**.

**El 85% con antibiótico de Rionegro cae en ese lado.** Con f ≈ 0,85 en combinadas: −1.006 M y +0,024 muertes por 1000.

Entre 0 y f*, AAP+PCT domina, salvo con cohortes individuales y f < 0,099. Esta es la cuantificación honesta de la premisa del usuario: **AAP+PCT domina solo si la práctica actual hospitaliza o trata empíricamente a menos de unos 77% (rango 71-82% según el juego de especificidad).**

Mezclas de tres o más estrategias (A, B y C del protocolo 1.5): el criterio general es Se_mezcla = Σ w_i · Se_i < Se_PCT. Sonnet debe tabular Se_mezcla y la Sp de costo para A, B y C, y un simplex TA/Rochester/PCR con la curva de nivel Se_mezcla = Se_PCT dibujada.

### 1.4 Rejillas obligatorias

- RRd ∈ {1,2; 2; 4}.
- mort ∈ {3,5; 5; 7,08; 10; 14%}.
- bdd ∈ {0; 0,5; 1; 2%}. Ver la sección 3.4 sobre 5%.
- 3 juegos de especificidad × comparadores puros y mezclas f ∈ [0, 1] en pasos de 0,05.

Salida: tabla larga con ΔIBI, Δmuertes, ΔAVP (años de vida perdidos), Δcosto, cuadrante y f*. Debe constar que f* es invariante a RRd, mort y bdd: es una prueba de consistencia, ver la sección 4.

---

## 2. Años de vida perdidos y costo por muerte evitada

### 2.1 Conversión

Se usa la Gompertz-Makeham del código (`QX`, calibrada a e0 = 76,6; q0 = 0,012). La esperanza de vida restante que calculé para la cohorte que entra al modelo, con medio ciclo, es:

| Descuento | Años de vida por muerte |
|---|---|
| 0% | **76,6** |
| 3% | 29,46 |
| 5% (tasa de MS2) | 19,48 |

Matices:
- Un lactante de 29-60 días ya sobrevivió parte de q0, así que su esperanza de vida real es ligeramente mayor que e0. Es aceptable declarar 76,6 como cota inferior.
- Lo ideal es recalibrar con la tabla DANE de 0 años, condicionada a 1-2 meses de edad. Sigue pendiente la edición de `dane_e0`, marcada "[verify edition]".

AVP evitados = Δmuertes × LE(r). En el BIA (sin descuento) se reportan con r = 0 y, entre paréntesis, con r = 5% para enlazar con MS2.

### 2.2 Qué mostrar junto al ahorro (por 1000 lactantes y nacional, H = 1, 3 y 5 años)

Una sola tabla con:
- Δcosto;
- ΔIBI perdidas;
- Δmuertes esperadas, con IC 95% del PSA recalibrado;
- ΔAVP sin descuento;
- Δsecuelas;
- ingresos;
- cuadrante.

No se reporta "costo por muerte evitada" como cifra aislada. Las razones se presentan solo según el cuadrante:

| Cuadrante | Qué reportar |
|---|---|
| Dominancia (ahorra y salva) | "dominante", sin razón: una razón entre dos negativos da un número positivo engañoso. |
| SO (ahorra y agrega muertes) | **COP ahorrados por muerte adicional** y por AVP adicional. Por ejemplo, frente a AAP-PCR en combinadas: 193 M / 0,0205 ≈ 9.400 M COP por muerte adicional ≈ 484 M COP por AVP descontado al 5%, unas 16 veces el umbral de 30 M COP. |
| NE (cuesta más y salva) | Costo por muerte evitada y por AVP. Por ejemplo, frente a Rochester con cohortes individuales: 4.790 M COP por muerte ≈ 246 M COP por AVP (5%). |

Advertencia metodológica: el BIA no descuenta y trunca las secuelas a 5 años. **Las razones por AVP o AVAC deben tomarse del modelo de MS2** (costos de por vida descontados): por ejemplo, frente a PCR, 346 M COP ahorrados por AVAC perdido. No deben construirse dividiendo costos del BIA entre años de vida descontados, porque mezcla horizontes y tasas. En el BIA se muestran ΔAVP como desenlace y se remite a MS2 para la razón.

---

## 3. Auditoría de los parámetros de mortalidad (búsqueda en PubMed, 13/12/2026)

Leyenda: **[TC]** = verificado en texto completo (PMC). **[RES]** = leído solo en el resumen de PubMed. Los PMID y DOI se citan solo si los vi en la ficha de PubMed.

### 3.1 Evidencia

| Fuente | Población | Hallazgo de mortalidad | Nivel |
|---|---|---|---|
| Ouchenir 2017, *Pediatrics*, PMID 28600447, doi:10.1542/peds.2017-0476 | <90 d, 7 hospitales terciarios de Canadá, n = 113 (63 probadas, 50 sospechadas); mediana 19 d; 56% diagnosticados desde casa | 8 muertes (7%) | [RES] Confirma la auditoría: es letalidad global, no "tratada oportunamente", y la población es mayoritariamente neonatal. |
| Pruitt 2019, *J Pediatr*, PMID 30297292, PMC6309646, doi:10.1016/j.jpeds.2018.08.066 | Febriles ≤60 d en urgencias, 11 hospitales de EE.UU., IBI n = 350 | Muerte a 30 días: **meningitis 2/71 (2,8%)**; **bacteriemia sin meningitis 3/279 (1,1%)**; a término, bien aparentes, con bacteriemia: 0/184 muertes. Los **8 lactantes con bacteriemia dados de alta sin antibiótico volvieron en menos de 48 h; ninguno tuvo desenlace adverso**. No hubo asociación de la terapia discordante o ausente con el desenlace adverso (con n pequeño). La edad de 29-60 días no se asoció con desenlace adverso frente a 0-28 días (aOR 1,7 para 0-28; IC 0,7-4,0). | [TC] Es la población más cercana a la del modelo. |
| Okike 2014, *Clin Infect Dis*, PMID 24997051, doi:10.1093/cid/ciu514 | <90 d, vigilancia poblacional en Reino Unido e Irlanda, 2010-11 | Letalidad global 8% (25/329); **a término 4% (10/235)** frente a pretérmino 17%; estreptococo del grupo B (GBS) 5%; neumococo 19% | [RES] |
| Okike 2017, *BMJ Open*, PMID 28827241, PMC5724087, doi:10.1136/bmjopen-2016-015700 | <90 d con meningitis, Inglaterra y Gales, n = 97 | Desenlace pobre (muerte o complicación neurológica) en quienes llegaron más de 24 h después del inicio: 8/15 (53%) frente a 18/47 (38%), p = 0,3 (RR crudo ≈ 1,4, compuesto). El tiempo de triaje a antibiótico no se asoció con el desenlace. Hay sesgo de reclutamiento: se excluyeron 8 muertes. | [TC] |
| Bodilsen 2018, *Clin Microbiol Infect*, PMID 28652113, doi:10.1016/j.cmi.2017.06.021 | Adultos daneses | Diagnóstico tardío: mortalidad 36% frente a 18%, RR ajustado 1,7 (1,2-2,5) | [RES] Solo adultos. |
| Rojas 2016, *Rev Chil Pediatr*, PMID 26627694, doi:10.1016/j.rchipe.2015.10.005 | Enfermedad neumocócica invasiva, 28 d a 18 años, Bogotá | Mortalidad 8%; meningitis con la mayor proporción de muertes | [RES] Solo como contexto colombiano: no es de 29-60 días. |
| Wang/Kuppermann (Powell) y Pantell 2004, *JAMA*, PMID 15010441 | ≤3 meses, consultorios PROS | 61 de 63 casos de bacteriemia o meningitis tratados en la primera visita. El resumen no da letalidad. | [RES] No sirve para letalidad. |

No encontré en PubMed letalidad por demora específica de 29-60 días, ni de meningitis ni de bacteriemia. No pude abrir Bodilsen 2016 ni Aronson/Kuppermann con datos de muerte por demora: las búsquedas no devolvieron artículos pertinentes. **La relación entre demora y muerte en lactantes no tiene estimación directa.**

### 3.2 Propuestas

| Parámetro | Hoy | Propuesta de caso base | Rango y escenarios | Justificación |
|---|---|---|---|---|
| mort (meningitis tratada en la primera visita) | 7,08% (Ouchenir, global <90 d) | **4%** | 2,8% (Pruitt, ≤60 d en urgencias) a 8% (Okike global); 7,08% como escenario | La letalidad en término de Okike (4%) y la de Pruitt (2,8%) son más pertinentes para lactantes a término bien aparentes de 29-60 días. Ouchenir y Okike global incluyen pretérminos y neonatos, y la mayoría de sus casos no fueron tratados en la primera visita. Reducir mort **reduce la magnitud** de Δmuertes casi a la mitad, sin cambiar el signo. |
| RRd (demora) | 2 (1-4), adultos | 2, declarado como SUPUESTO extrapolado | 1,2-4 | El único dato en lactantes (Okike 2017: RR crudo ≈ 1,4 en un compuesto, no significativo) es compatible con 1-2. Bodilsen (1,6-1,7) es de adultos. |
| bdd (muerte por bacteriemia con demora) | 0 determinista; **U(0; 0,10) en el PSA** | **0** en el caso base | Determinista 0,5%, 1% y 2%; PSA Beta con media de alrededor de 0,5% y percentil 97,5 de alrededor de 2% | Pruitt: 0/8 desenlaces adversos en bacteriemias dadas de alta sin antibiótico; 0/184 muertes en bacteriemias de término bien aparentes; 1,1% de muertes en bacteriemias tratadas incluyendo pretérminos y mal aparentes. Una media de 5% en el PSA no tiene sustento y genera el 73% de la Δmuertes del PSA. |
| Muerte por bacteriemia tratada | implícitamente 0 | 0 en el caso base; 1,1% como escenario (Pruitt, toda la cohorte) | — | Si se activa, debe entrar en tp y fn por igual. Así no cambia Δmuertes salvo vía bdd, que debe ser **incremental**. |

### 3.3 Alcance de la corrección

Recalibrar mort y bdd cambia los números de muertes de MS2 y del BIA. Debe hacerse en ambos de forma coherente:
- en MS2, porque los AVAC dependen de estos parámetros;
- o, si MS2 no se toca, el BIA debe declarar que usa los parámetros de MS2 y mostrar el escenario recalibrado al lado.

La decisión es del usuario. No implementar sin su confirmación.

### 3.4 Prioridad

**bdd en el PSA es lo más urgente**, antes de reportar cualquier intervalo de muertes.

---

## 4. Especificación para Sonnet: cuentas y pruebas

### 4.1 Cuentas que debe programar (sin tocar `ms2_model_bia.py`, en un módulo nuevo)

1. `delta(actual_w, juego, params)`, que devuelva ΔIBI, Δmuertes, ΔAVP (r = 0; 0,03; 0,05), Δsecuelas, Δingresos, Δcosto (año índice más 5 años) y cuadrante.
2. `f_star(res, juego)` = (Se_PCT − Se_res) / (1 − Se_res), y `h_star` con h_res del juego. También `f_cost` por interpolación lineal.
3. `Sp_star(Se_a, panel, juego)` con brentq sobre `run_bia`, usando una estrategia genérica inyectada en el diccionario `acc`.
4. Rejilla de la sección 1.4, mezclas A, B y C, y simplex TA/Rochester/PCR.
5. PSA: probabilidad de menos muertes, de menor costo y de ambas a la vez; IC 95% de Δmuertes. Se reporta dos veces, con bdd original y con bdd recalibrado; las dos versiones van rotuladas.
6. Escalamiento nacional: N bajo, base y alto (SUPUESTO) × Δ por 1000 × adopción. Las muertes se dan con dos decimales y la leyenda "muertes esperadas (modeladas)".
7. Razones según el cuadrante (sección 2.2); en dominancia o dominación, "n.a.".

### 4.2 Pruebas que exigiré (fallo = no se reporta)

- T1. **Signo:** sign(Δmuertes) = sign(ΔIBI) en cada fila, si RRd > 1 o bdd > 0. Si RRd = 1 y bdd = 0, Δmuertes = 0 exacto.
- T2. **Identidad analítica:** Δmuertes del árbol = prev · ΔSe · [pm · mort · (RRd − 1) + (1 − pm) · bdd], con error < 1e-12. Mientras mort · RRd < 0,9, porque el tope de 0,9 rompe la linealidad; hay que reportar si se activa.
- T3. **Invariancia de f\*:** f* idéntico en toda la rejilla de RRd, mort y bdd.
- T4. **Linealidad de mezclas:** Δ(mezcla) = Σ w_i · Δ_i para costo, IBI y muertes.
- T5. **Reproducción:** las filas de comparador puro coinciden con `base_bia_per_infant.csv` y con las salidas de R3. Por ejemplo, Rochester −101,1 M y −0,0320; PCR −193,3 M y +0,0205.
- T6. **AVP:** LE(0) = 76,6 ± 0,01; ΔAVP = Δmuertes × LE.
- T7. **Ninguna razón en dominancia.** Ninguna razón cuyo denominador tenga |Δmuertes| < 1e-6 por 1000.
- T8. **Coherencia de rótulos:** "evitadas" solo si Δmuertes < 0 y "adicionales" si es > 0. Prohibido "ahorro" sin ΔIBI y Δmuertes en la misma fila.
- T9. **Paridad de costo:** C(Se_a, Sp_a*) − C_PCT < 1 COP por lactante.

### 4.3 Criterios para declarar "la mejor estrategia en costo y muertes"

- Se construye la frontera en el plano (costo, muertes). Una estrategia está dominada si otra tiene costo ≤ y muertes ≤, con una desigualdad estricta. También se excluye la dominancia extendida (costo incremental por muerte evitada no monótono), con la misma rutina `frontier()` de MS2, usando −muertes en lugar de AVAC.
- Resultado esperado con combinadas: AAP+PCT (la más barata) → AAP-PCR → tratar a todos. **Rochester queda dominada por AAP+PCT.** Step-by-Step y PECARN quedan probablemente dominadas o con dominancia extendida.
- **"AAP+PCT es la mejor en costo Y muertes" solo puede afirmarse frente a una práctica actual con Se_actual < Se_PCT**, es decir, f < f*, h < h*. Esa afirmación debe ir siempre acompañada de P(ambas) del PSA (0,857 frente a Rochester con los parámetros actuales; hay que recalcularla con bdd recalibrado).

### 4.4 Cuándo NO se puede concluir

1. h o f de la práctica actual desconocidos y con un rango que cruza h* (≈ 708-819 por 1000 según el juego). Hoy es así: Rionegro (85% con antibiótico) cae por encima de h* y la premisa Rochester cae por debajo.
2. Juego de cohortes individuales, donde PCT no domina ni a Rochester.
3. RRd = 1 y bdd = 0: no hay diferencia en muertes por construcción.
4. P(ambas) < 0,8 o IC 95% de Δmuertes que cruza 0.
5. Diferencias absolutas por debajo de unas 0,5 muertes esperadas nacionales en todo el horizonte. Se reportan, pero no se usan como argumento principal.

Además, el modelo no tiene daño por sobretratamiento: ninguna muerte ni evento adverso por punción lumbar, antibiótico o infección nosocomial. Eso sesga la comparación de muertes a favor de tratar a todos y debe declararse.

---

## 5. Pendientes que requieren decisión del usuario

1. ¿Recalibrar mort a 4% y bdd a 0 (PSA con media de alrededor de 0,5%) en MS2 y el BIA, o solo como escenario del BIA?
2. ¿Aceptar h* como el dato a medir? En RIPS: proporción de lactantes de 29-60 días con fiebre (R50) hospitalizados o con antibiótico parenteral. Con ese dato, la premisa "Rochester" deja de ser hipótesis.
3. Fuente de la sensibilidad de Rochester (0,816; 71/87 IBI agrupadas): su IC es amplio y la conclusión de dominancia depende de ella. P(Se_Rochester < Se_PCT) está implícita en el 0,978 del PSA.
