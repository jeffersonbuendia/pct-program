# Handoff MS4_A2 (Agente A, correcciones tras verificacion de citas)

Entregables en ms4/manuscript_v1/: ms4_texto_v2.md, ms4_refs_v2.csv, MS4_BIA_PCT_v2.docx, ms4_tablas_v2.docx, build_tablas.py (regenerado con el mapeo), check_tablas.py (actualizado), build_docx_v2.py, verify_v2.py, tablas_csv/ (S1 a S9 renumeradas, specs.json). Sin git push.

## Corregido
1. RR 2,0 (refs. 44-45): reescrito como supuesto del modelo (rango 1-4); refs. 44-45 solo como contexto indirecto con sus RR reales (1,6 [0,8-3,2], 1,7 [1,2-2,5], 1,5). Limitaciones ajustadas.
2. Ref. 25 (Belgica): Introduccion y Discusion distinguen UCI/sepsis (Belgica) de UCI + IRA baja (Argentina, EAU); Belgica = inversion neta de EUR 1,90 por paciente, ahorro solo con menor estancia en UCI. Quitado "adultos" y "reported savings" generalizado.
3. PECARN (37-39): version unica; Tabla 1A y texto listan Velasco (35), Burstein/Montreal (9), Aronson (38; 61-90 d), Orfanos (39); ref. 37 (<=28 d) declarada fuera del rango con [AUTHOR TO COMPLETE] sobre si contribuyo. Marcadores [REF] de Tabla 1A reemplazados por numeros.
4. Ref. 34: 11,5 por 1000 = 30 035 / 2 613 175 nacidos vivos totales; quitada la marca de verificacion pendiente.
5. Ref. 12: "17 of the 58 admitted infants (29.3%)" (Intro) y "admitted infants" (Discusion).
6. Ref. 40: erratum PMID 40562411 marcado [AUTHOR TO COMPLETE]; via CRP con ANC 4000 vs 5200; poblaciones solapadas no identicas; "not strictly like for like".
7. 87,7 % (ref. 6) y 67,0 % (ref. 15): cifras retiradas; limites 0,67/0,88 marcados para verificar. Ref. 30 (descuento): marcado [AUTHOR TO COMPLETE]. Ref. 8 anadida junto a 9 para la recomendacion AAP sin PCT.
8. Suplementos renumerados por primera aparicion (S9->S1, S8->S2, S7->S3, S4->S4, S3->S5, S1->S6, S5->S7, S2->S8, S6->S9) en texto, leyendas, tablas, CSV, CHEERS (ubicaciones = encabezados reales del texto) y busquedas (Tabla S1). Leyenda de Figure S1 anadida. Rotulo AAP+CRP en todo el material (0 "AAP+PCR"); "MS2" sustituido por "cost-utility analysis (22)" en tablas.
9. Hallazgo de especificidad: nueva subseccion de Resultados ("Specificity source and the two AAP pathways"), frase en Resumen, Discusion (parrafo 2) y Conclusiones: con cohortes individuales AAP+CRP cuesta menos (1.262,6 vs 1.056,9 M) y pierde menos IBI (0,35 vs 3,4); no se afirma que PCT sea preferible a CRP. Con REVISE II: AAP+PCT 1.502,1 M / 2,1 IBI vs AAP+CRP 887,8 M / 1,2.

## Verificacion automatica (verify_v2.py, sobre el .docx)
Citas 1 a 47 en orden estricto de primera aparicion (texto + tablas colocadas), sin referencias sin citar; tablas y figuras principales en orden (T1, T2, F1, F2, T3, F3); suplementarias citadas en orden (S1..S8, Figure S1, S9); 0 viñetas, 0 "MS2", 0 "[REF"; check_tablas.py: 691 celdas numericas comparadas, 0 discrepancias. Resumen 244 palabras con etiquetas.

## No resuelto
Marcadores [AUTHOR TO COMPLETE/CONFIRM]: 21 en el docx (portada, IETS, DANE, SOAT, TRM, protocolo, erratum, ref. 37, fraccion elegible, descuento, COI, etica, repositorio, IA, MS1-3). Ocho celdas de tablas usan el guion largo como "no calculado" (convencion de B). Oliveira, Edmond, Velasco, Gomez, Dingle siguen verificados solo por resumen o nota H3. Descripciones "Closest hits" de Tabla S1 por revisar. Titulos PubMed en mayuscula de titulo. Revision Opus de editor internacional (2 rondas) no hecha.
