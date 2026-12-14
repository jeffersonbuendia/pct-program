# Revisión R4 del BIA AAP+PCT: umbrales, mortalidad y AVP

Revisor: economista de la salud senior (Opus). Fecha: 13/12/2026. Protocolo: `ms4/BIA_umbrales_protocolo.md`. No se modificó código ni datos.

## Veredicto: NO PASA (por poco)

Todas las cifras se reproducen. Reimplementé el árbol desde cero, sin importar `ms4_umbrales.py` ni `ms2_model_bia.py`: copié las constantes SOAT, la Gompertz-Makeham y las ecuaciones. La diferencia relativa máxima frente a `umbral_comparadores_puros.csv` es de 2e-14. El PSA lo recalculé desde `psa_bia_draws.csv` y coincide con los sorteos guardados (diferencia ≤ 2e-9 COP). `verify_umbrales.py` también pasa.

El análisis numérico está bien. Lo que falla es la declaración de supuestos: hay tres hechos que cambian la lectura de "AAP+PCT domina a Rochester" y no aparecen en el README. Además, dos requisitos de figuras no se cumplen. Son correcciones de 1-2 horas, sin recálculo.

## 1. Verificación numérica independiente (todas coinciden)

Combinadas, adopción plena, por 1000. Negativo = AAP+PCT tiene menos. Costo en M COP.

| Frente a | ΔCosto | ΔIBI | ΔMuertes 7,08% / 4% | ΔAVP 0% | ΔAVP 3% | ΔAVP 5% (7,08%) |
|---|---|---|---|---|---|---|
| Rochester | −101,1 | −2,225 | −0,0320 / −0,0181 | −2,45 | −0,94 | −0,62 |
| Step-by-Step | −98,1 | +0,300 | +0,0043 / +0,0024 | +0,33 | +0,13 | +0,08 |
| PECARN | −125,8 | +1,000 | +0,0144 / +0,0081 | +1,10 | +0,42 | +0,28 |
| AAP+PCR | −193,3 | +1,425 | +0,0205 / +0,0116 | +1,57 | +0,60 | +0,40 |
| Tratar a todos | −1.165,9 | +2,375 | +0,0341 / +0,0193 | +2,61 | +1,01 | +0,66 |

Otras celdas verificadas:
- LE = 76,60 / 29,46 / 19,48 años.
- f\* (analítico, y raíz numérica de ΔMuertes(f)):

| Juego | f\* | h\* |
|---|---|---|
| Combinadas | 0,4837 | 773,6 |
| REVISE II | 0,5859 | 818,4 |
| Cohortes | 0,3326 | 707,3 |

  La f de paridad de costo es 0 / 0 / 0,0988.
- Sp\* con el panel de Rochester (Se 0,80 → 0,95): 0,487 → 0,484; 0,570 → 0,566; 0,402 → 0,398.
- Barrido de Se de Rochester (Sp 0,445): con 0,72, −106,3 M, −4,63 IBI y −0,066 muertes; con 0,94, −94,5 M, +0,875 IBI y +0,0126 muertes. La inversión ocurre exactamente en Se = 0,905.
- Signo de ΔMuertes = signo de ΔIBI en 3 juegos × RRd × mort × bdd × 5 comparadores: 0 discrepancias.
- PSA frente a Rochester:
  - P(menos muertes) 0,978 / 0,969;
  - P(menor costo) 0,877 / 0,877;
  - **P(ambas) 0,857 / 0,850**;
  - fracción de ΔMuertes atribuible a bdd: 0,731.
- PSA frente a AAP+PCR: P(ambas) 0,020 / 0,028.
- Frontera costo-muertes: AAP+PCT → PECARN → AAP+PCR → TA. Los costos incrementales por muerte evitada son monótonos: 8,8 / 11,0 / 71,3 mil M COP. S1 tiene razón al dejar a PECARN en la frontera; el protocolo esperaba otra cosa.

## 2. Hallazgos que impiden mostrar el resultado tal como está (prioridad alta)

**A1. La dominancia sobre Rochester depende también de la Sp de Rochester, y eso no está declarado.**
- La Sp de 0,445 también viene solo de Gómez 2016, y la reconstruí: no está en el resumen.
- La Sp de paridad de costo es ≈ 0,487, apenas 4 puntos más.
- Con los pares que el propio S1 tabula en `umbral_Se_Rochester.csv`, AAP+PCT **cuesta más** que Rochester y pasa al cuadrante NE:
  - Aronson 2018 (0,815/0,598): **+268 M**; yo calculé +270 M solo para el año índice.
  - Karachi (0,727/0,559): **+169 M**.
- El README menciona la "Sp ajustada", pero no el cambio de signo.
- **Corrección:** declararlo en el README y en el resumen de umbrales: "el ahorro frente a Rochester exige Sp_Rochester < 0,487; con Sp ≥ 0,56 publicadas, PCT cuesta más (NE)". Aronson 2018 es de casos y controles emparejados, así que su Sp es poco fiable. Hay que decirlo también, pero no omitirlo.

**A2. La única estimación específica de 29-60 días cae del lado invertido.**
- Es Aronson 2019: Se 0,941, leída solo en el resumen.
- El README da el rango "0,815-0,941" y el ejemplo con Se 0,94, pero no dice que 0,94 es justamente la cifra de la población del modelo.
- Además, H4 concluye que Rochester rinde mejor en 29-60 d que en ≤ 90 d.
- **Corrección:** escribir de forma explícita que, con la única Se de 29-60 d publicada (resumen), AAP+PCT pierde más IBI y más muertes que Rochester (+0,9 IBI y +0,013 muertes por 1000). Por tanto, la dominancia descansa en una Se de ≤ 90 d de una sola cohorte.

**A3. En el PSA recalibrado, el IC 95% de ΔMuertes frente a Rochester cruza 0 (−0,116 a +0,0006).**
- La condición c4 se activa (`umbral_no_concluir.csv`), pero el README solo reporta P(ambas) = 0,850.
- **Corrección:** añadir el IC al lado de 0,857/0,850 e indicar que, con la mortalidad recalibrada, la reducción de muertes frente a Rochester no es concluyente.

## 3. Hallazgos de prioridad media

**M1. P(ambas) mal asignada.** `umbral_no_concluir.csv` asigna a las filas REVISE II y cohortes el P(ambas) del PSA de combinadas. Esto genera dos incoherencias:
- en la fila cohortes/Rochester, que es NE (PCT cuesta más), aparece P(ambas) = 0,857;
- en REVISE II/Step-by-Step, que es "PCT domina", aparece 0,364.

**Corrección:** poner NA y la nota "PSA solo con especificidades combinadas".

**M2. Figuras que muestran ahorro sin las muertes al lado (requisito 2):**
- `fig_consecuencias_3anios.png`: costo, IBI e ingresos, sin muertes.
- `fig_tornado_actual.png` y `fig_tornado_pcr.png`: el título da las IBI, pero no las muertes. Añadir "+0,03 / +0,02 muertes esperadas por 1000".
- `fig_umbral_f_star.png`, panel izquierdo: costo frente a muertes, sin IBI. Es aceptable porque el signo es idéntico, pero conviene una nota.

**M3. Solapes (requisito 4):**
- En `fig_consecuencias_3anios.png`, los bigotes del IC tachan las etiquetas de valor: −213,3; −529,1; −906,4; −1.283,6; 1,6; 2,2; 2,6.
- En `fig_Se_Rochester.png`, la leyenda del panel 1 tapa el inicio de la línea REVISE II.
- No encontré recortes. Las otras cinco figuras están limpias.

**M4. Distribuciones del PSA recalibrado no declaradas en el README.** La letalidad triangular (2,8-4-8%) es una elección propia; el protocolo no la fija. Solo consta en el rótulo del CSV. El rango de Se "independientes" del README (0,815-0,941) excluye Karachi (0,727), pero el barrido sí la incluye. Hay que unificar.

## 4. Lo que sí cumple

- La premisa "práctica actual ≈ Rochester" aparece como SUPUESTO de opinión de experto, a validar con panel. Consta en el README, en `umbral_f_star.csv`, en el título de `fig_umbral_f_star` y en el eje de `fig_simplex`.
- Ninguna salida rotula como "evitadas" muertes adicionales:
  - los cuadrantes SO dicen "más muertes esperadas";
  - las razones `cop_costo_por_muerte_evitada` solo aparecen en NE;
  - no hay razones en dominancia (T7 y T8 verificados).
- El README declara:
  - Se de Rochester de cohorte única (no agrupada);
  - lo leído solo por resumen;
  - DOI de P1 y P3 inferidos;
  - falta de daño por sobretratamiento (sesga a favor de tratar a todos);
  - muertes esperadas o modeladas, no contables;
  - N constante.

## 5. Correcciones priorizadas

1. A1: dependencia de la Sp de Rochester (el cambio de signo del costo) en el README y en el resumen.
2. A2: la única Se de 29-60 d (0,941) invierte la conclusión.
3. A3: IC de ΔMuertes recalibrado que cruza 0, al lado de P(ambas).
4. M2 y M3: agregar las muertes a `fig_consecuencias_3anios` y a los títulos de los tornados; mover las etiquetas fuera de los bigotes; reubicar la leyenda de `fig_Se_Rochester`.
5. M1: poner P(ambas) = NA fuera de combinadas.
6. M4: declarar la triangular de letalidad y unificar el rango de Se.

Cuando se resuelvan los puntos 1-4: PASA. No hace falta recalcular nada.
