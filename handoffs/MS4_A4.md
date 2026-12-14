# MS4_A4: v4 (respuesta a review_MS4_R2, revision menor)
Archivos (ms4/manuscript_v1): ms4_texto_v4.md, ms4_refs_v4.csv, MS4_BIA_PCT_v4.docx, ms4_tablas_v2.docx + tablas_csv/, figuras/FigureS1_model_diagram.png, figuras/FigureS2_accuracy_sets.png (regenerada), reporting_v4.py (nuevo), build_tablas.py, build_figuras.py, build_docx_v4.py, verify_v4.py, check_tablas.py (ampliado), pendientes_autor.md (seccion v4). Modelo, MS2 y CSV del BIA sin tocar. Sin git push.

| Correccion | Atendido |
|---|---|
| 1 bdd en univariante | Tabla S7: dos filas nuevas (bdd 0 / 0,10 y 0,005 / 0,05), muertes de AAP+PCT 0,0375 / 0,2458 y 0,0479 / 0,1417 con run_bia() (bact_delay_death), costo sin cambio; reproduce los valores del revisor (tambien AAP+CRP y Rochester). Results "Expected deaths" con la linea nueva (bdd explica ~74 % a 0,05). Eliminadas las frases "could not be added", "was not varied" (Methods, Tabla 1B, nota S7, limitaciones). |
| 2 Se 77/78 | Decision pendiente del autor (mismo valor en MS2). Caso base NO reemplazado. Escenarios 38/38 y 38/39 con Sp 989/1949: Tabla S12 (dos filas), Tabla S5A (dos filas), Figura S2 (circulos abiertos), Methods, Results y Discusion. Texto mantiene que 77/78 no es trazable y que la conclusion no cambia. |
| 3 Nota Tabla 3A | Inversa recalculada con los 3000 sorteos (el costo es >0 en todos; mediana AAP+PCT 0,106 [0,017; 0,357], Rochester IC inferior 0,038 en lugar de 0,039); nota corregida (ya no dice "could not be relaxed"); check_tablas recalcula la inversa de forma independiente. |
| 4 Figura S2 | 6,2 pulgadas nativas, letra 8 pt (render_check sin hallazgos a 6,2 in), signo en cada eje. |
| 5 Pagina en blanco | Eliminada (salto de pagina como propiedad del parrafo de la figura); PDF de 43 paginas con LibreOffice, revisadas todas en miniaturas; sin paginas vacias. Tabla 1 queda partida en dos paginas. |
| 6 88 % | "in one cohort of 1,000 infants with full adoption ... (about 88%; not the 3-year figure of Table 2)". |
| 7 Rochester | Abre con el hallazgo (COP 110,2 M, signo incierto, P=0,87). |
| 8 Prevalencia Velasco | Pendiente del autor, critico B en pendientes_autor.md. |
| 9 Pendientes criticos | Priorizados (A-I criticos, J-M no criticos); cada marcador tiene item. |
| 10 Revalidacion | build_tablas, build_figuras, build_docx_v4, verify_v4: citas 1-47 en orden estricto (47 refs, 0 sin citar); tablas/figuras principales y S1-S13, FS1-FS2 en orden; 0 vinetas; 2 "not a saving/structural"; 753 celdas numericas, 0 discrepancias; recalculo independiente de 80 celdas, dif. rel. max 4,4e-14; bdd, 38/38 y 38/39 verificados con formula independiente. |

Notas: 43 marcadores [AUTHOR TO ...] (27 distintos); 12 rayas largas, solo en celdas "no calculado". Para insertar la Tabla S5 se usaron etiquetas internas de supp_map.json; ninguna tabla nueva, la numeracion S1-S13 no cambia.
