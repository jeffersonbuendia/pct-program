# H4. Sensibilidad de Rochester para IBI (13/12/2026)

## Origen del 0,816 (verificado en codigo y PubMed)
- `ms4/code/ms2_model_bia.py` ACC_POOLED: 'Rochester': (0.816, 0.445, (71,16), (933,1165)); idem cea/model_v2.py. MS2 (ms2_en_sections.py linea 58, Table 1 linea 149): "Rochester accuracy came from the Step-by-Step validation {gomez}", Beta n=87/2098. NO es un metaanalisis agrupado: es una sola cohorte (README/protocolo lo llaman "71/87 agrupadas", impreciso).
- Gomez 2016 (PMID 27382134, DOI 10.1542/peds.2015-4381): prospectivo, 11 urgencias europeas, <=90 d, fiebre sin foco, IBI = cultivo positivo en sangre o LCR, 87/2185 IBI. Abstract: Se 81,6%, VPN 98,3%, 16 mal clasificados. Sp 0,445 no esta en el abstract; la reconstrui (933/2098) y cuadra con VPN (933/949=0,983). IC Wilson calculados por mi: Se 0,722-0,884; Sp 0,424-0,466.
- Poblacion mixta <=90 d (incluye neonatos y 61-90 d), no restringida a 29-60 d ni a buen aspecto estricto; no hay Se especifica 29-60 d en MS2.

## Estimaciones independientes (solo resumen PubMed salvo indicacion; NINGUNA en texto completo)
- Aronson 2019 (29406479): Se IBI 92,7% (84,9-96,6), <=60 d; 29-60 d 94,1% (80,9-98,4); <=28 d 91,7%. Retrospectivo, 82 IBI, buen y mal aspecto no claro.
- Aronson 2018 (30425130): Se 81,5%, Sp 59,8% (controles emparejados); >28 d Se 83,6%.
- Mintegi 2014 (23851127): 5 IBI mal clasificadas de 48 (Se ~0,896 derivada), <3 m.
- Hui 2012 (24422856): criterios combinados Se SBI 84,4-100%, Sp 26,6-69%; Rochester mas exacto en neonatos que en mayores.
- Karachi 2026 (43155010): Se 72,7%, Sp 55,9% (SBI, n=135; poco aplicable).
- Kuppermann 2019, Powell, Biondi, Velasco, Norman-Bruce: no recuperados (busquedas PubMed estrictas devolvieron 0); no verificados.

## Juicio
- 0,816 es razonable pero en el extremo PESIMISTA de lo publicado para IBI: otras cifras IBI van de 0,82 a 0,94, y la unica estimacion 29-60 d (0,941) es mas alta. Rango plausible IBI: ~0,80-0,94 (IC amplio, base 0,72-0,88). Usar 0,816 como cota inferior y ~0,93 como escenario alto en sensibilidad.
- Definicion: para IBS (incluye ITU) las Se de Rochester suelen ser mas bajas que para IBI en conjunto con ITU; el SBI_SENS=0,971 del modelo no se verifico aqui.
- Edad: Rochester rinde mejor en 29-60 d que en <=28 d y en <=90 d mezclado (Hui; Aronson), asi que aplicar 0,816 de <=90 d a 29-60 d probablemente subestima Se. Consecuencia: la conclusion BIA de que AAP+PCT reduce IBI frente a Rochester (0,905 vs 0,816) es fragil; con Se 0,94 Rochester superaria a AAP+PCT.
- Limites: solo resumenes; sin texto completo; faltan metaanalisis especificos de Rochester.
