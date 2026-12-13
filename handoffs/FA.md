# FA: figuras F4, F5A, F5B, F5, F6, F7
Salida: /home/claude/pct-program/deck/figuras/ ; scripts en deck/figuras/code/ (common.py, icons.py, f4_prisma.py, f5a.py, f5a_anim.py, f5b.py, f5.py, f6.py, f7.py).
Archivos: F4_prisma_es.png; F5A_1..5.png; F5A_animacion.gif/.mp4 (1280x720, 24 s, sin audio); F5B_pct_vs_pecarn.png (PECARN SBI); F5B_alt_pecarn_ibi.png; F5_forest_reglas_ibi.png; F6_pct_sola_metarregresion.png; F7_por_edad.png.
Fuente: table2_pooled_accuracy.csv (filas citadas en el guion) y table3_metaregression.csv (multivariable, rule vs PCT alone).
## Verificacion contra CSV (sin discrepancias en cifras del guion)
- Diap. 7, 8, 9: todas coinciden tras redondeo (OR 8,36 -> 8,4; 0,112 -> 0,11; 0,195 -> 0,20 correcto).
- Notas: AAP+PCT Sp I2 = 98,67 (guion "99%", ok). "4 de 66" (MS1 discusion): 4/66 = 93,9% vs Se agrupada 92,9%; no es contradiccion (agrupacion), pero no se dibuja en F7.
- Guion diap.9 dice Sp PECARN <=28 d 42,7: CSV 42,66, ok.
## Decisiones a confirmar
1. F5A: prevalencia 95/3838 = 2,48% -> 25 enfermos (24,75 exacto); detectados 24 (23,6), escapa 1 (1,2), sanos 975: 406 descartados (405,6), 569 falsos positivos (569,6). Cifras redondeadas a enteros, rotulado.
2. F5B: PCT sola es SBI (prev 15,7%: 157 enfermos, 80 detectados, 77 escapan, 788 descartados, 55 FP). Para comparar mismo desenlace uso PECARN SBI (k=2, n=3396, 671 casos, Se 98,75, Sp 54,42, I2 78%/94%; 198 enfermos, 196, 2, 436, 366). Esa fila NO esta citada en el guion. Alternativa con PECARN IBI (desenlaces distintos): F5B_alt_pecarn_ibi.png.
3. F4: redibujado simplificado (6 cajas + banda de advertencias, 16:9); desgloses de exclusion del original (65/62/12/9/7/6; 9/5/4/3/1/1) omitidos por legibilidad; 299, 161 y 3+23 resumidos. Cifras: 501, 202, 38, 15, 14, 29 (14 previos de Norman-Bruce 2024). Verificado aritmeticamente 501-299=202, 202-161-3=38, 38-23=15, 14+15=29.
4. F5 y F7 eje de sensibilidad: F5 empieza en 70% (rotulado). F7 solo PECARN <=28 d y AAP+PCT por edad (reglas distintas en un grafico).
## Pendiente
- Norman-Bruce Se 78%/Sp 85% [verificar] no dibujado.
- Fuente Source Sans no tenia pesos; se uso Carlito.
