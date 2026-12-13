# MS4. Plan de analisis pre-especificado

**Pregunta.** La guia AAP de 2021 sobre el lactante febril de 8 a 60 dias (Pantell et al., Pediatrics 2021;148(2):e2021052228), que incorpora procalcitonina (PCT), se asocio con un aumento del uso de PCT en lactantes pequenos en Colombia, y fue ese aumento especifico de las indicaciones de la guia?

**Diseno.** Experimento natural con datos agregados RIPS/SISPRO (personas con CUPS 906841/906847 por diagnostico, mes y edad). Diferencia en diferencias (DiD) / serie temporal interrumpida controlada, con estudio de eventos, triple diferencia por indicacion, control negativo (bronquiolitis) y placebos temporales.

Version 1.0, 13/12/2026. Este plan se congela antes de que el autor descargue el cubo mensual con edad fina; cualquier cambio posterior se documenta como desviacion fechada.

---

## 1. Verificacion de la guia AAP 2021 (base para definir exposicion y control)

Fuentes consultadas (13/12/2026). No se pudo abrir el texto completo en publications.aap.org (acceso no autorizado en esta sesion); lo que sigue proviene de resumenes y sintesis secundarias. **Antes de enviar el manuscrito, verificar contra el texto original** (tablas de KAS y figura de algoritmos).

| Punto | Hallazgo | Fuente |
|---|---|---|
| Publicacion | En linea 19/07/2021; numero de agosto 2021 de *Pediatrics*; 148(2):e2021052228; Subcommittee on Febrile Infants | https://www.aap.org/en/news-room/news-releases/aap/2021/american-academy-of-pediatrics-issues-clinical-practice-guidelines-for-fever-in-infants-ages-8-days-60-days/ ; https://scholars.houstonmethodist.org/en/publications/evaluation-and-management-of-well-appearing-febrile-infants-8-to-/ |
| Poblacion | Lactantes a termino, de buen aspecto, 8 a 60 dias, fiebre >=38,0 C; 21 KAS; tres algoritmos: 8-21, 22-28 y 29-60 dias. Los menores de 8 dias no estan incluidos | mismas fuentes; https://community.the-hospitalist.org/content/clinical-guideline-highlights-hospitalist-evaluation-and-management-well-appearing-febrile |
| PCT | Si. La sintesis del Journal of Hospital Medicine destaca "the incorporation of procalcitonin, which has emerged as the most accurate marker for risk stratification"; umbral PCT >0,5 ng/mL (preferido), PCR >20 mg/L, RAN >4000-5200/mm3 como marcadores inflamatorios (MI) anormales | https://community.the-hospitalist.org/... (arriba); https://cdn.mdedge.com/files/s3fs-public/JHMVol16No8_Shaugnessy06960813e.PDF |
| PCT por grupo de edad | Adaptacion institucional (CHOC 2022, cita Pantell 2021): 8-21 d "considerar" MI (PCR, PCT); 22-28 d y 29-60 d "obtener" MI (PCR, PCT). Una sintesis secundaria (JHM) solo explicita el umbral en 22-28 d. **Discrepancia no resuelta sin el texto original**; mi lectura es que los MI (con PCT preferida) son centrales en 22-60 d y opcionales en 8-21 d | https://choc.org/wp-content/uploads/2022/09/2022-Final-EvaluationandManagementofWell-AppearingFebrileInfants8to60DaysOldwithReferences.pdf ; PDF JHM arriba |
| Exclusiones | Prematuridad (<37 sem), infeccion bacteriana focal (salvo otitis media aguda), sospecha de VHS, **bronquiolitis clinica**, anomalias congenitas/cromosomicas. La adaptacion CHOC precisa: "Infants with CLINICAL bronchiolitis, with or without positive test results for RSV" y "URI symptoms not diagnostic of bronchiolitis should not exclude infants" | Hospitalist; PDF JHM; PDF CHOC |
| Infecciones virales identificadas | **No son exclusion general.** Las fuentes revisadas no excluyen a lactantes con prueba viral positiva (salvo bronquiolitis clinica); la unica mencion viral es LCR positivo para enterovirus tratado como LCR normal. CHOC: "Increased availability for rapid respiratory PCR testing has currently outpaced the guidelines" | PDF JHM; PDF CHOC |

Implicaciones para el diseno:

1. **Edad expuesta.** La guia es 8-60 d, no 0-90 d. 0-7 d y 61-90 d no estan cubiertos (aunque puede haber difusion). El expuesto primario debe ser lo mas cercano posible a 8-60 d; si el cubo solo da edad en meses, usar "0 y 1 mes cumplido" (aprox. 0-60 d) y declarar la contaminacion por 0-7 d.
2. **Bronquiolitis como control negativo es coherente** con la guia (excluida explicitamente). Es un control imperfecto: (a) se espera difusion ("spillover") de la practica; (b) en 2022 hubo rebrote de VSR post-COVID que cambia la composicion del denominador.
3. **COVID-19/otras virosis no son control negativo valido**: la guia no las excluye.
4. **Corte temporal.** Publicacion 07/2021. 2021-S2 se trata como periodo de transicion (excluido del post en el analisis primario; incluido en el estudio de eventos).

---

## 2. Hipotesis

- **H1 (efecto en indicaciones).** En lactantes 8-60 d (operativo segun cubo) con diagnosticos de la guia (IVU N39.0/N10/N30; sepsis A40-A41/P36; meningitis G00-G03/A39/A87; fiebre R50/P81), la tasa de PCT aumento despues de 2022-01 mas que en los controles de edad con los mismos diagnosticos: RR_DiD > 1.
- **H2 (control negativo).** En bronquiolitis (J21) el DiD por edad es ~1 (RR_bronq dentro de 0,8-1,25).
- **H3 (focalizacion).** Triple diferencia (edad expuesta x indicacion x post) > 1.
- Las tres se interpretan conjuntamente (seccion 8). Una H1 positiva con H2 igualmente positiva **no** se atribuye a la guia.

## 3. Datos y definiciones

- Fuente: cubo RIPS (SISPRO). Unidad: celda mes x grupo de edad x grupo diagnostico.
- Numerador Y: personas con CUPS 906841 o 906847 con el diagnostico del grupo en la misma atencion. Denominador N: personas atendidas con el diagnostico (cualquier ambito), mismo mes y edad.
- Periodo: 2015-01 a 2024-12 (84 meses pre, 36 post). **Advertencia:** 2015 tiene recuentos de PCT practicamente nulos en el cubo actual (indicaciones <1 a: 0 personas; 1-17 a: 4), lo que sugiere un artefacto de cobertura/codificacion; el pre efectivo es 2016-2021 (72 meses). 2025 muestra un salto adicional (indicaciones <1 a: 272 en 2024 -> 921 en 2025) que debe auditarse antes de usarse; queda fuera del analisis primario.
- Edades: expuesto E = 8-60 d (o mejor aproximacion); controles internos C1 = 3-11 m, C2 = 1-17 a. 0-7 d y 61-89 d como estratos separados (no expuestos ni controles en el primario).
- Periodo COVID: 2020-03 a 2021-12 indicado por una variable de escalon y, en sensibilidad, excluido.

## 4. Estimandos

- **Primario (DiD):** razon de tasas RR_DiD = [tasa_E,post / tasa_E,pre] / [tasa_C,post / tasa_C,pre] para las indicaciones agrupadas, bajo tendencias paralelas en escala log. Es un efecto promedio en el expuesto (ATT multiplicativo) durante 2022-2024.
- **Secundarios:** RR_DiD por indicacion; RR_DiD en bronquiolitis; RR_DDD; coeficientes del estudio de eventos por semestre; efecto en pendiente (ITS controlada).

## 5. Modelos

Indices: a = edad, d = diagnostico, t = mes. Y ~ BinNeg(mu, alpha), offset log N.

**M1. DiD con efectos fijos (primario, solo indicaciones):**

log mu_adt = log N_adt + gamma_ad + delta_dt + beta * E_a * Post_t

gamma_ad: efecto fijo edad x diagnostico; delta_dt: efecto fijo diagnostico x mes (absorbe estacionalidad, COVID, cambios de codificacion y el salto comun de 2022 de forma no parametrica, por diagnostico). exp(beta) = RR_DiD. Post_t = 1 desde 2022-01; 2021-07 a 2021-12 excluidos.

**M2. Control negativo:** M1 restringido a J21 -> beta_bronq.

**M3. Triple diferencia (todos los diagnosticos):**

log mu_adt = log N_adt + gamma_ad + delta_dt + lambda_at + beta3 * E_a * I_d * Post_t

lambda_at: efecto fijo edad x mes (absorbe cualquier choque especifico de edad, p. ej. adopcion general de PCT en lactantes); I_d = 1 para indicaciones. exp(beta3) = RR_DDD. Es el estimando mas robusto a cambios de practica no relacionados con la guia, pero el de menor potencia.

**M4. Estudio de eventos:** M1 sustituyendo E_a*Post_t por sum_k theta_k * E_a * 1[semestre(t)=k], referencia 2021-S1 (ultimo semestre antes de la publicacion). Prueba conjunta de theta_k pre = 0.

**M5. ITS controlada con cambio de nivel y pendiente:** log mu = log N + gamma_ad + tau_d*t + sum E_a*(beta0*t + beta1*Post_t + beta2*(t - t0)*Post_t) + estacionalidad de Fourier + COVID. Permite efecto gradual (difusion).

Inferencia: alpha por maxima verosimilitud; errores estandar robustos agrupados por mes (120 clusters) y, como verificacion, bootstrap salvaje por mes. Para M1 se reporta ademas Poisson pseudo-MV con efectos fijos (consistente con muchos efectos fijos y ceros). Celdas con N = 0 se excluyen. Nivel 0,05 bilateral; H2 se evalua por equivalencia (IC 90 % dentro de 0,8-1,25).

## 6. Supuestos y su verificacion

1. **Tendencias paralelas (escala log):** sin la guia, la razon de tasas expuesto/control seguiria igual. Verificacion: theta_k pre en M4 (prueba conjunta y grafico); comparacion de pendientes pre por estrato. Atencion: en el cubo actual el uso de PCT en indicaciones de <1 a crecio ~7 veces de 2016 a 2021 (9 -> 64 personas) y en 1-17 a ~6 veces (27 -> 165): tendencias pre fuertes y ruidosas, por lo que el supuesto debe demostrarse, no asumirse.
2. **No anticipacion:** sin efecto antes de 2021-07.
3. **Sin contaminacion de controles:** la guia no deberia cambiar el uso en 3-11 m ni 1-17 a. Plausible para 1-17 a; menos para 3-11 m (difusion a "lactantes febriles" en general). Si los controles se contaminan, beta se sesga hacia 1 (conservador).
4. **Composicion estable** del denominador (codificacion de diagnosticos, ambitos de atencion).
5. **Choques comunes multiplicativos:** el salto de 2022 en todos los grupos se absorbe solo si es proporcional en todas las edades dentro de cada diagnostico. La razon bajo valor/alto valor paso de 0,08 (2021) a 0,16 (2022) en el cubo actual: el salto **no** fue proporcional entre diagnosticos, por eso se usan efectos fijos diagnostico x mes.

## 7. Amenazas a la validez

- **Choque de 2022 no relacionado con la guia** (fin de la emergencia COVID, mayor disponibilidad de PCT por capacidad instalada durante la pandemia, cambios de facturacion/registro RIPS, nuevos CUPS). Es la amenaza principal: el salto se observa en todos los grupos, incluidos 1-17 a y bronquiolitis (bronquiolitis/IRA baja <1 a: 26 -> 226; 1-17 a: 23 -> 177 de 2021 a 2022). Solo M1/M3 con efectos fijos y el control negativo pueden separarlo.
- **Rebrote VSR 2022** y deuda inmunitaria: cambia la mezcla de casos en <1 a.
- **Subregistro de laboratorio hospitalario en RIPS** (paquetes, estancias): los conteos son de 1 a 3 digitos frente a denominadores de decenas de miles (p. ej., IVU <1 a: 25 378 personas atendidas y 36 con PCT en 2022). Cualquier cambio en la completitud del registro de procedimientos se confunde con uso real.
- **Ausencia de mecanismo nacional de adopcion:** la guia es estadounidense; no hay guia colombiana equivalente conocida en el periodo. El efecto esperado es pequeno y difuso, lo que favorece la hipotesis nula y la confusion por tendencias.
- **Mala clasificacion de edad** (si solo hay meses) y de diagnostico (R50 inespecifico; P81 en neonatos).
- **Comparaciones multiples:** cuatro indicaciones; se pre-especifica el agrupado como primario y el resto como secundario (Holm para los cuatro DiD por indicacion).

## 8. Analisis de sensibilidad (pre-especificados)

1. Excluir 2020-03 a 2021-12.
2. Placebos temporales: cortes ficticios 2019-01 y 2020-01, usando solo datos hasta 2021-06 (2020-01 confundido por COVID; interpretar con cautela).
3. Expuesto restringido a 29-60 d (y 22-60 d), donde los MI son centrales; 8-21 d por separado.
4. Control solo 3-11 m y solo 1-17 a.
5. Tendencias lineales especificas por estrato edad x diagnostico (M1 + E_a x t).
6. Agregacion trimestral (si hay muchos ceros).
7. Atenciones en lugar de personas; solo ambito hospitalario vs ambulatorio si el cubo lo permite.
8. Desenlace co-primario PCR (la guia tambien la usa): si sube en el expuesto junto con PCT apoya efecto de guia; si solo sube PCT en todas las edades sugiere sustitucion tecnologica general.
9. Desenlace control negativo (prueba no relacionada con la guia en el mismo estrato, p. ej. TSH o hemoclasificacion), para detectar cambios de completitud del registro.
10. Leave-one-diagnosis-out para el agrupado.
11. Excluir 2015 (artefacto de cobertura) - **este es de hecho el analisis primario**, ver seccion 3.

## 9. Interpretacion pre-especificada

| H1 (DiD indic.) | H2 (bronq.) | H3 (DDD) | Lectura |
|---|---|---|---|
| >1 | ~1 | >1 | Compatible con efecto focalizado de la guia |
| >1 | >1 similar | ~1 | Cambio de practica general en lactantes, no atribuible a la guia |
| >1 | ~1 | ~1 con IC amplio | Sugestivo, potencia insuficiente para focalizacion |
| ~1, IC excluye 1,5 | - | - | Nulo informativo: no hubo un aumento relativo >=50 % atribuible |
| ~1, IC incluye >=1,5 | - | - | Nulo no informativo: el diseno no puede responder |

**Un resultado nulo** no significa que la guia no se usara: puede reflejar (a) difusion lenta o inexistente en Colombia, (b) contaminacion de los controles, (c) subregistro de PCT hospitalaria en RIPS, o (d) potencia insuficiente. Solo un IC que excluya RR >=1,5 permite afirmar ausencia de un efecto relevante.

## 10. Potencia aproximada

Simulacion (300 replicas por escenario) con tasas base tomadas del cubo anual actual (personas con PCT en indicaciones agrupadas: <1 a 9, 14, 24, 32, 24, 64 en 2016-2021 y 165, 236, 272 en 2022-2024; 1-17 a 27-165 pre y 497-732 post), repartidas por mes con estacionalidad leve; fraccion de los <1 a que cae en 0-90 d (f) desconocida, probada en 0,25 y 0,50; tres estratos (0-90 d, 3-11 m, 1-17 a); NB con alpha = 0,3 (supuesto); modelo con efectos fijos de estrato y de mes; 120 meses (84 pre, 36 post). Codigo: celda de la sesion T3 (no se dejo archivo, por la restriccion de no tocar otros archivos).

| f | RR real | Rechazo (alfa 0,05) | RR mediano estimado | Media mensual expuesto pre / post |
|---|---|---|---|---|
| 0,25 | 1,0 | 0,047 | 1,09 | 0,5 / 4,7 |
| 0,25 | 1,5 | 0,58 | 1,66 | 0,5 / 7,0 |
| 0,25 | 2,0 | 0,96 | 2,19 | 0,5 / 9,4 |
| 0,50 | 1,0 | 0,080 | 1,11 | 1,0 / 9,4 |
| 0,50 | 1,5 | 0,76 | 1,68 | 1,0 / 14,0 |
| 0,50 | 2,0 | 0,99 | 2,23 | 1,0 / 18,7 |

Lectura: bajo supuestos ideales (tendencias paralelas exactas, alpha conocido, sin tendencias especificas) el efecto minimo detectable con 80 % de potencia es RR ~1,5-1,7. **Es una cota optimista**: el expuesto tiene 0,5-1 persona/mes en el pre (mayoria de meses en cero), hay sesgo al alza de ~10 % con recuentos pequenos y error tipo I algo inflado (hasta 8 %); con tendencias especificas por estrato, efectos fijos edad x mes (M3) o exposicion restringida a 8-60 d, la potencia caera sustancialmente. La triple diferencia probablemente solo detecte RR >=2-3. Repetir la simulacion con los recuentos reales mensuales antes de analizar.

## 11. Criterios de viabilidad segun granularidad del cubo (decision antes de analizar)

**Requisitos minimos (todos):**
1. Tiempo mensual (o al menos trimestral) 2016-2024.
2. Edad que separe <=60 d (o "0-1 mes cumplido") de 3-11 m. Solo "<1 a" invalida el diseno: no hay control interno de edad dentro del lactante y el expuesto queda diluido >4 veces.
3. Diagnostico CIE-10 a 3-4 caracteres asociado a la atencion con el CUPS de PCT (misma atencion), y denominador con el mismo cruce.
4. Media de personas con PCT en el estrato expuesto-indicaciones >=1/mes en el pre (o >=3/trimestre). Si no, agregar a trimestre; si aun asi <3/trimestre, el DiD es solo descriptivo.

**Reglas de detencion / degradacion:**
- Prueba conjunta de theta pre (M4) p < 0,10 o pendientes pre divergentes -> se reporta como serie descriptiva, sin inferencia causal.
- Bronquiolitis con RR_DiD dentro de +-20 % del de indicaciones -> no se atribuye efecto a la guia.
- Desenlace control negativo (seccion 8.9) con salto 2022 diferencial por edad -> artefacto de registro; diseno no defendible.

**Con los datos actuales (anuales, <1 y 1-17 a): el diseno no es identificable.** El DiD preliminar de IVU (RR 1,71; IC 0,61-4,80, reportado por el autor, no recalculado aqui) es compatible con cualquier cosa entre una reduccion de 40 % y un aumento de casi cinco veces.

## 12. Veredicto critico

El diseno es **defendible en principio pero fragil**: es la estrategia correcta para un choque de politica sin grupo no tratado nacional, la eleccion de bronquiolitis como control negativo esta respaldada por la exclusion explicita en la guia, y los efectos fijos diagnostico x mes y edad x mes neutralizan buena parte del salto comun de 2022. Sus debilidades son estructurales: (1) recuentos muy pequenos en el expuesto (0,5-1 persona/mes), (2) un choque concurrente en 2022 que afecta a todos los grupos y no es proporcional entre diagnosticos, (3) ausencia de un mecanismo de difusion de una guia estadounidense en Colombia, y (4) dependencia de la completitud del registro de laboratorio en RIPS. Lo que haria falta:

1. Cubo mensual con edad en dias o meses cumplidos (requisito no negociable).
2. Desenlace co-primario PCR y un desenlace control negativo de laboratorio.
3. Verificar el texto original de la guia (KAS de MI por grupo de edad) para fijar el estrato expuesto primario (8-60 vs 22-60 d).
4. Auditar 2015 y 2025 (cobertura) y cualquier cambio normativo de RIPS/CUPS en 2021-2022.
5. Registrar este plan (OSF) antes de abrir los datos mensuales.
6. Enmarcar el manuscrito como "cambio en el uso de PCT en lactantes pequenos tras la guia AAP 2021" con inferencia causal condicionada a que pasen las pruebas de la seccion 11; si no pasan, publicar como serie descriptiva.
