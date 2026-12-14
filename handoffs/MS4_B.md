# MS4_B: tablas y figuras (Agente B)

## Entregado (ms4/manuscript_v1/)
plan_tablas_figuras.md; ms4_tablas_v1.docx (Table 1-3, S1-S8); tablas_csv/ (13 CSV); figuras/ (Figure1_consequences_3y, Figure2_annual, Figure3_tornado_price, FigureS1_specificity_sets; PNG 300 dpi); check_tablas.py; build_tablas.py y build_figuras.py (regeneran todo).
Verificacion: `python3 check_tablas.py` -> 691 celdas numericas comparadas con los CSV de ms4/outputs/bia/, 0 discrepancias, y DOCX == CSV en las 13 tablas. render_check de las figuras sin hallazgos; las cuatro revisadas visualmente.

## Hechos / decisiones
- Todas las cifras salen de ms4/outputs/bia/. Excepciones declaradas: Table 1A usa costos por lactante de MS2 (/home/claude/ms/code/ms2_outputs/table2_base_case.csv) y Se/Sp puntuales de ACC_POOLED (ms2_model_bia.py, coinciden con Table 1 de MS2); los IC de Wilson de Se/Sp los calcule desde los n de MS2 (no estan publicados; Rochester coincide con el README: 0,722-0,884 / 0,424-0,466; Sp 0,467 vs 0,466 por redondeo). check_tablas no verifica esos IC.
- Estrategia "AAP+PCR" se rotula AAP+CRP en ingles.
- Muertes: mediana PSA [IC] como cifra principal, punto bdd=0 en columna aparte con nota. Medianas/IC solo existen para especificidades combinadas; en REVISE II y cohortes individuales se muestra solo el punto ("—").
- Table 3B, filas de precio PCT: costo desde bia_tornado.csv (97.200 / 226.800 COP); el barrido de precios (S5) da 1.283,6 vs 1.283,6 en caso base con diferencia de 0,03 M por redondeo del precio (nota en S5).
- Fig 3a omite parametros con efecto < COP 1 M (estancias de bacteriemia/meningitis exactamente 0, letalidad, secuelas, etc.); estan completos en S4.
- S8 (CHEERS): secciones de ubicacion son tentativas; A debe confirmarlas contra su texto.

## Para Agente A (referencias y numeracion)
- Las columnas de fuente en Table 1A llevan marcadores [REF: ...] (Velasco, Yankova, Burstein, Eraslan, Gomez, PECARN validation cohorts); hay que reemplazarlos por numeros Vancouver segun orden de primera aparicion, y los titulos/notas de tablas y figuras cuentan para ese orden. No inserte numeros de cita en tablas para no romper el orden.
- Las notas citan "MS2" sin numero; sustituir por la cita de MS2 (submitted).

## Dudas / pendientes
1. Si la revista permite solo 5 elementos, mover Figure 2 a suplemento (plan lo contempla).
2. Pies de figura completos (n, abreviaturas, semilla PSA) los debe redactar A; las figuras llevan solo una nota breve de signo y simbolos.
3. pendientes_autor.md no creado por mi (lo gestiona A): lo pendiente de mi lado es solo [REF] y [AUTHOR TO COMPLETE: protocol availability] en S8, [AUTHOR TO CONFIRM] en COI.
4. Premisa de la poblacion nacional (6/11,5/17 por 1000 nacidos): redactada como "tasa supuesta de consultas de urgencia por fiebre a 29-60 d" segun H3_notas.md; confirmar redaccion con A.
