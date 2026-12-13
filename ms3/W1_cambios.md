# W1 - Cambios al Manuscrito 3 (Introduction, Discussion, referencias)

Archivos nuevos: `ms3_en_sections_v2.py`, `refs_ms3_en_v2.py` (originales intactos). `check_v2.py` verifica carga, orden de citas y palabras. Resultado: importa sin error, 27 referencias, 0 problemas de orden de primera aparicion; Introduction ~620 palabras (5 parrafos), Discussion ~1300.

## Referencias nuevas (todas verificadas en PubMed: titulo, autores, revista, anio, DOI)
| Clave | PMID / DOI | Afirmacion que respalda |
|---|---|---|
| stockmann | 28158460 / 10.1093/jpids/piw091 | PCT muy baja identifica ninos hospitalizados con NAC de bajo riesgo de bacteria tipica |
| shaikh | 32911567 / 10.1002/14651858.CD009185.pub3 | PCT evaluada para distinguir pielonefritis de cistitis (Cochrane 2020) |
| weiss | 32032273 / 10.1097/PCC.0000000000002198 | Guia de sepsis pediatrica (SSC 2020): marco de la categoria "alta pertinencia" |
| vandebeek | 27062097 / 10.1016/j.cmi.2016.01.007 | Guia ESCMID meningitis bacteriana: idem |
| bradley | 21880587 / 10.1093/cid/cir531 | Guia PIDS/IDSA NAC pediatrica: marco de "pertinencia intermedia" |
| harris | 21903691 / 10.1136/thoraxjnl-2011-200598 | Guia BTS NAC pediatrica 2011: idem |
| aaputi | 21873693 / 10.1542/peds.2011-1330 | Guia AAP ITU febril 2-24 meses: idem |
| kirolos | 31541233 / 10.1093/infdis/jiz240 | 32 guias de bronquiolitis; amplio acuerdo en evitar pruebas diagnosticas innecesarias (existe corrigendum, PMID 31917442) |
| borland | 40685806 / 10.1111/jpc.70144 | Guia australasica 2025: trata biomarcadores solo en deterioro inesperado/ingreso a UCI |
| alejandre | 32929531 / 10.1007/s00431-020-03790-6 | En bronquiolitis grave en UCI (IBI 26.8%), PCT discrimina IBI mejor que PCR: uso posiblemente justificado en subgrupo |
| quinonez | 23955837 / 10.1002/jhm.2064 | Choosing Wisely, medicina hospitalaria pediatrica (incluye recomendaciones en bronquiolitis) |
| tchou | 34667087 / 10.1542/hpeds.2021-006037 | Choosing Wisely pediatrico, 5 nuevas recomendaciones |
| mullan | 38349290 / 10.1016/j.annemergmed.2024.01.007 | Choosing Wisely, medicina de urgencias pediatrica |
| schwartz14 | 24819824 / 10.1001/jamainternmed.2014.1541 | Metodo: medidas de bajo valor basadas en reclamaciones, versiones sensibles vs especificas |
| chua16 | 27940698 / 10.1542/peds.2016-1809 | Medidas pediatricas de bajo valor; estimaciones varian con la especificacion |
| chua20 | 31911477 / 10.1542/peds.2019-2325 | Idem; bajo valor segun tipo de aseguramiento |
| dorney | 36530152 / 10.1542/hpeds.2022-006792 | PCT en urgencias EE.UU.: 0.2% (2016) a 1.8% (2020); bronquiolitis 15.6% relativo a hemograma |
| bakkum | 39290182 / 10.1542/hpeds.2023-007631 | PCT en bronquiolitis x14 (2016-2022), sin asociacion con menor uso de antibioticos |

Cotter: PMID 34964049 confirmado (DOI 10.1542/hpeds.2021-005992). PubMed no devolvio paginas/e-locator; la referencia quedo como estaba.

## Que cambie
- Introduction reescrita (5 parrafos): papel de la PCT, indicaciones respaldadas, concepto y medicion de bajo valor, vacio global (clasificacion de pertinencia e indicadores; paises de ingresos medios), objetivo.
- Discussion reescrita (~1300 palabras): hallazgos; salto simultaneo de 2022 con 3 hipotesis rotuladas como tales; 2025 posible artefacto; bronquiolitis y diagnostico posterior a la prueba; baja cobertura (no equivale a subuso); comparacion con Cotter/Dorney/Bakkum; indicadores; fortalezas; 8 limitaciones; conclusion.
- Abstract: Background y Conclusions ajustados ("potentially low value", dos indicadores). Resultados y cifras intactos.
- Methods: una frase nueva que declara la clasificacion como juicio pragmatico de los autores, informado por guias, no validado; se agrego {kirolos} a la frase de bronquiolitis.
- Titulo: TITLES[4] nuevo, "Potentially low-value..." (el titulo con "Low-value" afirma mas de lo que el diseno permite). Si prefiere el original, cambiar `TITLE = TITLES[3]`.
- Ninguna cifra nueva ni analisis nuevo; todas provienen del manuscrito/outputs. Las cifras de otros estudios (Dorney, Bakkum) provienen de sus resumenes en PubMed.

## Dudas / pendientes
1. AAP 2025: no encontre actualizacion de la guia AAP de bronquiolitis en PubMed (busque varias formas). No se cito. NICE NG9 no esta en PubMed; no se cito (si la quiere, hay que citarla desde nice.org.uk con acceso verificado).
2. Guias de sepsis, meningitis, NAC e ITU se citan como marco de alcance, no como "recomiendan PCT": solo lei resumenes (el de ESCMID no tiene resumen). Antes de enviar, confirmar en texto completo que posicion toman sobre PCT, sobre todo ESCMID y SSC.
3. Osteomielitis y artritis septica: no encontre guia pediatrica verificada que respalde PCT; la limitacion lo declara.
4. "Primer estudio en un pais latinoamericano" (frase original, sin cita) conviene respaldarlo con una busqueda sistematica formal antes de enviar.
5. Declaracion de conflictos de interes sigue pendiente del autor (Declarations no tocado).
6. Dorney 2023 y Bakkum 2024 comparan encuentros hospitalarios; nuestro denominador son individuos atendidos: dejo la advertencia de no comparabilidad en el texto.
