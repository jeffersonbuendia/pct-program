# Revisión R6 (final) del BIA MS4: Rochester − alternativa (14/12/2026)

Revisor: economista de la salud senior (revisión externa). No se modificó código ni datos. Verificación con código propio (`/tmp/r6/indep.py`), que usa solo el árbol de MS2 (`ms2_model_bia.run_bia`, `ACC_POOLED`, `SOAT`) y `data/psa_bia_draws.csv`; no importa `ms4_bia`, `ms4_alias`, `ms4_umbrales` ni S1.

## Veredicto: **PASA** para mostrar al usuario (con 2 correcciones mayores antes de difundir a panel o manuscrito)

Los 9 puntos de R5 están corregidos y todas las cifras recalculadas coinciden. Quedan dos incoherencias de rotulado y de alcance del tornado central que no cambian ninguna cifra, pero conviene cerrarlas antes de que el material salga del equipo.

## 1. Puntos de R5

| R5 | Estado | Comprobación |
|---|---|---|
| C1 CSV obsoleto | Corregido | `bia_consecuencias_3anios_Rochester_central.csv` no existe y ningún `.py` lo escribe. Los 22 CSV y 11 PNG restantes los genera el código. S1 l. 84 lo menciona, pero solo como historial, bajo la nota inicial. |
| C2 columnas con doble orientación | Corregido | Ningún CSV contiene `PCT_menos_comparador`, `nuevo_menos_actual`, `ingres`, `IBI perd` ni `ahorr`. La columna es `ref_menos_alt_d_muertes_tardio`. `umbral_notas_psa.csv` dice "(Rochester - AAP+PCT)". Las coincidencias de "IBI" son "sensibilidad" o "Prevalencia IBI" (nombre de parámetro). |
| C3 guía 85.000 / 31.000 | Corregido | Ver §2. |
| C4 IC del costo y de las muertes | Corregido | La tabla trae el IC del costo, el IC de muertes (original y recalibrado), la mediana PSA y P(>0). La figura central muestra ambos IC. |
| M1 doble sentido de "práctica actual" | Corregido en README y figuras | Hay `fig_tornado_rochester` y serie Rochester en `fig_impacto_anual`. Los tornados residual PCR y h=850 rotulan "NO es Rochester". **Queda pendiente el rotulado en el CSV** (ver Mayor 1). |
| M2 `*_alternativa` | Corregido | `*_escenario_con_alternativa`, explicado en el README. 0,198 / 0,163 correctos. |
| M3 umbrales por pares | Corregido | La sección se titula "ANÁLISIS SECUNDARIO POR PARES (comparador − AAP+PCT)". Los cuadrantes se explican en texto. |
| M4 "al año" | Corregido | Títulos con "acumulado a 3 anios; cohortes anuales de 1000". |
| M5 S1 | Corregido | Nota de cambio de convención al inicio. |
| Menores | Corregidos | −0,0205; +99,9 frente a +101,1 aclarado; `cop_menos_gasto_por_*`; "AAP+PCT" en la figura de frontera; leyenda de Se_Rochester reubicada. Persisten: "AAP con PCT" en `umbral_frontera_costo_muertes.csv` y "dIBI" en la consola de `verify_umbrales.py`. |

Percentiles: en todas las columnas `p2_5`/`p97_5` de los 22 CSV se cumple p2,5 ≤ p97,5.

## 2. Recálculo independiente (37 celdas; todas coinciden con el README y los CSV)

`run_bia(P)` frente a `base_bia_per_infant.csv`: diferencia máxima 2,3e-10. La fórmula de muertes reproduce las muertes del PSA con error 4e-15. Valores a 3 años, adopción media 20/40/50%, combinadas, por 1000:

| Celda | Recalculado | README/CSV |
|---|---|---|
| Costo AAP+PCT / PCR / PECARN / SbS / TA (M COP) | +110,18 / −103,11 / −28,73 / +2,14 / −1.173,43 | igual |
| FN / hosp. / muertes AAP+PCT | +2,4475 / +112,31 / +0,0352 | igual |
| IC95% PSA costo AAP+PCT; P(>0) | −54,5 a +343,7; 0,874 | igual |
| IC95% PSA costo PCR / PECARN / SbS / TA | [−180,3; −40,7] / [−147,1; 134,9] / [−157,4; 229,1] / [−2.020,9; −592,9] | igual |
| IC95% muertes original AAP+PCT; mediana | [0,002; 0,412]; 0,114 | igual |
| IC95% muertes recalibrado AAP+PCT; mediana | [−0,0006; 0,128]; 0,029 | igual |
| Medianas recalibradas PCR / PECARN / SbS / TA | 0,051 / 0,044 / 0,034 / 0,065 | igual |
| Mediana original TA | **0,2585** (0,258456) | README dice 0,259 (CSV correcto; menor) |
| Muertes tardío Rochester, 3 cohortes | 0,1982 | 0,198 |
| Lactantes por muerte evitada | 3.000/0,0352 = 85.326; 1000/0,03196 = 31.286 | ~85.000 / ~31.000 |
| Precio de empate frente a Rochester | COP 262.166 = USD 75,59 | ~75,6 |
| Precio USD 97,03 | −81,81 M | −81,8 |
| Adopción plena, año índice | +99,95 M | +99,9 |
| Tornado Rochester: Sp PCT 0,388 / 0,706 | −325,44 / +519,25 M | −325,4 / +519,2 |
| Tornado: estancia FP 2 / 6 d | −9,19 / +229,55 | −9,2 / +229,6 |
| Tornado: precio ±40% | +181,46 / +38,90 | igual |
| Tornado: tarifa de cama ±25% | +65,70 / +154,66 | igual |
| Serie anual Rochester puro 2027–2031: costo (M) | 19,99 / 40,04 / 50,15 / 55,30 / 60,46 | igual (CSV y figura) |
| Ídem FN / hosp. / muertes | 0,445…1,335 / 20,42…61,26 / 0,0064…0,0192 | igual |

## 3. Figuras (11 PNG revisadas)

No hay recortes de texto ni solapes que impidan la lectura. Los signos son explícitos en todos los ejes y títulos.

| Figura | Hallazgo |
|---|---|
| fig_consecuencias_3anios | Correcta: acumulado a 3 años, doble IC y nota del borde inferior. Defectos: espacio vacío grande bajo el suptítulo; ticks "10,00" en FN; la leyenda dice "mort 4%" cuando el PSA recalibrado es triangular 2,8-4-8% (menor). |
| fig_consecuencias_sensibilidad_especificidad | Correcta. Sin IC (es sensibilidad; aceptable). |
| fig_tornado_rochester | Signo y caso base correctos. Ver **Mayor 2**: faltan Se/Sp de Rochester; las filas Se/Sp de AAP+PCR tienen efecto 0 sin rótulo "[efecto 0]". |
| fig_tornado_actual / fig_tornado_pcr | Rotuladas "NO es Rochester". Correctas. |
| fig_impacto_anual | La serie negra Rochester es "central" y las demás son "ilustrativas". Correcta. |
| fig_umbral_f_star | Correcta. El eje "práctica actual − AAP+PCT" se entiende como mezcla Rochester/TA bajo la premisa declarada. Decimales innecesarios en el eje x ("200,0"). |
| fig_simplex | Correcta. |
| fig_frontera_costo_muertes | Correcta (AAP+PCT). Las escalas y de los dos paneles difieren (0,07 frente a 0,04): conviene advertirlo o igualarlas (menor). |
| fig_Se_Rochester | Leyenda ya sin tapar líneas. Queda espacio vacío bajo el suptítulo (menor). |

## 4. Declaraciones obligatorias del README

| Declaración | Presente |
|---|---|
| Se de Rochester de cohorte única (Gómez 2016, 71/87, IC 0,722-0,884), pesimista | Sí |
| Premisa "práctica actual ≈ Rochester" = SUPUESTO de opinión de experto a validar con panel | Sí (guía l. 1 y sección de umbrales; también en `umbral_f_star.csv` y en las figuras) |
| Cifras de Nueva York (30.035 / 2.613.175) leídas de resumen, pendientes de verificar | Sí |
| DOI de P1/P3 inferidos sin verificar | Sí |
| Sin daño por sobretratamiento | Sí ("Límite del modelo") |
| Muertes esperadas modeladas, nunca contables | Sí |
| N constante (sobrestima N 2027-2031) | Sí |

## 5. Correcciones priorizadas

### Mayores (no bloquean mostrarlo al usuario; cerrarlas antes del panel o el manuscrito)

1. **Rotulado contradictorio del resultado central en los CSV secundarios.** En `bia_impacto_anual_por_1000.csv` y `bia_escenarios.csv`, la serie y las filas Rochester puro (las que el README y `fig_impacto_anual` llaman "central") están en `comparador = "Actual->PCT (residual Rochester, sensibilidad, ILUSTRATIVO)"`, `calibracion = "residual puro Rochester"`. Acción: separar la fila `residual puro Rochester` con un rótulo "Rochester puro (CENTRAL)" o añadir una columna `rol`, como en el CSV principal.
2. **El tornado central omite los parámetros que invierten la conclusión central.** En `fig_tornado_rochester` y en las filas "Rochester->PCT" de `bia_tornado.csv` no aparecen la Sp de Rochester (Sp* = 0,487; con 0,598 el costo pasa a −268 M) ni la Se de Rochester (con ≥ 0,905 se invierten FN y muertes). En cambio, incluye dos filas de AAP+PCR con efecto exactamente 0. Acción: añadir Sp de Rochester (p. ej. IC 0,424-0,466 de 933/2.098, más una fila de umbral 0,598 rayada) y Se de Rochester (IC Wilson 0,722-0,884), y retirar las filas de AAP+PCR o rotularlas "[efecto 0]". Mientras tanto, el README lo cubre en texto (sección Sp/Se de Rochester).

### Menores

3. Contradicción en el README: la guía l. 3 y la nota de la tabla citan "P(costo menor) = 0,87", y la sección de tornados dice que "P(costo menor) es ESTRUCTURAL ... no se cita como probabilidad de ahorro". Hay que precisar que esa advertencia aplica a PCR → PCT y a las mezclas, no a Rochester − AAP+PCT, cuyo 0,87 sí es informativo.
4. Mediana PSA original de Tratar a todos: 0,258, no 0,259.
5. `umbral_frontera_costo_muertes.csv` usa "AAP con PCT"; `verify_umbrales.py` imprime "dIBI".
6. Nombres mixtos de columnas absolutas: `muertes_tardio_escenario_nuevo/actual` y `muertes_tardio_PCT` en `bia_*`/`umbral_*` frente a `*_escenario_con_alternativa` en el CSV central. No hay doble orientación, pero conviene homogeneizar.
7. Figuras: espacio vacío bajo los suptítulos (consecuencias y Se_Rochester); decimales superfluos en ticks; "mort 4%" en la leyenda de muertes; escalas y distintas en la frontera.
8. Recomendación de presentación (no es error): el punto central de muertes (bdd = 0) queda en el borde inferior del IC. Para el usuario conviene encabezar con la mediana recalibrada (0,029) o con el intervalo, no con 0,035 solo.
