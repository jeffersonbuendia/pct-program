# W2 — Decisiones del autor y pendientes (Manuscrito 3, v3)

## Urgente (bloquean el envío)
1. **Códigos CIE-10 exactos de numerador y denominador.** No están en el script ni en los outputs (solo etiquetas de grupo). Retiré todos los rangos del texto y dejé `[AUTHOR TO CONFIRM…]` y la Tabla S1 como plantilla. Recomendación: abrir las consultas del cubo SISPRO, copiar la lista exacta por grupo y fecha, y verificar que numerador y denominador usen la misma. Si no coinciden, las tasas, la razón y los APC de alta plausibilidad no son interpretables y se necesitan datos nuevos (el manuscrito no se salva solo con redacción).
2. **Ética.** Marcador abierto. Recomendación: pedir al comité de la UdeA constancia de exención (datos agregados públicos).
3. **Conflictos de interés.** Marcador abierto. Dato de memoria que debes valorar: contrato como modelador de economía de la salud para AbbVie (mar 2024–mar 2025) y la master class sobre PCT patrocinada por Thermo Fisher (17 dic 2026); Thermo Fisher fabrica ensayos de PCT. Recomendación: declararlos con los 36 meses previos y la fecha, sin minimizar.
4. **Repositorio con DOI** (OSF/Zenodo): subir `ms3_rips_pct_analysis.py`, `ms3_sensitivity.py`, `outputs/`. Falta el DOI para Declarations.

## Decisiones de contenido (mi recomendación entre paréntesis)
- **Mensaje central** cambiado: indicador principal = razón de tasas; la proporción es secundaria; "un tercio" = volumen, no propensión (acepta; es lo que sostienen los datos).
- **Título** nuevo (TITLES[5], sin "appropriateness indicators"). Alternativa: TITLES[4].
- **Hipótesis AAP 2021 del lactante febril**: el escalón de 2022 es parecido en <1 año (×5.5) y 1–17 años (×4.8); no la confirma ni la descarta, y no se separan <90 días. (Mantener como hipótesis; no escribir más.)
- **Corte 2022** en el modelo segmentado es post hoc: nivel RR 1.95 (1.15–3.33). Rotulado exploratorio. (Mantener así.)
- **Resolución de RIPS/factura electrónica** (R1.9): no pude verificar número ni fechas; dejé marcador. (Verificar en MinSalud o eliminar la hipótesis.)
- **SSC pediátrico 2026** (PMID 41869844): existe, pero no pude comprobar qué dice de la PCT. (Leer el texto completo; si dice algo útil, citarlo en lugar de Weiss 2020.)
- **Guías BTS 2011, IDSA/PIDS 2011, ESCMID, AAP-ITU 2011**: eliminadas. No pude verificar su postura sobre PCT (sin texto completo accesible). (Si quieres discutir neumonía, lee BTS/IDSA y reincorpóralas con cita exacta.)
- **Cotter vs Colombia**: el revisor dio ~2.6% en sepsis 2024; mis datos dan 7.0% (69.9/1000). Revisar si el revisor usó otro denominador. El texto usa mi cifra con la advertencia de denominadores distintos.
- **Figura S1 (diagrama de flujo)**: solo está la leyenda; los números están en `outputs/S9_flow_counts.csv`. Falta dibujarla.
- **Figura 1** regenerada (`outputs/figure1_v3.png`), 3 paneles; el DOCX debe usar esa ruta (ya en FIGURES).
- Email y ORCID: pendientes.

## No resuelto
- Unidad de análisis: no se pueden obtener personas únicas con el cubo extraído; solo declarado.
- Sin separar J09–J12 (influenza/neumonía viral) del grupo intermedio, ni <90 días.
- Valores 53.1% varones y 41.0% <1 año siguen la verificación del script original (no recalculados en `ms3_sensitivity.py`).
- Una búsqueda sistemática documentada permitiría reintroducir "primer estudio en Latinoamérica"; hoy está eliminado.
