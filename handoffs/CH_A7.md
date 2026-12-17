# CH_A7 - Charla v7 estilo Beamer (17/12/2026)

Entrega: `deck/v7/Charla_PCT_v7_estilo.pptx` (26 diapositivas, 16:9, Calibri). Script: `deck/v7/code/build_v7.py` + `lib7.py`.

## Control
- python-pptx: 0 imágenes (pic) en las 26 diapositivas; todas con notas; ninguna fuente <11 pt.
- Renderizado con LibreOffice a PDF y revisadas las 26 diapositivas (sin cortes ni solapes en la versión final).
- Barra de título, pie de tres columnas y contador "n / 26" están en el layout (el total 26 es texto fijo del layout; el n es campo automático). La portada no lleva pie.

## Estructura (nueva -> original del autor)
1 portada; 2 hilo (orig 2); 3 PCT sola (3); 4 diagrama de flujo de 3 reglas (4); 5 forest reglas (5); 6 tabla Rionegro + 7 texto Rionegro (6, dividida); 8 serie anual (7); 9 difusión (8); 10 razón de recuentos (9); 11 modelos previos (10); 12 dispersión MS2 + 13 tabla MS2 (11, dividida); 14 tabla conjuntos + 15 texto (12, dividida); 16 especificidad + CEAC (13); 17 BIA vs tratar a todos + 18 texto (14, dividida); 19 BIA vs Rochester + 20 texto (15, dividida); 21 "lo que hace falta" + 22 "lo que hay que vigilar" (17, dividida); 23 Conclusiones (4 viñetas) + 24 No se puede decir/límites + 25 Siguiente paso (18, dividida en tres); 26 Respaldo por edad (16, movida al final). Sin COI ni gracias.

## Figuras redibujadas nativas (todas)
- Con formas/líneas/cuadros de texto: forest PCT sola + OR (2 paneles, eje log), forest reglas Se/Esp, diagrama de flujo de las 3 reglas (el original era imagen), dumbbell de especificidad, 3 paneles BIA vs tratar a todos, 3 paneles BIA vs Rochester.
- Gráficos nativos de PowerPoint: serie anual (líneas), difusión (2 barras horizontales), distribución por diagnóstico (barras) + razón de recuentos (columnas), dispersión costo vs IBI (XY), CEAC (XY líneas), respaldo por edad (columnas con barras de error personalizadas).
- Tablas nativas: Rionegro, modelos previos, MS2, conjuntos de exactitud.

## Cifras: de dónde
- Texto, tablas y rótulos: copiados de `Charla_final_autor.pptx` (texto) y verificados contra `notas_oradora_v6.md`.
- Forest reglas y respaldo por edad (estimaciones e IC): `ms1_outputs/table2_pooled_accuracy.csv`. PCT sola (50,8 / 93,5) y OR (8,36; 0,11): tabla MS1 y notas v6.
- Serie anual 2015-2024 y distribución por diagnóstico: `ms3/outputs_v4/S3_share_by_year.csv`, `S16_table1_by_group_plausibility.csv`. Razón 199/210 y 1.691/469: código v6 (0,9 y 3,6).
- Difusión (164, 88, 19, 8,6, 1,6; 34,1, 55,6, 69,3, 65,4, 87,5 %): `fig_v6.py` (coincide con la imagen del autor).
- CEAC: `ms2_outputs/fig3_ceac.csv`. Dispersión MS2: costos y IBI de la tabla del autor.
- BIA: `deck/v6/code/datos_ms4_vs_tratar_a_todos.csv` y `datos_ms4_vs_Rochester.csv`.

## Cambios de texto
- Ortografía/títulos: "Qué ocurría...", "patologías", "Resultado de la simulación de Monte Carlo", "La ruta AAP con PCT es la opción costo-efectiva en el caso base" (el original decía "AAP +PCT"; usé "AAP con PCT" por coherencia).
- Notas: v6 en la primera diapositiva de cada grupo; en la segunda, "Continuación..." + 2-3 líneas. Referencias "diapositiva N" renumeradas; la nota 2 reescrita con la nueva numeración; la nota 24 añade la declaración de COI breve al cierre (como pedía la nota v6).
- Texto nuevo menor (no cifras nuevas): subtítulos de nivel 2 reformulados desde el texto del autor; pies de fuente con referencias a tablas tomadas de las notas v6.

## Limitaciones
- Los bloques de una sola frase (conclusión de la diapositiva 3 y 4, líneas de las diapositivas 8, 9, 16 y respaldo) quedan como una línea de pie bajo la figura en lugar de diapositiva aparte, para no pasar de ~26.
- La figura "MS4 sensibilidad a exactitud" que menciona el brief no existe en el deck del autor (solo en v6); no se incluyó. Si se quiere, se agrega como diapositiva 27.
- Tablas con 16-20 pt; figuras con rótulos 14-16 pt; conclusiones (23) con 4 viñetas largas a 24/19 pt.
- Verificado en LibreOffice; abrir en PowerPoint y revisar rápido etiquetas de datos del gráfico XY (posición) y las barras de error del respaldo. Sin git push.
