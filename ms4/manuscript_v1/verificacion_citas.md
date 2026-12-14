# Verificacion de citas, tablas y figuras, MS4 (Agente C)

Fecha: 2026-12-14. Fuente: PubMed (get_article_metadata para los 44 PMID; texto completo PMC para Yankova, Oliveira, Aronson 2025 y Yaeger). Las 3 referencias propias (11, 22, 33) no tienen PMID y no son verificables.

## 1. Resumen
- Metadatos (autores, revista, anio, volumen, numero, paginas, DOI) de las 44 referencias con PMID: sin discrepancias (DOI de CSV = DOI de PubMed en todas; ref. 5 no tiene DOI en PubMed). Tres titulos difieren solo en mayusculas (16, 38, 40). Ref. 6: la lista tiene 6 autores mas "et al."; PubMed registra 6 autores mas un grupo colaborador, aceptable.
- Orden Vancouver en el texto: 1 a 47 en orden estricto de primera aparicion, sin saltos, sin referencias sin citar ni citas sin referencia. La columna parrafo_donde_se_cita del CSV coincide con la posicion real en el texto (verificado por script).
- Dos pasadas independientes: (1) lectura manual de resumen/texto completo frente a cada frase; (2) script que extrae cada numero de la clausula citada y lo busca en el resumen del articulo, sin mirar la primera. Ambas coinciden. La segunda pasada solo dejo sin hallar: 0,5 ng/mL (ref. 10, esta con punto medio), 7,08 % (ref. 4, es 8/113), 67,0 % (ref. 15), 87,7 % (ref. 6), 21 dias (ref. 42, confirmado en texto completo), y las edades 29-60 d de refs. 22, 9/35/40 (no son cifras de un articulo).
- Conteo: 30 OK, 7 SOLO RESUMEN, 5 CORREGIR, 2 NO RESPALDA, 3 NO VERIFICABLE (propias).
- No se aplicaron cambios al texto: ninguna correccion objetiva (formato, DOI, anio, orden) fue necesaria. ms4_texto_v1_C.md es copia identica. Las afirmaciones no respaldadas se listan abajo y no se reescriben.

## 2. Hallazgos que requieren decision del autor (ordenados por gravedad)
| # | Ref. | Frase del texto | Problema | Accion sugerida |
|---|---|---|---|---|
| 1 | 44, 45 | "a relative risk of 2.0 for death and sequelae when meningitis is treated late, extrapolated from adult cohorts (44,45)" (Methods, Costs and model inputs) | Los resumenes dan RR 1,6 (IC 0,8-3,2; mortalidad) y 1,5 (desenlace desfavorable) en la ref. 44 y RR 1,7 (IC 1,2-2,5; mortalidad) en la ref. 45. Ningun resumen contiene 2,0. | Indicar de donde sale 2,0 (supuesto del modelo MS2) o reescribir como "assumed, informed by adult cohorts that reported relative risks of 1.5 to 1.7". |
| 2 | 25 | Intro: "in adults with suspected sepsis in intensive care or lower respiratory infection in Belgium, Argentina and the United Arab Emirates"; Discussion: "reported savings from fewer antibiotic days" | Belgica (ref. 25): solo UCI/sepsis, sin IRA baja; caso base = inversion de 1,90 EUR por paciente; el ahorro de 1405 EUR por paciente ocurre solo en el escenario con menor estancia en UCI. "Adultos" no figura en los resumenes. | Precisar paises/poblaciones y que en Belgica el caso base fue una inversion neta. |
| 3 | 37, 38 | "PECARN (37-39)" y Tabla 1A: "Pooled validation cohorts: Velasco, Aronson, Burstein/Montreal, Orfanos" | Ref. 37 es <=28 d (Se 94,2 %, Sp 41,6 %), ref. 38 es 61-90 d (PECARN: Se 100 %, Sp 49,7 %, 27 IBI); ninguna esta en 29-60 d. Ademas el texto cita (37-39) y la tabla nombra Velasco (35), Aronson (38), Burstein/Montreal (9), Orfanos (39): la lista no coincide con el texto. | Declarar los rangos de edad en Methods y la nota de Tabla 1; conciliar texto y tabla (en la copia de la tabla puse (9,35,38,39), segun los nombres de la celda). |
| 4 | 34 | Population: tasa base 11,5 por 1000 "adapted from ... 2,295,788 healthy term births" | 11,5 = 30 035 febriles de 29-60 d (Tabla 1 de Yaeger) / 2 613 175 nacidos vivos totales. Con 2 295 788 sanos de termino da 13,1 por 1000. | Corregir el denominador citado o la tasa; cerrar la verificacion pendiente [AUTHOR TO COMPLETE: verification]. |
| 5 | 12 | Intro: "29.3% of infants developed a complication during admission" | 17 de 58 hospitalizados (29,3 %), no de los 62 inscritos. | "29.3% of admitted infants". |
| 6 | 40 | Fuente AAP+PCT y AAP+CRP en 29-60 d | Existe una fe de erratas de Pediatrics (PMID 40562411, jul 2025) cuyo contenido no pude leer; ademas la via CRP uso ANC>4000 (no 5200) y las poblaciones de las dos vias solapan pero no son identicas (N 6770 vs 7249). | Leer la fe de erratas; verificar las cifras de Sp/Se de Tabla 1 y matizar "head-to-head". |
| 7 | 6, 15 | "67.0% ... (15) ... 87.7% ... (6)" (fraccion elegible) | No estan en los resumenes y no hay texto completo en PMC; no verificables. | Verificar en texto completo (autor) antes de enviar. |
| 8 | 30 | "undiscounted, as recommended for budget impact analysis (30)" | El resumen no menciona el descuento. | Verificar en el texto completo de la guia ISPOR 2014. |
| 9 | 9 | "recommends C-reactive protein, ANC and temperature when procalcitonin is unavailable (9)" | Respaldado por la ref. 9 pero la fuente primaria es la guia (ref. 8). | Citar (8,9). Opcional. |

## 3. Tabla por referencia
| n | PMID | Estado | Hallazgo |
|---|---|---|---|
| 1 | 28988964 | OK | Metadatos coinciden. Respaldo: 1,8 % de 4778 (<=60 d), 1,1 % a 29-60 d, meningitis 0,2 % a 29-60 d. |
| 2 | 30901044 | OK | 1,6 % de bacteriemia en el segundo mes. |
| 3 | 30297292 | OK | 12,0 % desenlace adverso, 40,8 % con meningitis, 20,3 % de IBI con meningitis, 2/184. |
| 4 | 28600447 | OK | Secuelas 74 %, 8 muertes (7 %) de 113. El 7,08 % del metodo es 8/113 calculado, no impreso en el articulo. |
| 5 | 8065869 | OK | VPN 98,9 % para SBI (cohorte <=60 d). |
| 6 | 27382134 | SOLO RESUMEN | Sensibilidad 92,0 %, VPN 99,3 %, Rochester 81,6 %/98,3 %, 87/2185: OK. El 87,7 % de lactantes de buen aspecto (Methods, Population) no esta en el resumen ni hay texto completo en PMC: no verificable aqui. Lista 6 autores + et al. (PubMed: 6 + grupo colaborador): aceptable. |
| 7 | 30776077 | OK | Se 97,7 %, Sp 60,0 % para SBI, sin meningitis perdida. Valores para SBI, no solo IBI. |
| 8 | 34281996 | OK | Tres algoritmos por edad (8-21, 22-28, 29-60 d). |
| 9 | 39749980 | OK | 38 IBI de 1987 (1,9 %), umbrales AAP sin IBI perdidas. Afirmacion "AAP recomienda CRP, ANC y temperatura sin PCT": el articulo la respalda, pero la fuente primaria es la guia (ref. 8); considerar citar (8,9). |
| 10 | 38499017 | OK | pAUC PCT 0,72 vs PCR 0,28 con cortes 0,5 ng/mL y 20 mg/L (p=0,016). |
| 11 | sin PMID | NO VERIFICABLE | Manuscrito propio sin PMID. Estado y DOI pendientes. |
| 12 | 20179660 | CORREGIR (dato) | Resumen: 62 inscritos, 58 hospitalizados; 17 sujetos (29,3 %) con complicacion durante el ingreso, es decir 17/58 hospitalizados, no 29,3 % de los 62. Cargo medio 6202 USD, estancia 49,0 h: OK. El texto dice "29,3 % of infants": precisar "of admitted infants". |
| 13 | 22732178 | OK | 7178 (2007) a 5979 (2009) por lactante hospitalizado, sin SBI perdida, ingresos acortados 27 %. |
| 14 | 37151930 | OK | Medianas 3266/2476/323 y ahorro 10,7 % correctos. Pais: afiliaciones de Montreal (Canada) confirman "Canada". |
| 15 | 39821685 | SOLO RESUMEN | 42,6->34,7 % hospitalizacion, 31,7->21,8 % PL, PCT 40,1->64,5 %, costo sin cambio, retraso diagnostico <28 d: OK. El 67,0 % de encuentros retenidos (fraccion elegible) no esta en el resumen y no hay texto completo en PMC: no verificable aqui. |
| 16 | 35114972 | OK | PECARN el menos costoso; Boston mas costo-efectivo. Titulo difiere solo en mayusculas. |
| 17 | 29702773 | OK | PCR la mas costo-efectiva en Argentina; Rochester dominada. |
| 18 | 27869388 | OK | Rochester+PCR la mas costo-efectiva en Argentina. |
| 19 | 35473509 | OK | PCT menor costo por paciente en Colombia (645 USD). |
| 20 | 34449150 | OK | 178,35 USD por paciente. |
| 21 | 33761192 | OK | Principales categorias: UCI y tecnologias. No se cita cifra de costo (unidad inconsistente en el resumen). |
| 22 | sin PMID | NO VERIFICABLE | Manuscrito propio sin PMID. Estado y DOI pendientes. |
| 23 | 38155229 | OK | Estudio pre-post con analisis de impacto presupuestal en hijos de madres con corioamnionitis. |
| 24 | 41638749 | OK | Protocolo con evaluacion de impacto presupuestal; ninos febriles 3 meses a 15 anos en atencion primaria (Francia). |
| 25 | 37903106 | CORREGIR (matiz) | Belgica: solo UCI con sospecha de sepsis (sin IRA baja), el resumen no dice "adultos". Caso base = inversion de 1,90 EUR por paciente; ahorros de 1,98 M EUR en dias de antibiotico y 1405 EUR por paciente solo en el escenario con menor estancia en UCI. La frase de Discussion "reported savings" no se sostiene para el caso base. Afiliacion Roche confirmada (Garay, Iniguez, Lefevre). |
| 26 | 33930050 | OK | Argentina UCI + IRA baja hospitalizada; ahorro 422,4 USD por paciente. Afiliacion Roche (Garay) confirmada. "Adultos" no explicito. |
| 27 | 43105630 | OK | EAU, UCI + IRA baja, ahorros. Afiliacion Roche (Miftah, Garay, Antunovic) confirmada. "Adultos" no explicito. |
| 28 | 34130560 | OK | Ahorro de 13,2 M USD a 5 anos, perspectiva Sistema de Salud colombiano. |
| 29 | 33849521 | OK | Ahorro de 0,78 M USD a 4 anos, perspectiva colombiana. |
| 30 | 24438712 | SOLO RESUMEN | Guia ISPOR 2014 existe y respalda calculadora/cohorte. La recomendacion "sin descuento" (Methods, Perspective) no esta en el resumen; sin PMC. Verificar en el texto completo. |
| 31 | 17888098 | OK | Principios de diseno de BIA (escenarios, perspectiva del decisor). |
| 32 | 35031096 | OK | CHEERS 2022, lista de 28 items. |
| 33 | sin PMID | NO VERIFICABLE | Manuscrito propio sin PMID. Estado y DOI pendientes. |
| 34 | 40199453 | CORREGIR (dato) | 2 295 788 nacimientos sanos de termino y 66 692 febriles 8-90 d: OK; "missed IBI aumenta con la edad" OK. Texto completo (PMC12159768): Tabla 1 da 30 035 lactantes febriles de 29-60 d; 30 035/2 613 175 nacidos vivos totales = 11,5 por 1000 (la tasa base). Con el denominador citado en el texto (2 295 788 sanos de termino) la cifra seria 13,1 por 1000. Precisar el denominador. Los 29,0 febriles por 1000 son episodios de 8-90 d. Sensibilidad de codigos 49 % a 67 % (algoritmo modificado, no publicado); el texto menciona "about 70 %" en Discussion. |
| 35 | 38563061 | SOLO RESUMEN | 2411 lactantes <=90 d, 76 IBI (3,0 %), evalua PECARN, AAP y Step-by-Step. Conteos Se/Sp por edad usados en Tabla 1 no verificables en el resumen. |
| 36 | 43039733 | SOLO RESUMEN | 381 lactantes de 28-90 d, Step-by-Step; 291 con PCT, 9 IBI. Conteos de Tabla 1 no verificados (hay PMC13775642). |
| 37 | 41359314 | CORREGIR (aplicabilidad) | Cohorte de lactantes <=28 d (no 29-60 d): sensibilidad 94,2 %, especificidad 41,6 %. Citarlo como cohorte de PECARN para 29-60 d en Methods y Tabla 1 exige aclarar el rango de edad. |
| 38 | 40854562 | CORREGIR (aplicabilidad) | Lactantes 61-90 d; deriva reglas nuevas. En el texto completo (PMC12432541) se evalua la regla PECARN: Se 100 %, Sp 49,7 % con PCT y ANC (27 IBI). Fuera del rango 29-60 d y de pocos eventos. |
| 39 | 40930573 | OK | Validacion externa de PECARN en <=60 d: Se 96,6 %, Sp 61,9 % (subcohorte sueca, SBI). |
| 40 | 39636262 | OK (texto completo) | Sin resumen en PubMed; leido PMC12409484. 29-60 d: PCT+ANC Se 92,4 %, Sp 63,4 % (IBI=105); Tmax+ANC+CRP Se 95,8 %, Sp 36,7 % (IBI=118); poblaciones solapadas pero no identicas. La via CRP uso ANC>4000, no 5200 (los autores lo senalan). Existe fe de erratas (PMID 40562411, Pediatrics 2025;156(1)); contenido no accesible: revisar que no cambie las cifras. |
| 41 | 36148668 | SOLO RESUMEN | 137 ninos de 0-36 meses con fiebre sin foco, 2015-2017: OK. "Solo hospitalizados" no esta en el resumen (nota del autor). |
| 42 | 24726712 | OK (texto completo) | 111 lactantes con meningitis; estancia mediana 21 d y UCI mediana 1 d (Tabla I). Cohorte <12 meses de Dallas, no solo 29-60 d. |
| 43 | 20417414 | SOLO RESUMEN | Riesgo mediano de secuela mayor 12,8 %, Europa 9,4 %. El parametro usado no se puede rastrear al articulo desde el resumen. |
| 44 | 27507415 | NO RESPALDA (cifra) | Cohorte de adultos (>16 a). RR ajustado de mortalidad 1,6 (IC 0,8-3,2) y de desenlace desfavorable 1,5 con retraso >6 h. No aparece un RR de 2,0. |
| 45 | 28652113 | NO RESPALDA (cifra) | Adultos. Diagnostico tardio: RR ajustado de mortalidad 1,7 (IC 1,2-2,5). No aparece RR de 2,0; confirmar de donde sale el 2,0 (supuesto del modelo, promedio, otra fuente). |
| 46 | 26526827 | OK | Estudio retrospectivo espanol 2009 vs 2011: sin cambio de manejo, costo de analiticas mayor. |
| 47 | 29406479 | OK | Sensibilidad Rochester 92,7 % global y 94,1 % a 29-60 d (82 IBI). |

## 4. Verificacion por frase (afirmaciones con cifra, ambas pasadas)
Intro p1: 1,8 %/4778, 1,1 %, 0,2 % (1) OK; 1,6 % (2) OK; 12,0 %, 40,8 % (3) OK; 74 %, 7 % (4) OK; VPN 98,9 % (5) OK; Se 92,0 % Step-by-Step (6) OK; Se 97,7 %, Sp 60,0 % PECARN (7) OK; algoritmos por edad (8) OK; CRP/ANC/temperatura sin PCT (9) OK; PCT 0,5 vs PCR 20 (10) OK; (11) no verificable.
Intro p2: 6202 USD, 49 h, 29,3 % (12) CORREGIR (denominador); 7178 a 5979 (13) OK; 2476/3266/323, 10,7 % (14) OK; 42,6->34,7, 31,7->21,8, 40,1->64,5 (15) OK; PECARN/Boston (16) OK; PCR preferida Argentina (17,18) OK; PCT menor costo Colombia (19) OK; 178,35 USD (20) OK; UCI y tecnologias (21) OK; (22) no verificable.
Intro p3: (23), (24) OK; (25-27) CORREGIR (ref. 25); (28,29) OK.
Methods: (30,31) diseno OK, descuento SOLO RESUMEN; (32) OK; (33) y (22) propios; (34) CORREGIR denominador; (15), (6) fraccion elegible SOLO RESUMEN; (6) Rochester; (35,36), (37-39), (9,35,40) fuentes de exactitud: ver hallazgos 3 y 6; (41) OK; (42) 21 dias/UCI 1 dia OK (texto completo); (3) 20,3 % OK; (4) 7,08 % = 8/113; (43) SOLO RESUMEN; (44,45) NO RESPALDA RR 2,0.
Results: sin citas numericas.
Discussion: (3) 2/184 OK; (22), (19), (14) OK; (16), (17,18) OK; (46) OK; (25-27) ver hallazgo 2; (28,29) OK; (10) OK; (9) 38 IBI OK; (6) 92,0/81,6 OK; (47) 92,7/94,1 OK; (13) OK; (15) 42,6 %, retraso diagnostico <28 d OK; (34) OK; (12) "more than a quarter" OK.
Referencias cuyo texto completo se leyo: 40, 42, 38, 34.

## 5. Tablas y figuras
- Tablas principales: Table 1 (Methods, Strategies), Table 2 (Results, Main result), Table 3 (Results, Time horizon): orden ascendente correcto. Figure 1, 2, 3 tambien en orden. Figure S1 solo se cita en Results (What drives) y en la portada.
- Suplemento: orden de primera aparicion en el texto = S9, S8, S7, S4, S3, S1, S5, S2, S6 (Figure S1 despues). NO ascendente. Opcion A: renumerar por aparicion (S9->S1, S8->S2, S7->S3, S4->S4, S3->S5, S1->S6, S5->S7, S2->S8, S6->S9) en texto, S9 (encabezado y lista de suplemento), CSV, docx y build_tablas.py (no lo hice: afecta archivos de A y B). Opcion B: mantener numeracion y reordenar citas en el texto. Requiere decision del coordinador.
- La tabla CHEERS (S8) usaba nombres de seccion que no existen en el texto ("Methods: model", "Methods: costs", "Methods: horizon", etc.). En ms4_tablas_v1_C.docx los reemplace por los encabezados reales del texto (items 4-12, 14-18, 20, 22-24). No cambie la tabla CSV ni build_tablas.py: si B regenera, se pierde. Otras celdas no tocadas.
- Marcadores [REF: ...] de Tabla 1A: reemplazados en ms4_tablas_v1_C.docx: Velasco+Yankova = (35,40); Burstein+Yankova = (9,40); PECARN = (9,35,38,39) (ver hallazgo 3); Velasco+Eraslan = (35,36); Gomez = (6). Notas "MS2": reemplazadas por "cost-utility analysis (22)" en encabezados, celdas y notas (quedan 0 "MS2" y 0 "[REF" en el docx).
- Figuras: Figure1_consequences_3y.png, Figure2_annual.png, Figure3_tornado_price.png y FigureS1_specificity_sets.png abren correctamente (FigureS1: 176 782 bytes, 2113x1506 px; ya no pesa 0). Se inspecciono FigureS1 visualmente: 4 paneles (costo, falsos negativos, hospitalizaciones, muertes con bdd=0) para AAP+PCT y AAP+CRP en tres conjuntos de especificidad; legible. Nota: el archivo se llama FigureS1_specificity_sets.png, no FigureS1.png. El texto no tiene leyenda de Figure S1 en "Tables and figures"; solo la lista en "Supplementary material".
- Leyendas de Tabla 1 a 3 no citan la fuente del modelo (22) aunque las notas del docx si; opcional.
- Marcadores [AUTHOR TO ...] restantes en el texto: 14 (ver pendientes_autor.md).

## 6. Pendientes de pendientes_autor.md que esta verificacion cierra
- Item 19 (Yankova): leido en texto completo, cifras 29-60 d disponibles (ver ref. 40), mas fe de erratas.
- Item 20 (Oliveira): estancia mediana 21 d y UCI mediana 1 d confirmadas.
- Item 22 (Dionisopoulos): pais = Canada (Montreal). La moneda sigue sin especificarse en el resumen.
- Item 24 (afiliacion Roche): confirmada en PubMed para refs. 25, 26, 27.
- Item 13: tasa de Nueva York; ver hallazgo 4.
