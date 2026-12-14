# Handoff MS4 Opus, ronda 1 (editor internacional)

**Entregable:** ms4/review_MS4_R1.md.
**Decisión:** REVISIÓN MAYOR.

## Hechos
- **Recálculo de cifras:** 62 cifras recalculadas con código propio contra ms4/outputs/bia y ms4/code. Hay 0 discrepancias numéricas, pero 4 cifras tienen problemas de método o de rótulo.
- **Citas:** 8 verificadas en PubMed.
- **Archivos tocados:** no se modificó el manuscrito, el código ni los datos. No se hizo git push.

## Comentarios mayores (resumen)

**M1. Supuesto de muertes por bacteriemia.** El 73 % de la mediana de muertes (0,13) viene de bdd ~ U(0; 0,10). Ese supuesto no está en la Tabla 1B ni en el tornado, y lo contradice la ref. 3 (0/184 muertes).

**M2. "Specificity sets" mal rotulados.** También cambian la sensibilidad (Se 50/57, 77/78, 97/105, 113/118). El hallazgo de que AAP+CRP pierde menos IBI se debe a la Se, no a la Sp.

**M3. Rango de especificidad incoherente entre secciones.** Para AAP+PCT, el PSA usa ±0,011 mientras el tornado usa 0,388-0,706, sin fuente declarada. Los IC de Se de la Tabla 1A son Wilson sobre conteos crudos, no centrados en el punto (PECARN 0,945 con IC [0,905; 0,992]).

**M4. Faltan elementos exigidos por ISPOR/CHEERS.** No hay:
- costos unitarios SOAT;
- distribuciones del PSA;
- diagrama del modelo;
- desglose del costo por categoría.

**M5. Prevalencia de IBI sin fuente.** El modelo usa 2,5 %, frente a 1,1-1,6 % en las refs. 1-2.

**M6. Error de atribución.** La ref. 21 (Agudelo et al.) se presenta como trabajo del autor ("the author has reported"). Agente C la dio por OK.

**M7. Inconsistencia en años de vida.** Los años de vida (2,9) y la razón por año de vida usan bdd = 0, que es el extremo inferior; la regla es usar la mediana. La Tabla S9 solo trae muertes deterministas.

**M8. Fuentes de exactitud:**
- PECARN incluye una cohorte de 61-90 días y Burstein 2025, que es "sin PCT".
- AAP+CRP mezcla ANC 5200 (Burstein) y 4000 (Yankova).
- La Se 77/78 de "Montreal" no coincide con Burstein 2025 (38 IBI).

## Dudas para el coordinador y el autor
- **M1 y M3 tocan supuestos heredados de MS2** (bdd U(0; 0,10), Beta con n combinado). Decidir si se corrige solo el reporte o también el modelo, lo que afectaría a MS2.
- **Origen de la Se 77/78** de la cohorte individual de AAP+CRP.

## Revista sugerida
Value in Health Regional Issues, o Cost Effectiveness and Resource Allocation (MS2 está allí). Value in Health y PharmacoEconomics no son realistas con un comparador de cota superior.
