# Handoff MS4 Opus, ronda 2

**Entregable:** ms4/review_MS4_R2.md.
**Decisión:** REVISIÓN MENOR. Con las 10 correcciones cerradas, se puede enviar sin otra ronda completa.

## Hechos
- **Recálculo:** 104 cifras recalculadas con un motor independiente: episodios, secuelas, categorías S10A, prevalencia 1,5/4 %, columna de muertes S7, Wilson de la Tabla 1A, sets de exactitud, años de vida con mediana 10,0, razones por año de vida y medianas nacionales. **0 discrepancias.**
- **Revisión visual:** docx renderizado a PDF (43 páginas). La p. 42 sale en blanco. La Figura S2 queda con letra de unos 5 pt. La Figura S1 es correcta y coincide con el código.
- **Estado de los mayores:**
  - Resueltos: M2, M3 (como limitación declarada), M4, M6, M7.
  - Parciales: M1 (bdd sigue fuera del análisis univariado con una justificación incoherente: es un término de la ecuación cerrada), M5 (el 27/1.082 de Velasco no se puede verificar en el resumen) y M8 (77/78).
- **Menores:** 13 resueltos o pendientes solo del autor, 2 parciales (10, 12), 1 no resuelto aceptable (14) y 1 que depende del autor (17: 41 marcadores).

## Origen de 77/78
- **Dónde aparece:** desde el código de MS2 (ms/code/ms2_cua_analysis.py, línea 230), sin fuente.
- **Qué cuadra y qué no:** la Sp 989/1.949 sí es Burstein 2025, pero la Se 77/78 no corresponde a esa cohorte (38/38).
- **Posibles fuentes, sin verificar** (no tienen resumen en PubMed): PMID 35578916 (Burstein 2022) y PMID 40081451 (Marom 2025).
- **Reemplazo propuesto:** con 38/38 el resultado no cambia (COP 1.263,2 frente a 1.262,6 M; 0 frente a 0,35 falsos negativos). Por eso el reemplazo es la corrección obligatoria 2.
- **Trato en el texto:** honesto; lo declara no rastreable en 5 lugares.

## Correcciones obligatorias (resumen)
1. bdd en la Tabla S7.
2. 77/78 sustituido por 38/38.
3. Nota de la Tabla 3A.
4. Fuente de la Figura S2.
5. Página en blanco.
6. Rótulo del 88 %.
7. Primera oración del escenario Rochester.
8. Verificar la prevalencia de Velasco.
9. Pendientes críticos del autor (erratum, SOAT, TRM, IETS, DANE 453.901 frente a 445.011, PECARN, fracción elegible, descuento, declaraciones).
10. Regenerar y verificar.

## Revista
Value in Health Regional Issues como primera opción; Cost Effectiveness and Resource Allocation o BMC Health Services Research como alternativas.

No se modificó el manuscrito. No se hizo git push.
