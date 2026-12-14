# H3 - Poblacion elegible para el BIA (lactantes 29-60 d con fiebre; elegibles AAP 2021)

Fecha: 2026-12-13. Detalle por dato en H3_poblacion_elegible.csv.

## Hallazgos principales
1. Colombia, denominador por edad: NO ENCONTRADO. Gutierrez 2012 (verificado en texto completo): 9.711 consultas de urgencias pediatricas, 346 con fiebre (3,56%), 101 FSF <36 m (1,04%; IC 0,86-1,26). El articulo NO da el denominador por edad; solo n=14 en el grupo "1 a 3" meses (14/101 = 13,9% de los casos). 14/9.711 = 1,44 por 1.000 consultas pediatricas (IC 0,86-2,42; calculo propio). Limites del grupo "1-3 meses" no definidos en dias; no equivale a 29-60 d; sin criterios AAP.
2. Londono 2019 (Fundacion Cardioinfantil) excluye <3 meses: FSF 3-36 m = 0,13-0,14% de las consultas. No sirve para el grupo objetivo.
3. Datos propios Rionegro 2015-17 (.dta y Trop Doct/Turk Arch): 9/137 FSF 0-36 m eran <3 m (6,6%); sin denominador.
4. Mejor dato por nacidos (internacional): Nueva York 2012-2023 (J Pediatr 2025;282:114578), 66.692 lactantes sanos a termino evaluados en urgencias por fiebre a 8-90 d sobre 2.295.788 nacidos sanos a termino: 29,0/1.000. Por edad (mi calculo desde Table 1): 29-60 d = 30.035 -> 13,1/1.000 nacidos sanos a termino (11,5/1.000 sobre 2.613.175 nacidos totales). Advertencia: identificacion por codigos ICD con sensibilidad 49% (67% con codigos adicionales), especificidad 92% -> posible subestimacion (hasta 19,5-26,7/1.000). Tabla 1 y sensibilidad las lei via resumen de la pagina PMC; verificar contra el PDF antes de citar.
5. Proporcion elegible: PHIS 2019-23 retiene 67,0% (33.736/50.365) de encuentros 8-60 d con dx de fiebre tras excluir foco, UCIP, transferidos, enfermedad cronica compleja (no aplica criterio de termino ni T>=38). Gomez 2016 (FSF <=90 d, Espana/Italia/Suiza): previamente sanos 85,9%, buen aspecto 87,7% (producto 0,75 bajo independencia, supuesto). Registro espanol 2024: mal aspecto 2,5% (65/2.565).
6. 29-60 d es 45% de visitas 8-90 d en NY y 69,5% de las 8-60 d en PHIS.
7. NO ENCONTRADO: tasa por nacidos en Colombia o Latinoamerica; proporcion AAP-elegible colombiana; tasas poblacionales de Reino Unido, Australia, Paises Bajos. NHAMCS (~180.000 visitas/anio <=90 d) no tiene denominador de nacimientos. Alder Hey (0-3 m = 1,98% de febriles <16 a) es solo contexto.

## Propuesta para sensibilidad (todos SUPUESTO; ningun dato colombiano)
| Parametro | Bajo | Base | Alto |
|---|---|---|---|
| Consultas urgencias por fiebre 29-60 d, por 1.000 nacidos vivos (ya sanos y a termino) | 6 | 11,5 | 17 |
| Proporcion elegible AAP sobre esas consultas | 0,67 | 0,77 | 0,88 |
| Elegibles por 1.000 nacidos | 4,0 | 8,9 | 15,0 |
| Con 445.011 nacidos (DANE 2024pr) | ~1.790 | ~3.940 | ~6.660 |

Racional: base = transferencia directa de NY; alto = NY corregido por sensibilidad ICD 67%; bajo = 50% de base (arbitrario, supuesto de menor uso de urgencias). Proporcion: bajo = PHIS, alto = buen aspecto de Gomez, base = punto medio. Para evitar doble conteo, el criterio "a termino" ya esta en el numerador NY; si se parte de todos los febriles, usar 0,67/0,75/0,85.

## Transferibilidad y cautelas
- NY: poblacion asegurada, alto uso de urgencias, FSF no estricta (ICD), solo ED. Colombia: acceso heterogeneo, RIPS inespecifico; la tasa colombiana real puede diferir en ambas direcciones.
- Natalidad DANE: 573.625 (2022), 515.549 (2023; leido del grafico segun resumen), 445.011 (2024pr; en texto). Fijar el anio de la cohorte.
- DOIs de Pediatrics 2025 (068028) y 2024 (064342) inferidos del nombre de archivo; DOI de Gutierrez 2012 no encontrado.
- No se leyeron los apendices; Kuppermann 2019, Hui 2012, Aronson 2018/19, Powell 2018, Biondi 2019: no aportaron denominador por nacidos en lo revisado (Powell/Aronson no recuperados en PubMed con las consultas usadas).
