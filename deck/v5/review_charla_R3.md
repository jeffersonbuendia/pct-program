# Revisión editorial R3: Charla_PCT_v5.pptx (17/12/2026)

Revisor: editor senior (estricto). Material: Charla_PCT_v5.pptx renderizado de nuevo a PDF (23 páginas), guion_charla_v5.md, handoffs/CH_A5.md, deck/v5/code/*.csv, ms4/outputs/bia (tratar a todos y ref_Rochester), ms3/outputs_v4 (S3, S4, S11, S12, S13), ms2_outputs/fig3_ceac.csv, MS4 texto v6_C. No se editó el pptx.

## Veredicto

**Aceptable con correcciones mayores (5) antes del jueves.** Se aplicaron bien los 13 comentarios del autor en orden y contenido, y las cifras son correctas: 36 de 36 recalculadas coinciden. Los problemas son de interpretación, no de cálculo. (a) d20 presenta como hallazgo una ventaja en falsos negativos frente a Rochester que el propio MS4 dice que no se sostiene con la sensibilidad de otra cohorte. Además omite justo la alternativa (AAP con PCR) que tiene la mayor ventaja en falsos negativos. (b) d4 lee los OR como si fueran cambios en la sensibilidad y la especificidad. (c) El título de d8 afirma un hecho («la PCT aún no se usaba») que los datos no sostienen. (d) Las muertes desaparecieron de las cifras del MS4 sin dejar en pantalla ninguna magnitud. (e) Las conclusiones no recogen el resultado frente a Rochester. En una charla patrocinada por el fabricante, (a) y (d) son los puntos que un auditorio crítico atacaría primero.

## Recálculo (36 cifras; todas coinciden salvo lo indicado)

- d12 (S4, J20-J22): 2015-2021 199/210 = 0,95; 2022-2024 1.691/469 = 3,61. Por año: 3,84, 3,89 y 3,28. Tasas 2022-2024: 3,535 y 21,23 por 1.000; razón 6,0; razón de tasas 0,1665 [0,150-0,185]. 2024: 26,3 y 4,4. Numerador acumulado 1.890 = S11. OK.
- d9 (S3/S12): 9 (2015), 60 (2016), 2.018 (2024); R50 <1 año 128 (2024) y 426 (2015-2024). OK. El recuento de 2017 es 63 y no se cita.
- d11: 30,69 % (1.890/6.158); 26,3/2,4/4,4. OK. **«2025 provisional, bronquiolitis 33,5 %» no aparece en outputs_v4**: S3 da 35,95 % para 2025. Verificar.
- d14/d15 (MS2): 91.951/8.654 = 10,63; 118.700/8.654 = 13,72; 828.891/8.654 = 95,78; ΔIBI 2,4−1,4 = 1,0 y 1,4−1,0 = 0,4. Step-by-Step (2,1; 582) queda por encima de la recta AAP con PCT a PECARN (564,8 en x = 2,1), lo que es coherente con dominancia extendida. OK.
- d17: en la curva CEAC el valor en USD 8.654 es 85,3 % (interpolado 85,6/84,1). El texto dice 85,2 % (fracción de la PSA, abstract de MS2). Es aceptable, pero conviene unificar en «85 %».
- d18 (bia_TratarATodos, combinadas, CENTRAL, media, 3 años, MS2 original): AAP con PCT 1.283,6 M [562,9; 2.318,5], 594,6 hospitalizaciones, +2,61 falsos negativos. AAP con PCR 1.070,3/468,1/1,05. PECARN 1.144,7/536,7/1,51. Step-by-Step 1.175,6/584,7/2,28. Rochester 1.173,4/482,3/5,06. 9.081,1 a 7.797,5 M. Por 1.000 manejados: 594,6/1,1 = 541 y 2,6125/1,1 = 2,4. USD 370.000 coincide con MS4. OK.
- d19: 1.502/888, 1.057/1.263; falsos negativos 2,1/1,2 y 3,4/0,35; hospitalizaciones 682/395 y 504/545 (según el guion; coinciden con MS4 Resultados). OK.
- d20 (ref_Rochester, 3 años acumulado): AAP con PCT 110,2 M [−54,5; 343,7], P = 0,874, 112,3 hospitalizaciones, 2,45 falsos negativos menos [0,09; 5,61]. PECARN −28,7/54,4/3,55. Step-by-Step 2,1/102,3/2,78. OK. **No mostrado:** AAP con PCR −103,1 M [−180,3; −40,7], −14,2 hospitalizaciones y **4,02 falsos negativos menos [1,72; 7,28]**, la mayor ventaja de las cuatro.
- umbral_Se_Rochester.csv (combinadas): la conclusión se invierte desde Se_Rochester 0,91. **Con 0,927 (Aronson 2019, citado en MS4) AAP con PCT tiene 0,55 falsos negativos más que Rochester.**
- Muertes (solo en notas): AAP con PCT frente a tratar a todos, 0,038 más (determinístico); mediana PSA 0,131 [0,023; 0,349]. Frente a Rochester: 0,035 menos (determinístico) y mediana 0,114.
- d6: 24,75 × 0,952 = 23,6 → 24; 975 × 0,416 = 406; 569. OK.

## Hallazgos mayores

**M1. d20: la ventaja en falsos negativos frente a Rochester se presenta como resultado.** El título dice «… y menos falsos negativos». El 0,816 sale de una cohorte. MS4 (Discusión) escribe: «If the higher figures are right, Rochester would miss fewer IBI than AAP+PCT, and the advantage … would not hold». La diapositiva dice «desaparece», cuando en realidad se invierte con 0,927. Corrección:
- Título: «Frente a Rochester como práctica actual: gasto menor pequeño e incierto y menos hospitalizaciones; los falsos negativos dependen de la sensibilidad de Rochester».
- Segunda viñeta: «Con la sensibilidad de Rochester de otra cohorte (92,7 %), AAP con PCT tendría más falsos negativos que Rochester (0,55 más en 3 años)».

**M2. d20 omite AAP con PCR, lo que rompe el «mismo análisis comparativo» que pidió el autor (comentario 10) y produce sesgo de selección.** d18 muestra cinco alternativas; d20 muestra tres y deja fuera la única que, frente a Rochester, cuesta más y detecta más. Además, la nota del orador da el costo de AAP con PCR («103 millones más») pero calla que es la que menos falsos negativos tiene (4,0 menos). Corrección: añadir la fila AAP con PCR a los tres paneles (−103,1 M; −14,2; 4,02 menos) y reescribir la nota con las tres cifras.

**M3. d4: los OR se leen como cambios en la sensibilidad y la especificidad.** «La sensibilidad se multiplica por 8,4 y la especificidad se reduce a una décima» es falso: son razones de odds. Aplicadas a la PCT sola, la sensibilidad pasa de 50,8 % a unos 90 % y la especificidad de 93,5 % a unos 61 %. Corrección: «Dentro de una regla, la sensibilidad sube de ~51 % a ~90 % y la especificidad baja de ~94 % a ~61 % (OR 8,4 y 0,11; metarregresión no prespecificada)». Es un cálculo ilustrativo y debe declararse así.

**M4. d8: «cuando la PCT aún no se usaba» no está soportado como afirmación.** (i) S3 cuenta solo los recuentos ligados a diagnósticos clasificados (excluye R50), no todo el uso de PCT. (ii) Un recuento bajo en RIPS no demuestra ausencia de uso, por el subregistro de procedimientos. (iii) No hay dato del centro de Rionegro. (iv) Falta 2017 (63 recuentos). Que la cohorte no midiera PCT es compatible con que no estuviera disponible, pero no lo prueba. Corrección:
- Título: «Rionegro 2015-2017, antes de la difusión de la PCT: …».
- Recuadro: «La cohorte midió PCR, no PCT; en los registros nacionales la PCT casi no aparecía (9, 60 y 63 recuentos en 2015-2017)».
- El autor debe confirmar si la PCT estaba disponible en su centro. Si no lo estaba, puede decirlo de palabra como dato propio.

**M5. Muertes: se quitaron de las figuras sin dejar ninguna magnitud en pantalla.** El cambio cumple el pedido del autor y no crea por sí solo un mensaje de «ahorro»: el gasto siempre va con los falsos negativos y la palabra «ahorro» no aparece salvo en «no se puede decir». Pero d22 menciona «las muertes esperadas del modelo» sin que el auditorio haya visto qué son ni cuántas. Además, la tabla de MS2 (d14) sí muestra muertes por 1.000, de modo que la omisión en MS4 parece selectiva. Corrección mínima, sin figura: una línea de pie en d18: «El modelo estima además 0,04 muertes esperadas más en 3 años con AAP con PCT frente a tratar a todos (mediana PSA 0,13; 0,02-0,35), con un supuesto de mortalidad sin fuente directa». En d22, sustituir «las muertes esperadas … dependen de un supuesto sin fuente» por «el modelo estima <0,4 muertes adicionales esperadas en 3 años, con un supuesto sin fuente directa».

**M6. d22 no cierra el comentario 10.** La línea «Adopción» no menciona Rochester, y la de «No se puede decir» («que el gasto menor valga para la práctica real») choca con d20, que trata precisamente de la práctica real. Corrección en «Adopción»: «… frente a una práctica tipo Rochester, gasto menor pequeño e incierto (P = 0,87) y menos hospitalizaciones; el balance de falsos negativos depende de la sensibilidad de Rochester». Cambiar «que el gasto menor valga para la práctica real» por «que el gasto menor frente a tratar a todos sea el de la práctica real».

## Hallazgos menores

1. d12: las barras de 2015 (2,0 = 2/1) y 2016 (2,6 = 21/8) descansan en recuentos ínfimos y sugieren que antes de 2022 la razón ya superaba 1, lo que contradice el 0,9 del texto. Mostrar dos barras (2015-2021 frente a 2022-2024) o rotular n bajo cada barra. Falta la etiqueta 2024 en el eje. El rótulo «0,9» se monta sobre la línea punteada.
2. d12/d22: el numerador es J20-J22 (bronquitis aguda, bronquiolitis e IRA baja no especificada). Usar «bronquiolitis/IRA baja» como en d11.
3. d5: los umbrales de PECARN (PCT ≤0,5; neutrófilos ≤4.000) son la versión actualizada; el original era ≤1,71 y ≤4.090. Añadir «(umbrales actualizados, usados en el modelo)». En los tres recuadros, los criterios deberían ir como subviñetas: ahora tienen el mismo nivel que la frase introductoria.
4. Rochester y «tratar a todos» se usan como comparadores (d14-d20) sin haberse definido. Añadir una línea en d5 o en d14: «Rochester: criterios clínicos y de laboratorio sin PCT; tratar a todos: hospitalizar y dar antibiótico a todos».
5. d15: en la viñeta, «quedan descartadas» debe ser «dominada (Rochester) y con dominancia extendida (Step-by-Step)». Aclarar que la frontera está dibujada en IBI, pero que la dominancia y los múltiplos del umbral son por AVAC. La etiqueta «PECARN» roza la línea discontinua.
6. d17: el título atribuye todo a la especificidad. En cohortes individuales también cambia la sensibilidad (98,7 frente a 87,7), y MS4 atribuye la inversión a la sensibilidad. Opciones: «depende de la exactitud asumida» o indicar que el panel izquierdo varía solo la especificidad.
7. d16: el † no dice, a diferencia de d19, que los conteos de PCT no se reverificaron; unificar.
8. d18: las cifras van al final del bigote (por ejemplo, «1.284» a la altura de 2.300 en el eje) y se leen como el extremo. Ponerlas dentro de la barra o junto a su extremo.
9. d20: la etiqueta «Falsos negativos adicionales (negativo = menos)» con barras negativas es poco intuitiva y el signo de PECARN en gasto (−29) confunde. Usar «falsos negativos evitados frente a Rochester» con valores positivos y «gasto menor (negativo = gasta más)».
10. d10: solo texto, con el 40 % inferior vacío. El autor la quería como evidencia visual de entrada heterogénea en el mercado; falta un gráfico (pequeños múltiplos por enfermedad). Además, «2.053 pruebas en 2023» al lado de los 1.764 recuentos del MS3 en 2023 (d9) desorienta aunque la nota diga «no comparable»: decirlo de palabra.
11. d4: «PCT sola» corresponde a IBG (2 estudios); d6 y d7 hablan de IBI. Ya está rotulado; basta con remarcarlo de palabra.
12. d17: unificar 85,2 % (texto) y 85 % (figura).
13. Notas de d18: «mediana de 0,03 a 0,13» mezcla la mediana recalibrada (0,034) con la original (0,131); el determinístico original es 0,038. Decirlo así.

## Legibilidad (≥18 pt)

Revisado con python-pptx: el cuerpo de texto está a 18 pt o más en todas las diapositivas. Quedan por debajo:
- las celdas de las tablas de d8 (14-16 pt) y d14 (16-17 pt);
- las fuentes y pies, a 14 pt (aceptable);
- el texto de las figuras, unos 13-16 pt efectivos (d20 es la más pequeña, ancho 10,6 in).

No hay texto cortado ni solapes graves. d18 y d20 llevan un subtítulo gris de tres o dos líneas encima de la figura: recortarlo a una línea.

## Tiempo

Las notas suman unas 1.900 palabras, que a 120 ppm son unos 16 min de voz. Con la lectura de las figuras, 22 diapositivas en 27,5 min solo caben sin margen. d12, d16, d17, d18 y d20 tienen notas de 108 a 175 palabras para 1-2 min. Propuesta para bajar a unos 25 min, con 20 diapositivas:
1. Fusionar d14 y d15 (tabla y figura en una diapositiva, como pedía literalmente el comentario 5): figura de frontera a la izquierda y tabla reducida (costo, IBI, muertes, ICER) a la derecha. Ahorra ~1:15.
2. Fusionar d11 y d12: barras de proporción con la razón de recuentos 0,9 → 3,6 en dos barras. Ahorra ~1:00.
3. Recortar d3 a 0:40 y d2 a 0:40.

Si no se fusiona nada, acortar las notas de d18 y d20 a ≤120 palabras.

## Lista exacta de correcciones (por orden de prioridad)

1. d20: cambiar el título y la segunda viñeta según M1.
2. d20: añadir AAP con PCR a la figura (−103,1 M; −14,2; 4,02 menos) y a la nota (M2); regenerar datos_ms4_vs_Rochester.csv.
3. d4: reescribir la segunda viñeta (M3).
4. d8: cambiar título y recuadro (M4); añadir 63 (2017); el autor confirma la disponibilidad local.
5. d18: añadir la línea de pie de muertes (M5); d22: reescribir «Límites» con la magnitud.
6. d22: añadir Rochester en «Adopción» y corregir «No se puede decir» (M6).
7. d12: agregar por periodos o rotular n; poner la etiqueta 2024; «bronquiolitis/IRA baja» en d12 y d22.
8. d5: rotular los umbrales como actualizados; usar subviñetas; añadir la definición de Rochester y de tratar a todos (aquí o en d14).
9. d15: «dominada / dominancia extendida»; nota de que la dominancia es por AVAC.
10. d17: ajustar el título (exactitud, no solo especificidad); 85 % en ambos lugares.
11. d16: unificar el † con d19.
12. d18 y d20: etiquetas de valor junto a la barra; signos y rótulos del panel de falsos negativos en d20.
13. d10: añadir un gráfico por enfermedad.
14. d11: verificar el 33,5 % de 2025 (S3: 35,95 %).
15. Tiempo: fusionar d14+d15 y d11+d12, o recortar las notas de d18 y d20.
