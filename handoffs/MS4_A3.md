# MS4_A3: v3 (respuesta a review_MS4_R1)
Archivos (ms4/manuscript_v1): ms4_texto_v3.md, ms4_refs_v3.csv, ms4_tablas_v2.docx + tablas_csv/ (S1-S13), FigureS1_model_diagram.png, FigureS2_accuracy_sets.png, MS4_BIA_PCT_v3.docx, verify_v3.py, recalc_independent.py, reporting_v3.py, pendientes_autor.md (items 38-46). Modelo, MS2 y CSV del BIA sin tocar. Sin git push.

| Comentario | Como se atendio / no atendido y por que |
|---|---|
| M1 bdd | Declarado U(0;0,10) en PSA vs 0 determinista (Metodos, Tabla 1B). Resumen/Resultados con mediana PSA y recalibrado (0,03); ref 3 (0/184) reconocida. bdd no existe en CSV univariantes: limitacion declarada. |
| M2 sets | Renombrados "diagnostic-accuracy sets"; hallazgo AAP+CRP vs AAP+PCT atribuido a sensibilidad en Resumen, Resultados, Discusion, Conclusiones, Tablas 3B y S12 y Figura S2 (regenerada). |
| M3 heterogeneidad/rangos | Declarado en Metodos y limitaciones; IC de Tabla 1A = Wilson sobre punto agrupado; rangos del tornado marcados sin fuente. |
| M4 costos | Nuevas tablas S3 (unitarios y episodio), S4 (distribuciones PSA), S10 (categorias y totales por escenario), Figura S1 (diagrama del modelo); CHEERS 14, 16, 17, 22 corregidos. |
| M5 prevalencia | Fuente 27/1082 (Velasco), brecha frente a refs 1-2 explicada, sensibilidad al 1,5 % aproximada; pendiente autor. |
| M6 ref 21 | Atribuida a otros autores; 0 apariciones de "the author has reported". |
| M7 anos de vida | Mediana PSA principal (10,0 sin descuento; 2,6 al 5 %); puntual como cota inferior; razon por ano de vida y Tabla S13 ajustadas. |
| M8 Se/Sp 77/78, PECARN | Se 77/78 declarada no trazable (texto, Tabla 1A, S5, pendientes); pool PECARN corregido (cohorte 61-90 d; Burstein 2025 sin PCT); dos umbrales de RAN de AAP+CRP indicados. Sensibilidad sin la cohorte 61-90 d no posible (sin conteos). |
| Menores | Resumen separa reduccion de gasto y gasto; escenario Rochester en Resumen; columna de muertes en S7; SOAT vs pagos SGSSS como limitacion; "not a saving" reducido a 2; ortografia US. Razon inversa condicionada (menor 14) no relajada: exige rehacer la PSA. Resto de menores aplicados en texto/tablas (ver verify_v3). |

Verificacion: citas 1-47 en orden estricto (47 refs, 0 sin citar); tablas/figuras principales y S1-S13, FS1-2 en orden; 0 vinetas; 0 britanismos; 10 rayas largas solo en celdas "no calculado"; check_tablas 747 celdas, 0 discrepancias; recalculo independiente 80 celdas, dif. rel. max 4,4e-14; resumen 248 palabras; 43 marcadores [AUTHOR TO ...].
