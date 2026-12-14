#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MS3 v5 - reproduccion autonoma del manuscrito
"Procalcitonin testing in Colombian children by associated diagnosis, 2015-2024: an exploratory analysis of
potentially low-value use in national administrative data".

Un solo archivo: contiene embebidos (a) los CSV de salida S1-S15, table1_by_group, table2_rates y apc,
(b) el texto de las secciones con marcadores «clave» que se rellenan desde las tablas, (c) las 23 referencias,
(d) la numeracion Vancouver en parentesis por orden de primera aparicion, (e) la generacion de la Figura 1 con
matplotlib y (f) la escritura del .docx con python-docx. No lee ningun archivo externo.

Instalacion:   pip install pandas numpy matplotlib python-docx
Uso:           python ms3_v5_autonomo.py [--out RUTA.docx]      (por defecto MS3_v5_autonomo.docx)

Notas: Table S1, Table S2 y Figure S1 (material suplementario) se definen en el texto pero, como en MS3_v5.docx,
no se incluyen en el documento principal. La Figura 1 se regenera desde los datos embebidos (puede diferir en
pixeles de figure1_v4.png, que fue creada por ms3_sensitivity.py a partir de los conteos brutos por grupo).
"""
import argparse, io, os, re
import numpy as np, pandas as pd

# =====================================================================================================
# 1. DATOS EMBEBIDOS (copia literal de los CSV)
# =====================================================================================================
DATA = {
    'S10_misc_figures.csv': r'''quantity,value
high_rate_2024_per1000,26.2894
one_in_X_children_high_2024,38.0381
high_rate_2025_per1000_provisional,47.8243
sepsis_rate_2024_per1000,69.8779
sepsis_rate_2025_per1000_provisional,100.8197
meningitis_rate_2024_per1000,30.4372
intermediate_rate_2024_per1000,2.4134
bronchiolitis_numerator_age_1_17_share_percent,34.6346
bronchiolitis_numerator_age_1_17_n,1526.0
bronchiolitis_lt1_share_of_all_lt1_percent,53.3927
bronchiolitis_n_min_2015_2021,2.0
bronchiolitis_n_max_2015_2021,52.0
share_min_2015_2021_percent,10.5023
share_max_2015_2021_percent,35.0
share_min_2022_2024_percent,29.3518
share_max_2022_2024_percent,34.1427
total_n_min_2015_2021,9.0
total_n_max_2015_2021,272.0
total_n_2015_2024,6158.0
n_2024_total,2018.0
n_2019_total,229.0
n_2015_total,9.0
n_2025_total,6998.0
share_2025_percent,53.1925
rate_ratio_2016,0.1005
high_n_2015_2024,679.0
high_n_per_year_2024,210.0
J21_n_2024,157649.0
encounters_per_person_bronchiolitis_lt1,1.4479
encounters_per_person_bronchiolitis_1_17,1.3689
''',
    'S11_headline_2015_2024.csv': r'''specification,numerator,denominator,percent
"2015-2024, main (R50 excluded, COVID-19 in denominator)",1890,6158,30.69
"2015-2024, COVID-19 removed from denominator",1890,5818,32.49
"2015-2024, numerator <1 year only",1140,6158,18.51
"2015-2024, R50 included in denominator",1890,8096,23.34
"2015-2024, most conservative (numerator <1 year, R50 included)",1140,8096,14.08
"2015-2024, share of bronchiolitis/other LRI among all counts in infants <1 year",1140,2356,48.39
''',
    'S12_R50_share_infants.csv': r'''year,n_R50_lt1,n_classified_lt1,r50_share_of_counts_lt1_percent
2015,0,0,
2016,4,33,10.81
2017,6,28,17.65
2018,8,75,9.64
2019,17,95,15.18
2020,11,51,17.74
2021,39,88,30.71
2022,104,485,17.66
2023,109,766,12.46
2024,128,735,14.83
2025,390,3038,11.38
''',
    'S13_rate_step_by_level.csv': r'''level,rate_2021,rate_2022,rate_2024,fold_rate_2022_vs_2021,fold_rate_2024_vs_2022,n_2021,n_2022,fold_count_2022_vs_2021
High plausibility,5.481,14.911,26.289,2.72,1.763,43.0,105.0,2.442
Intermediate,0.259,1.535,2.413,5.922,1.573,127.0,739.0,5.819
Potentially low value (main numerator),0.44,2.45,4.37,5.574,1.784,49.0,403.0,8.224
''',
    'S14_step_by_level_7groups.csv': r'''specification,term,rate_ratio,lo,hi,p,alpha,pearson_chi2_per_df
"7 groups, group-specific trends, common 2022 step",2022 level step (rate ratio),2.0585,1.5486,2.7362,0.0,0.0497,1.6333
"7 groups, group-specific trends, level-specific 2022 step","2022 level step, High plausibility (rate ratio)",1.976,1.279,3.0528,0.0022,0.0382,1.7444
"7 groups, group-specific trends, level-specific 2022 step","2022 level step, Intermediate (rate ratio)",1.6553,1.1063,2.4767,0.0142,0.0382,1.7444
"7 groups, group-specific trends, level-specific 2022 step","2022 level step, Potentially low value (rate ratio)",3.5857,2.0333,6.3234,0.0,0.0382,1.7444
''',
    'S15_encounters_per_individual_by_age.csv': r'''group,age_band,individual_cell_counts,encounters,encounters_per_individual
Bronchiolitis/lower ARI,<1,2880,4170,1.448
Bronchiolitis/lower ARI,1-17,1526,2089,1.369
Bronchiolitis/lower ARI,both,4406,6259,1.421
Pneumonia,<1,1394,2356,1.69
Pneumonia,1-17,3839,5971,1.555
Pneumonia,both,5233,8327,1.591
UTI,<1,656,1019,1.553
UTI,1-17,1041,1491,1.432
UTI,both,1697,2510,1.479
Sepsis,<1,169,292,1.728
Sepsis,1-17,442,769,1.74
Sepsis,both,611,1061,1.736
Meningitis/CNS,<1,120,208,1.733
Meningitis/CNS,1-17,267,586,2.195
Meningitis/CNS,both,387,794,2.052
Osteomyelitis,<1,9,16,1.778
Osteomyelitis,1-17,229,412,1.799
Osteomyelitis,both,238,428,1.798
Septic arthritis,<1,2,8,4.0
Septic arthritis,1-17,151,315,2.086
Septic arthritis,both,153,323,2.111
''',
    'S1_bronchiolitis_rate_by_numerator.csv': r'''year,n_all_J20_J22_0_17,n_lt1,n_1_17,den_J21_0_17,rate_main_per1000,rate_lower_bound_lt1_per1000,rate_1_17_only_per1000,rate_intermediate_per1000,rate_high_per1000,main_ge_intermediate,lower_bound_ge_intermediate,ratio_main_over_high,ratio_lower_over_high
2015,2.0,0.0,2.0,170767,0.0117,0.0,0.0117,0.0126,0.1402,False,False,0.0835,0.0
2016,21.0,17.0,4.0,143233,0.1466,0.1187,0.0279,0.0814,1.4585,True,True,0.1005,0.0814
2017,12.0,9.0,3.0,165605,0.0725,0.0543,0.0181,0.0588,3.842,True,False,0.0189,0.0141
2018,40.0,31.0,9.0,179647,0.2227,0.1726,0.0501,0.1187,6.0548,True,True,0.0368,0.0285
2019,52.0,35.0,17.0,241481,0.2153,0.1449,0.0704,0.1995,3.8081,True,False,0.0565,0.0381
2020,23.0,10.0,13.0,66643,0.3451,0.1501,0.1951,0.266,4.8991,True,False,0.0704,0.0306
2021,49.0,26.0,23.0,111488,0.4395,0.2332,0.2063,0.2591,5.4812,True,False,0.0802,0.0425
2022,403.0,226.0,177.0,164512,2.4497,1.3738,1.0759,1.5347,14.9105,True,False,0.1643,0.0921
2023,599.0,387.0,212.0,156199,3.8349,2.4776,1.3572,2.2284,21.8038,True,True,0.1759,0.1136
2024,689.0,399.0,290.0,157649,4.3705,2.5309,1.8395,2.4134,26.2894,True,True,0.1662,0.0963
''',
    'S2_proportion_sensitivity.csv': r'''specification,numerator,denominator,percent
"Main (all years 2015-2025, R50 excluded, COVID-19 in denominator, J20-J22 all ages)",4406,13156,33.49
COVID-19 removed from denominator,4406,12725,34.62
2015-2024 only (2025 excluded),1890,6158,30.69
R50 included in denominator,4406,16402,26.86
Bronchiolitis numerator restricted to <1 year,2880,13156,21.89
"2015-2024 only, COVID-19 removed",1890,5818,32.49
"2015-2024 only, <1 year numerator, COVID-19 removed",1140,5818,19.59
"2015-2024 only, R50 included",1890,8096,23.34
"Most conservative: <1 year numerator, R50 included, all years",2880,16402,17.56
Period 2015-2021 (pooled),199,1003,19.84
Period 2022-2024 (pooled),1691,5155,32.8
''',
    'S3_share_by_year.csv': r'''year,n_bronchiolitis,n_total_classified_plus_covid,share_percent,n_bronchiolitis_lt1,share_lt1_numerator_percent
2015,2.0,9.0,22.22,0.0,0.0
2016,21.0,60.0,35.0,17.0,28.33
2017,12.0,63.0,19.05,9.0,14.29
2018,40.0,151.0,26.49,31.0,20.53
2019,52.0,229.0,22.71,35.0,15.28
2020,23.0,219.0,10.5,10.0,4.57
2021,49.0,272.0,18.01,26.0,9.56
2022,403.0,1373.0,29.35,226.0,16.46
2023,599.0,1764.0,33.96,387.0,21.94
2024,689.0,2018.0,34.14,399.0,19.77
2025,2516.0,6998.0,35.95,1740.0,24.86
''',
    'S4_rate_ratio_by_year_and_period.csv': r'''numerator_def,period,n_low,den_low,rate_low_per1000,n_high,den_high,rate_high_per1000,rate_ratio,ci_lo_approx,ci_hi_approx,inverse_ratio_high_over_low
main J20-J22,2015,2.0,170767,0.0117,1.0,7133.0,0.1402,0.0835,0.0076,0.9213,11.9702
lower bound <1 year,2015,0.0,170767,0.0,1.0,7133.0,0.1402,0.0,,,inf
main J20-J22,2016,21.0,143233,0.1466,8.0,5485.0,1.4585,0.1005,0.0445,0.2269,9.948
lower bound <1 year,2016,17.0,143233,0.1187,8.0,5485.0,1.4585,0.0814,0.0351,0.1886,12.2887
main J20-J22,2017,12.0,165605,0.0725,25.0,6507.0,3.842,0.0189,0.0095,0.0375,53.0214
lower bound <1 year,2017,9.0,165605,0.0543,25.0,6507.0,3.842,0.0141,0.0066,0.0303,70.6952
main J20-J22,2018,40.0,179647,0.2227,44.0,7267.0,6.0548,0.0368,0.024,0.0564,27.193
lower bound <1 year,2018,31.0,179647,0.1726,44.0,7267.0,6.0548,0.0285,0.018,0.0451,35.0878
main J20-J22,2019,52.0,241481,0.2153,47.0,12342.0,3.8081,0.0565,0.0381,0.0839,17.6845
lower bound <1 year,2019,35.0,241481,0.1449,47.0,12342.0,3.8081,0.0381,0.0246,0.059,26.2741
main J20-J22,2020,23.0,66643,0.3451,42.0,8573.0,4.8991,0.0704,0.0424,0.1171,14.1953
lower bound <1 year,2020,10.0,66643,0.1501,42.0,8573.0,4.8991,0.0306,0.0154,0.061,32.6491
main J20-J22,2021,49.0,111488,0.4395,43.0,7845.0,5.4812,0.0802,0.0532,0.1208,12.4712
lower bound <1 year,2021,26.0,111488,0.2332,43.0,7845.0,5.4812,0.0425,0.0261,0.0692,23.5034
main J20-J22,2022,403.0,164512,2.4497,105.0,7042.0,14.9105,0.1643,0.1325,0.2036,6.0868
lower bound <1 year,2022,226.0,164512,1.3738,105.0,7042.0,14.9105,0.0921,0.0731,0.1161,10.8538
main J20-J22,2023,599.0,156199,3.8349,154.0,7063.0,21.8038,0.1759,0.1473,0.21,5.6857
lower bound <1 year,2023,387.0,156199,2.4776,154.0,7063.0,21.8038,0.1136,0.0943,0.137,8.8003
main J20-J22,2024,689.0,157649,4.3705,210.0,7988.0,26.2894,0.1662,0.1424,0.194,6.0152
lower bound <1 year,2024,399.0,157649,2.5309,210.0,7988.0,26.2894,0.0963,0.0815,0.1138,10.3872
main J20-J22,2015-2021,199.0,1078864,0.1845,210.0,55152.0,3.8077,0.0484,0.0399,0.0588,20.6429
lower bound <1 year,2015-2021,128.0,1078864,0.1186,210.0,55152.0,3.8077,0.0312,0.025,0.0388,32.0933
main J20-J22,2017-2021,176.0,764864,0.2301,201.0,42534.0,4.7256,0.0487,0.0398,0.0596,20.5367
lower bound <1 year,2017-2021,111.0,764864,0.1451,201.0,42534.0,4.7256,0.0307,0.0244,0.0387,32.5627
main J20-J22,2022-2024,1691.0,478360,3.535,469.0,22093.0,21.2284,0.1665,0.1503,0.1845,6.0052
lower bound <1 year,2022-2024,1012.0,478360,2.1156,469.0,22093.0,21.2284,0.0997,0.0893,0.1112,10.0344
main J20-J22,2015-2024,1890.0,1557224,1.2137,679.0,77245.0,8.7902,0.1381,0.1265,0.1507,7.2425
lower bound <1 year,2015-2024,1140.0,1557224,0.7321,679.0,77245.0,8.7902,0.0833,0.0757,0.0916,12.0073
''',
    'S5_apc_sensitivity_and_diagnostics.csv': r'''series,specification,years,n_years,apc,lo,hi,alpha,durbin_watson,acf_lag1,pearson_chi2_per_df
High plausibility,A. 2015-2024 (as in v2 main analysis),2015-2024,10,42.6336,29.6414,56.9278,0.1392,1.2233,0.2597,1.4015
High plausibility,"B. 2017-2024 (excludes 2015-2016, minimal counts)",2017-2024,8,33.9306,22.0529,46.9642,0.0839,1.3354,0.2935,1.2365
High plausibility,C. 2015-2024 excluding 2019,2015-2024,9,42.4,28.4555,57.8583,0.1618,1.3318,0.1901,1.3444
High plausibility,D. 2017-2024 excluding 2019,2017-2024,7,31.9924,20.0547,45.117,0.0799,1.6146,0.1704,1.1708
High plausibility,E. 2015-2025 (2025 included),2015-2025,11,44.1652,33.7007,55.4487,0.119,1.2317,0.2604,1.4328
High plausibility,F. 2015-2021 (pre-step period),2015-2021,7,38.2704,7.1109,78.4945,0.2598,1.0751,0.2831,1.375
High plausibility,"F2. 2017-2021 (pre-step period, minimal-count years excluded)",2017-2021,5,4.4514,-7.151,17.5035,0.0071,3.1471,-0.6222,1.6735
High plausibility,"G. 2022-2024 (post-step, 3 points; imprecise)",2022-2024,3,31.3461,,,0.0,2.982,-0.6607,0.9253
Intermediate,A. 2015-2024 (as in v2 main analysis),2015-2024,10,70.1224,55.6939,85.8879,0.1454,2.4995,-0.3091,1.3248
Intermediate,"B. 2017-2024 (excludes 2015-2016, minimal counts)",2017-2024,8,76.3532,58.7775,95.8744,0.1082,2.2497,-0.1626,1.1093
Intermediate,C. 2015-2024 excluding 2019,2015-2024,9,70.0153,54.7348,86.8048,0.1651,2.5094,-0.3167,1.347
Intermediate,D. 2017-2024 excluding 2019,2017-2024,7,77.0604,57.7619,98.7197,0.1224,2.3138,-0.1948,1.1878
Intermediate,E. 2015-2025 (2025 included),2015-2025,11,71.6015,59.5691,84.5411,0.1304,2.5485,-0.3226,1.2959
Intermediate,F. 2015-2021 (pre-step period),2015-2021,7,48.7535,30.2162,69.9298,0.0813,2.5586,-0.5054,1.554
Intermediate,"F2. 2017-2021 (pre-step period, minimal-count years excluded)",2017-2021,5,42.1644,23.9597,63.0427,0.0263,1.4225,0.0209,1.5975
Intermediate,"G. 2022-2024 (post-step, 3 points; imprecise)",2022-2024,3,25.1386,13.4337,38.0514,0.0037,2.9997,-0.6666,3.0879
Potentially low value,A. 2015-2024 (as in v2 main analysis),2015-2024,10,72.9873,55.6919,92.2039,0.2029,2.5566,-0.3326,1.5104
Potentially low value,"B. 2017-2024 (excludes 2015-2016, minimal counts)",2017-2024,8,83.1977,63.4182,105.3712,0.1211,2.1691,-0.1108,1.249
Potentially low value,C. 2015-2024 excluding 2019,2015-2024,9,72.1629,54.3415,92.0421,0.2141,2.6889,-0.4126,1.4507
Potentially low value,D. 2017-2024 excluding 2019,2017-2024,7,81.229,60.0655,105.1907,0.1324,2.362,-0.2145,1.2469
Potentially low value,F. 2015-2021 (pre-step period),2015-2021,7,45.7882,23.6194,71.9327,0.1198,3.0902,-0.7047,1.6861
Potentially low value,"F2. 2017-2021 (pre-step period, minimal-count years excluded)",2017-2021,5,41.8539,25.5209,60.3123,0.0031,2.8534,-0.6134,2.1749
Potentially low value,"G. 2022-2024 (post-step, 3 points; imprecise)",2022-2024,3,32.9323,19.4423,47.9458,0.0039,2.9988,-0.6663,3.0815
UTI,A. 2015-2024 (as in v2 main analysis),2015-2024,10,92.7313,74.7089,112.6129,0.056,2.4131,-0.2801,1.5285
UTI,"B. 2017-2024 (excludes 2015-2016, minimal counts)",2017-2024,8,97.8458,78.0533,119.8384,0.0506,2.7004,-0.4519,1.1075
UTI,C. 2015-2024 excluding 2019,2015-2024,9,88.5002,70.8343,107.9929,0.0521,2.4978,-0.3358,1.387
UTI,D. 2017-2024 excluding 2019,2017-2024,7,92.6342,72.3762,115.273,0.0487,2.6299,-0.3951,1.0564
UTI,E. 2015-2025 (2025 included),2015-2025,11,95.9936,81.6036,111.5238,0.0441,2.5064,-0.3025,1.5655
UTI,F. 2015-2021 (pre-step period),2015-2021,7,69.8727,43.4512,101.1607,0.0259,2.772,-0.4924,1.6375
UTI,"F2. 2017-2021 (pre-step period, minimal-count years excluded)",2017-2021,5,73.8631,40.4686,115.1965,0.0229,3.0948,-0.6035,1.4624
UTI,"G. 2022-2024 (post-step, 3 points; imprecise)",2022-2024,3,62.6265,31.2235,101.5444,0.0164,2.9981,-0.666,3.1647
Septic arthritis,A. 2015-2024 (as in v2 main analysis),2015-2024,10,82.1724,54.1022,115.3557,0.0028,1.7661,0.0591,0.9988
Septic arthritis,"B. 2017-2024 (excludes 2015-2016, minimal counts)",2017-2024,8,78.8317,52.6933,109.4444,0.0,1.6351,0.095,1.2385
Septic arthritis,C. 2015-2024 excluding 2019,2015-2024,9,75.8553,,,0.0,2.1052,-0.1129,0.9404
Septic arthritis,D. 2017-2024 excluding 2019,2017-2024,7,71.4172,44.8034,102.9226,0.0,2.0495,-0.0899,1.1479
Septic arthritis,E. 2015-2025 (2025 included),2015-2025,11,78.0481,60.7459,97.2127,0.0,1.7249,0.1239,0.9019
Septic arthritis,F. 2015-2021 (pre-step period),2015-2021,7,59.2941,,,0.0,1.8151,0.0338,0.784
Septic arthritis,"F2. 2017-2021 (pre-step period, minimal-count years excluded)",2017-2021,5,37.4132,,,0.0,2.0246,-0.1275,0.8745
Septic arthritis,"G. 2022-2024 (post-step, 3 points; imprecise)",2022-2024,3,41.9649,-1.0331,103.6443,0.0,2.9689,-0.6563,1.3618
Pneumonia,A. 2015-2024 (as in v2 main analysis),2015-2024,10,70.9961,59.226,83.6364,0.0754,2.8965,-0.5807,1.3254
Pneumonia,"B. 2017-2024 (excludes 2015-2016, minimal counts)",2017-2024,8,71.6159,57.2549,87.2885,0.0633,2.5725,-0.4253,1.2806
Pneumonia,C. 2015-2024 excluding 2019,2015-2024,9,70.9539,58.4028,84.4996,0.0872,2.8398,-0.5573,1.3387
Pneumonia,D. 2017-2024 excluding 2019,2017-2024,7,71.4517,55.5141,89.0228,0.0729,2.4624,-0.374,1.3423
Pneumonia,E. 2015-2025 (2025 included),2015-2025,11,69.6209,60.0533,79.7603,0.0662,2.8714,-0.517,1.3373
Pneumonia,F. 2015-2021 (pre-step period),2015-2021,7,67.7971,49.2913,88.5968,0.0537,2.969,-0.6688,1.6365
Pneumonia,"F2. 2017-2021 (pre-step period, minimal-count years excluded)",2017-2021,5,66.3409,43.7498,92.4824,0.0285,2.3291,-0.4164,1.7049
Pneumonia,"G. 2022-2024 (post-step, 3 points; imprecise)",2022-2024,3,17.85,11.8965,24.1202,0.0,2.9981,-0.666,1.852
Osteomyelitis,A. 2015-2024 (as in v2 main analysis),2015-2024,10,59.0239,34.7068,87.7307,0.1633,1.8492,0.0439,1.1147
Osteomyelitis,"B. 2017-2024 (excludes 2015-2016, minimal counts)",2017-2024,8,50.951,24.8127,82.5632,0.1756,1.4414,0.1622,1.0462
Osteomyelitis,C. 2015-2024 excluding 2019,2015-2024,9,58.5779,31.6625,90.9955,0.223,1.9183,0.0075,1.1123
Osteomyelitis,D. 2017-2024 excluding 2019,2017-2024,7,47.9325,19.3722,83.3261,0.2338,1.5334,0.1367,0.976
Osteomyelitis,E. 2015-2025 (2025 included),2015-2025,11,66.0315,45.5866,89.3476,0.1046,1.8974,0.018,1.2881
Osteomyelitis,F. 2015-2021 (pre-step period),2015-2021,7,16.4378,,,0.0,1.2962,0.1494,1.3992
Osteomyelitis,"F2. 2017-2021 (pre-step period, minimal-count years excluded)",2017-2021,5,-16.1705,-42.2553,21.6974,0.0,2.1346,-0.2973,0.4618
Osteomyelitis,"G. 2022-2024 (post-step, 3 points; imprecise)",2022-2024,3,23.5057,,,0.0,2.9864,-0.6621,1.037
Meningitis/CNS,A. 2015-2024 (as in v2 main analysis),2015-2024,10,43.6894,29.6438,59.2568,0.0539,1.8192,0.0418,2.3555
Meningitis/CNS,"B. 2017-2024 (excludes 2015-2016, minimal counts)",2017-2024,8,37.4998,20.8274,56.4728,0.0798,1.1069,0.1335,1.9428
Meningitis/CNS,C. 2015-2024 excluding 2019,2015-2024,9,41.6518,27.769,57.043,0.073,1.9268,-0.0255,2.1533
Meningitis/CNS,D. 2017-2024 excluding 2019,2017-2024,7,34.109,17.7992,52.6769,0.0821,1.2631,0.0989,1.7308
Meningitis/CNS,E. 2015-2025 (2025 included),2015-2025,11,49.0893,35.974,63.4695,0.0733,1.7786,0.0494,2.3253
Meningitis/CNS,F. 2015-2021 (pre-step period),2015-2021,7,28.1854,0.6059,63.3253,0.1834,1.9915,-0.0878,1.9669
Meningitis/CNS,"F2. 2017-2021 (pre-step period, minimal-count years excluded)",2017-2021,5,3.3594,-19.2658,32.3251,0.0542,1.6976,-0.1501,1.7922
Meningitis/CNS,"G. 2022-2024 (post-step, 3 points; imprecise)",2022-2024,3,36.9355,,,0.0,2.9811,-0.6609,0.0067
Sepsis,A. 2015-2024 (as in v2 main analysis),2015-2024,10,27.9471,16.3648,40.6823,0.1176,2.0347,-0.0866,1.7847
Sepsis,"B. 2017-2024 (excludes 2015-2016, minimal counts)",2017-2024,8,21.6608,9.3227,35.3913,0.0992,2.3875,-0.2171,1.6311
Sepsis,C. 2015-2024 excluding 2019,2015-2024,9,27.3702,15.2882,40.7184,0.1283,1.9303,-0.0474,1.7435
Sepsis,D. 2017-2024 excluding 2019,2017-2024,7,19.4802,7.239,33.1186,0.0916,2.3398,-0.2198,1.5649
Sepsis,E. 2015-2025 (2025 included),2015-2025,11,28.989,19.7444,38.9473,0.0964,2.0307,-0.081,1.8155
Sepsis,F. 2015-2021 (pre-step period),2015-2021,7,26.2753,-1.6614,62.1485,0.2296,1.9496,-0.0845,1.833
Sepsis,"F2. 2017-2021 (pre-step period, minimal-count years excluded)",2017-2021,5,-1.1864,-22.4874,25.9683,0.0956,3.1482,-0.6827,1.9367
Sepsis,"G. 2022-2024 (post-step, 3 points; imprecise)",2022-2024,3,30.4803,,,0.0,2.9831,-0.6614,0.6076
"Potentially low value, lower-bound numerator (<1 year)",A. 2015-2024 (as in v2 main analysis),2015-2024,10,67.78,46.7129,91.8723,0.3457,2.4725,-0.318,1.3776
"Potentially low value, lower-bound numerator (<1 year)","B. 2017-2024 (excludes 2015-2016, minimal counts)",2017-2024,8,76.4176,54.1916,101.8473,0.1774,1.8494,0.063,1.214
''',
    'S5b_growth_ratio_low_vs_high.csv': r'''specification,years,ratio_of_annual_rate_ratios,lo,hi,alpha
main numerator J20-J22,2015-2024,1.2116,1.0485,1.4,0.1749
main numerator J20-J22,2017-2024,1.3708,1.1838,1.5873,0.1033
lower-bound numerator <1 year,2015-2024,1.173,0.9937,1.3846,0.2363
lower-bound numerator <1 year,2017-2024,1.3236,1.1268,1.5548,0.128
''',
    'S6_segmented_regression.csv': r'''specification,years,term,rate_ratio,lo,hi,p,alpha,durbin_watson,acf_lag1,pearson_chi2_per_df,aic
"cut 2020 (a priori in v2), common slopes",2015-2024,pre-cut annual trend (rate ratio per year),1.6732,1.3708,2.0422,0.0,0.2212,1.8258,-0.0492,1.3734,435.7952
"cut 2020 (a priori in v2), common slopes",2015-2024,level change at cut (rate ratio),0.6341,0.324,1.2409,0.1836,0.2212,1.8258,-0.0492,1.3734,435.7952
"cut 2020 (a priori in v2), common slopes",2015-2024,slope change after cut (rate ratio per year),1.0516,0.826,1.3388,0.683,0.2212,1.8258,-0.0492,1.3734,435.7952
"cut 2022 (post hoc, exploratory), common slopes",2015-2024,pre-cut annual trend (rate ratio per year),1.4519,1.309,1.6105,0.0,0.1934,1.293,0.1753,1.4507,432.8496
"cut 2022 (post hoc, exploratory), common slopes",2015-2024,level change at cut (rate ratio),1.9521,1.1455,3.3268,0.0139,0.1934,1.293,0.1753,1.4507,432.8496
"cut 2022 (post hoc, exploratory), common slopes",2015-2024,slope change after cut (rate ratio per year),0.9539,0.7123,1.2773,0.7512,0.1934,1.293,0.1753,1.4507,432.8496
"cut 2022 (post hoc, exploratory), 2017-2024",2017-2024,pre-cut annual trend (rate ratio per year),1.2262,1.0668,1.4095,0.0041,0.1618,2.9163,-0.4987,1.3118,383.6515
"cut 2022 (post hoc, exploratory), 2017-2024",2017-2024,level change at cut (rate ratio),2.855,1.6663,4.8916,0.0001,0.1618,2.9163,-0.4987,1.3118,383.6515
"cut 2022 (post hoc, exploratory), 2017-2024",2017-2024,slope change after cut (rate ratio per year),1.1266,0.8446,1.5027,0.4174,0.1618,2.9163,-0.4987,1.3118,383.6515
"cut 2021 (post hoc, exploratory)",2015-2024,pre-cut annual trend (rate ratio per year),1.5454,1.3426,1.7788,0.0,0.2212,1.4826,0.1094,1.4288,436.9877
"cut 2021 (post hoc, exploratory)",2015-2024,level change at cut (rate ratio),0.891,0.4873,1.6291,0.7077,0.2212,1.4826,0.1094,1.4288,436.9877
"cut 2021 (post hoc, exploratory)",2015-2024,slope change after cut (rate ratio per year),1.1644,0.9108,1.4887,0.2245,0.2212,1.4826,0.1094,1.4288,436.9877
"cut 2022 (post hoc, exploratory), group-specific slopes",2015-2024,pre-cut annual trend (rate ratio per year),1.3291,1.1963,1.4767,0.0,0.0367,1.5536,0.042,1.7544,403.3504
"cut 2022 (post hoc, exploratory), group-specific slopes",2015-2024,level change at cut (rate ratio),1.8338,1.3652,2.4632,0.0001,0.0367,1.5536,0.042,1.7544,403.3504
"cut 2022 (post hoc, exploratory), group-specific slopes",2015-2024,slope change after cut (rate ratio per year),0.9133,0.7816,1.0673,0.254,0.0367,1.5536,0.042,1.7544,403.3504
''',
    'S7_counts_by_age_band_and_step_2022.csv': r'''group,age_band,n_2015,n_2016,n_2017,n_2018,n_2019,n_2020,n_2021,n_2022,n_2023,n_2024,n_2025,mean_2019_2021,mean_2022_2024,fold_2022_vs_2021,fold_mean_2022_24_vs_2019_21
Bronchiolitis/lower ARI,<1,0,17,9,31,35,10,26,226,387,399,1740,23.667,337.333,8.692,14.254
Bronchiolitis/lower ARI,1-17,2,4,3,9,17,13,23,177,212,290,776,17.667,226.333,7.696,12.811
Bronchiolitis/lower ARI,both,2,21,12,40,52,23,49,403,599,689,2516,41.333,563.667,8.224,13.637
Pneumonia,<1,0,11,10,28,44,19,25,165,217,158,717,29.333,180.0,6.6,6.136
Pneumonia,1-17,6,16,12,31,75,52,61,463,527,625,1971,62.667,538.333,7.59,8.59
Pneumonia,both,6,27,22,59,119,71,86,628,744,783,2688,92.0,718.333,7.302,7.808
UTI,<1,0,2,2,3,4,7,9,36,98,101,394,6.667,78.333,4.0,11.75
UTI,1-17,0,2,2,5,7,23,32,75,119,177,599,20.667,123.667,2.344,5.984
UTI,both,0,4,4,8,11,30,41,111,217,278,993,27.333,202.0,2.707,7.39
Sepsis,<1,0,1,1,11,5,4,9,17,20,28,73,6.0,21.667,1.889,3.611
Sepsis,1-17,1,5,8,23,25,26,16,36,54,75,173,22.333,55.0,2.25,2.463
Sepsis,both,1,6,9,34,30,30,25,53,74,103,246,28.333,76.667,2.12,2.706
Meningitis/CNS,<1,0,2,5,2,6,2,7,8,9,15,64,5.0,10.667,1.143,2.133
Meningitis/CNS,1-17,0,0,7,3,5,5,6,20,25,40,156,5.333,28.333,3.333,5.312
Meningitis/CNS,both,0,2,12,5,11,7,13,28,34,55,220,10.333,39.0,2.154,3.774
Osteomyelitis,<1,0,0,1,0,1,0,0,0,0,2,5,0.333,0.667,,2.0
Osteomyelitis,1-17,0,0,2,3,4,4,1,16,28,28,143,3.0,24.0,16.0,8.0
Osteomyelitis,both,0,0,3,3,5,4,1,16,28,30,148,3.333,24.667,16.0,7.4
Septic arthritis,<1,0,0,0,0,0,0,0,0,2,0,0,0.0,0.667,,
Septic arthritis,1-17,0,0,1,2,1,1,4,8,16,22,96,2.0,15.333,2.0,7.667
Septic arthritis,both,0,0,1,2,1,1,4,8,18,22,96,2.0,16.0,2.0,8.0
COVID-19,<1,0,0,0,0,0,9,12,33,33,32,45,7.0,32.667,2.75,4.667
COVID-19,1-17,0,0,0,0,0,44,41,93,17,26,46,28.333,45.333,2.268,1.6
COVID-19,both,0,0,0,0,0,53,53,126,50,58,91,35.333,78.0,2.377,2.208
Unspecified fever (R50),<1,0,4,6,8,17,11,39,104,109,128,390,22.333,113.667,2.667,5.09
Unspecified fever (R50),1-17,3,20,16,38,62,73,111,366,383,440,918,82.0,396.333,3.297,4.833
Unspecified fever (R50),both,3,24,22,46,79,84,150,470,492,568,1308,104.333,510.0,3.133,4.888
ALL classified (excl. R50),<1,0,33,28,75,95,51,88,485,766,735,3038,78.0,662.0,5.511,8.487
ALL classified (excl. R50),1-17,9,27,35,76,134,168,184,888,998,1283,3960,162.0,1056.333,4.826,6.521
ALL classified (excl. R50),both,9,60,63,151,229,219,272,1373,1764,2018,6998,240.0,1718.333,5.048,7.16
''',
    'S8_denominators_and_yoy.csv': r'''year,den_Sepsis,den_Meningitis/CNS,den_Osteomyelitis,den_Septic arthritis,den_Pneumonia,den_UTI,den_J21_bronchiolitis,yoy_Sepsis,yoy_Meningitis/CNS,yoy_Osteomyelitis,yoy_Septic arthritis,yoy_Pneumonia,yoy_UTI,yoy_J21_bronchiolitis
2015,668.0,1676.0,2989.0,1800.0,197437.0,277083.0,170767.0,,,,,,,
2016,670.0,1365.0,2235.0,1215.0,161949.0,219042.0,143233.0,1.003,0.814,0.748,0.675,0.82,0.791,0.839
2017,742.0,1717.0,2586.0,1462.0,169997.0,271965.0,165605.0,1.107,1.258,1.157,1.203,1.05,1.242,1.156
2018,910.0,1721.0,2991.0,1645.0,173359.0,391072.0,179647.0,1.226,1.002,1.157,1.125,1.02,1.438,1.085
2019,1995.0,3158.0,4847.0,2342.0,235710.0,415950.0,241481.0,2.192,1.835,1.621,1.424,1.36,1.064,1.344
2020,1359.0,2063.0,3509.0,1642.0,66411.0,313231.0,66643.0,0.681,0.653,0.724,0.701,0.282,0.753,0.276
2021,1292.0,1676.0,3360.0,1517.0,82012.0,408086.0,111488.0,0.951,0.812,0.958,0.924,1.235,1.303,1.673
2022,1322.0,1719.0,2856.0,1145.0,162919.0,318607.0,164512.0,1.023,1.026,0.85,0.755,1.987,0.781,1.476
2023,1250.0,1553.0,3074.0,1186.0,153614.0,277634.0,156199.0,0.946,0.903,1.076,1.036,0.943,0.871,0.949
2024,1474.0,1807.0,3327.0,1380.0,145588.0,294049.0,157649.0,1.179,1.164,1.082,1.164,0.948,1.059,1.009
2025,2440.0,3318.0,6057.0,3031.0,234364.0,390400.0,,1.655,1.836,1.821,2.196,1.61,1.328,
''',
    'S9_flow_counts.csv': r'''step,count,percent_of_analytic_set
"All individual-cell counts in the extract (all bands, incl. R50, incl. COVID-19)",16660,
"Excluded: age band ""18""",258,
Remaining aged 0-17,16402,
"Excluded: unspecified fever (R50), aged 0-17",3246,
Analytic set (classified groups + COVID-19),13156,
  of which COVID-19 (described separately),431,
  of which classified in the three plausibility levels,12725,
    High plausibility,1389,
    Intermediate,6930,
    Bronchiolitis / lower ARI,4406,
"Sex ""U"" (unknown) within analytic set",207,1.57
Procedures setting within analytic set,13146,99.92
Automated assay within analytic set,13040,99.12
''',
    'apc.csv': r'''series,apc,lo,hi
High,42.63,29.64,56.93
Intermediate,70.12,55.69,85.89
Low value,72.99,55.69,92.2
UTI,92.73,74.71,112.61
Septic arthritis,82.17,54.1,115.36
Pneumonia,71.0,59.23,83.64
Osteomyelitis,59.02,34.71,87.73
Meningitis/CNS,43.69,29.64,59.26
Sepsis,27.95,16.36,40.68
''',
    'table1_by_group.csv': r'''group,appropriateness,individuals,pct_total,aged_lt1,encounters_per_individual
Pneumonia,Intermediate,5233.0,39.78,1394.0,1.59
Bronchiolitis/lower ARI,Low value,4406.0,33.49,2880.0,1.42
UTI,Intermediate,1697.0,12.9,656.0,1.48
Sepsis,High,611.0,4.64,169.0,1.74
COVID-19,Described separately,431.0,3.28,164.0,1.54
Meningitis/CNS,High,387.0,2.94,120.0,2.05
Osteomyelitis,High,238.0,1.81,9.0,1.8
Septic arthritis,High,153.0,1.16,2.0,2.11
''',
    'table2_rates.csv': r'''year,High,Intermediate,Low value,ratio_low_high,share_bronchiolitis_%
2015,0.14,0.013,0.012,0.084,22.222
2016,1.459,0.081,0.147,0.101,35.0
2017,3.842,0.059,0.072,0.019,19.048
2018,6.055,0.119,0.223,0.037,26.49
2019,3.808,0.199,0.215,0.057,22.707
2020,4.899,0.266,0.345,0.07,10.502
2021,5.481,0.259,0.44,0.08,18.015
2022,14.911,1.535,2.45,0.164,29.352
2023,21.804,2.228,3.835,0.176,33.957
2024,26.289,2.413,4.37,0.166,34.143
2025,47.824,5.892,,,35.953
''',
}

def rd(name, **kw):
    return pd.read_csv(io.StringIO(DATA[name]), **kw)

# =====================================================================================================
# 2. REFERENCIAS (23 usadas; clave -> texto)
# =====================================================================================================
R = {
    'pantell': "Pantell RH, Roberts KB, Adams WG, Dreyer BP, Kuppermann N, O'Leary ST, et al. Evaluation and management of well-appearing febrile infants 8 to 60 days old. Pediatrics. 2021;148(2):e2021052228. doi:10.1542/peds.2021-052228 Erratum in: Pediatrics. 2021;148(5):e2021054063. doi:10.1542/peds.2021-054063",
    'normanbruce': 'Norman-Bruce H, Umana E, Mills C, Mitchell H, McFetridge L, McCleary D, et al. Diagnostic test accuracy of procalcitonin and C-reactive protein for predicting invasive and serious bacterial infections in young febrile infants: a systematic review and meta-analysis. Lancet Child Adolesc Health. 2024;8(5):358-68. doi:10.1016/S2352-4642(24)00021-X',
    'schuetz': 'Schuetz P, Wirz Y, Sager R, Christ-Crain M, Stolz D, Tamm M, et al. Effect of procalcitonin-guided antibiotic treatment on mortality in acute respiratory infections: a patient level meta-analysis. Lancet Infect Dis. 2018;18(1):95-107. doi:10.1016/S1473-3099(17)30592-3',
    'ralston': 'Ralston SL, Lieberthal AS, Meissner HC, Alverson BK, Baley JE, Gadomski AM, et al. Clinical practice guideline: the diagnosis, management, and prevention of bronchiolitis. Pediatrics. 2014;134(5):e1474-502. doi:10.1542/peds.2014-2742',
    'cotter': 'Cotter JM, Hardee I, Moss A, Dempsey A, Ambroggio L. Procalcitonin use: variation across hospitals and trends over time. Hosp Pediatr. 2022;12(1). doi:10.1542/hpeds.2021-005992',
    'buendia_ira': 'Buendía JA, Patiño DG. Paediatric upper respiratory infection in Colombia: 10-year nationwide trends in healthcare utilization from administrative data (2015-2024). J Paediatr Child Health. 2026 Sep 21. doi:10.1111/jpc.70598 [Epub ahead of print]',
    'sispro': 'Ministerio de Salud y Protección Social. Sistema Integrado de Información de la Protección Social (SISPRO): cubo de Registros Individuales de Prestación de Servicios de Salud (RIPS). Bogotá: MinSalud; accessed November 2026. Spanish.',
    'record': 'Benchimol EI, Smeeth L, Guttmann A, Harron K, Moher D, Petersen I, et al. The REporting of studies Conducted using Observational Routinely-collected health Data (RECORD) statement. PLoS Med. 2015;12(10):e1001885. doi:10.1371/journal.pmed.1001885',
    'bernal': 'Bernal JL, Cummins S, Gasparrini A. Interrupted time series regression for the evaluation of public health interventions: a tutorial. Int J Epidemiol. 2017;46(1):348-55. doi:10.1093/ije/dyw098',
    'stockmann': 'Stockmann C, Ampofo K, Killpack J, Williams DJ, Edwards KM, Grijalva CG, et al. Procalcitonin accurately identifies hospitalized children with low risk of bacterial community-acquired pneumonia. J Pediatric Infect Dis Soc. 2018;7(1):46-53. doi:10.1093/jpids/piw091',
    'shaikh': 'Shaikh KJ, Osio VA, Leeflang MM, Shaikh N. Procalcitonin, C-reactive protein, and erythrocyte sedimentation rate for the diagnosis of acute pyelonephritis in children. Cochrane Database Syst Rev. 2020;9(9):CD009185. doi:10.1002/14651858.CD009185.pub3',
    'kirolos': 'Kirolos A, Manti S, Blacow R, Tse G, et al. A systematic review of clinical practice guidelines for the diagnosis and management of bronchiolitis. J Infect Dis. 2020;222(Suppl 7):S672-9. doi:10.1093/infdis/jiz240',
    'borland': "Borland ML, Loveys K, Babl FE, Cotterell E, Haskell L, O'Brien S, et al. Australasian bronchiolitis guideline: 2025 update. J Paediatr Child Health. 2025;61(8):1197-215. doi:10.1111/jpc.70144",
    'alejandre': 'Alejandre C, Guitart C, Balaguer M, Torrús I, Bobillo-Perez S, Cambra FJ, et al. Use of procalcitonin and C-reactive protein in the diagnosis of bacterial infection in infants with severe bronchiolitis. Eur J Pediatr. 2021;180(3):833-42. doi:10.1007/s00431-020-03790-6',
    'quinonez': 'Quinonez RA, Garber MD, Schroeder AR, Alverson BK, Nickel W, Goldstein J, et al. Choosing wisely in pediatric hospital medicine: five opportunities for improved healthcare value. J Hosp Med. 2013;8(9):479-85. doi:10.1002/jhm.2064',
    'mullan': 'Mullan PC, Levasseur KA, Bajaj L, Nypaver M, Chamberlain JM, Thull-Freedman J, et al. Recommendations for Choosing Wisely in pediatric emergency medicine: five opportunities to improve value. Ann Emerg Med. 2024;84(2):167-75. doi:10.1016/j.annemergmed.2024.01.007',
    'schwartz14': 'Schwartz AL, Landon BE, Elshaug AG, Chernew ME, McWilliams JM. Measuring low-value care in Medicare. JAMA Intern Med. 2014;174(7):1067-76. doi:10.1001/jamainternmed.2014.1541',
    'chua16': 'Chua KP, Schwartz AL, Volerman A, Conti RM, Huang ES. Use of low-value pediatric services among the commercially insured. Pediatrics. 2016;138(6):e20161809. doi:10.1542/peds.2016-1809',
    'chua20': 'Chua KP, Schwartz AL, Volerman A, Conti RM, Huang ES. Differences in the receipt of low-value services between publicly and privately insured children. Pediatrics. 2020;145(2):e20192325. doi:10.1542/peds.2019-2325',
    'dorney': "Dorney K, Monuteaux MC, Nigrovic LE, Lipsett SC, Nelson KA, Neuman MI. Trends in the use of procalcitonin at US children's hospital emergency departments. Hosp Pediatr. 2023;13(1):24-30. doi:10.1542/hpeds.2022-006792",
    'bakkum': 'Bakkum K, Pelletier J, Rajbhandari P. Hospital variations and temporal trends in procalcitonin use for patients with bronchiolitis. Hosp Pediatr. 2024;14(10):806-14. doi:10.1542/hpeds.2023-007631',
    'ssc26': 'Weiss SL, Peters MJ, Oczkowski SJW, Belley-Cote E, Buysse C, Choong KLM, et al. Surviving Sepsis Campaign international guidelines for the management of sepsis and septic shock in children 2026. Pediatr Crit Care Med. 2026;27(4):379-434. doi:10.1097/PCC.0000000000003927',
    'res8430': 'Ministerio de Salud de Colombia. Resolución 8430 de 1993, por la cual se establecen las normas científicas, técnicas y administrativas para la investigación en salud. Bogotá: Ministerio de Salud; 1993.',
}

# =====================================================================================================
# 3. TEXTO DE LAS SECCIONES, TABLAS Y VALORES (marcadores «clave» rellenados desde los datos embebidos)
# =====================================================================================================
t1 = rd('table1_by_group.csv').set_index('group')
t2 = rd('table2_rates.csv').set_index('year'); apc = rd('apc.csv').set_index('series')
S1 = rd('S1_bronchiolitis_rate_by_numerator.csv').set_index('year'); S2 = rd('S2_proportion_sensitivity.csv')
S3 = rd('S3_share_by_year.csv').set_index('year'); S4 = rd('S4_rate_ratio_by_year_and_period.csv', dtype={'period': str})
S5 = rd('S5_apc_sensitivity_and_diagnostics.csv'); S5b = rd('S5b_growth_ratio_low_vs_high.csv'); S6 = rd('S6_segmented_regression.csv')
S7 = rd('S7_counts_by_age_band_and_step_2022.csv'); S9 = rd('S9_flow_counts.csv'); S10 = rd('S10_misc_figures.csv').set_index('quantity').value
S11 = rd('S11_headline_2015_2024.csv'); S12 = rd('S12_R50_share_infants.csv').set_index('year'); S13 = rd('S13_rate_step_by_level.csv')
S14 = rd('S14_step_by_level_7groups.csv'); S15 = rd('S15_encounters_per_individual_by_age.csv'); S8 = rd('S8_denominators_and_yoy.csv').set_index('year')
def s15(g_, ab): return S15[(S15.group == g_) & (S15.age_band == ab)].iloc[0].encounters_per_individual
def s14(k): r = S14[S14.term.str.contains(k, regex=False)].iloc[0]; return f'{r.rate_ratio:.2f}, 95% CI {r.lo:.2f}–{r.hi:.2f}'
def s13(k, col): return S13[S13.level.str.startswith(k)].iloc[0][col]
rr_ = lambda y: s4('main J20-J22', str(y))
SEG21 = 'cut 2021 (post hoc, exploratory)'
f = lambda x, d=1: f'{x:.{d}f}'
def n(x):
    v = int(round(x)); return str(v) if v < 10000 else f'{v:,}'.replace(',', ' ')
def ci(a, b, d=1): return f'{a:.{d}f}–{b:.{d}f}'
def a5(series, spec): return S5[(S5.series == series) & (S5.specification.str.startswith(spec))].iloc[0]
def apcs(series, spec, d=1):
    r = a5(series, spec); return f'{r.apc:.{d}f}% (95% CI {r.lo:.{d}f} to {r.hi:.{d}f})' if pd.notna(r.lo) else f'{r.apc:.{d}f}% (CI not estimable)'
def s6(spec, term, d=2):
    r = S6[(S6.specification == spec) & (S6.term.str.startswith(term))].iloc[0]; return f'{r.rate_ratio:.{d}f}, 95% CI {r.lo:.{d}f}–{r.hi:.{d}f}'
def s4(nd, per): return S4[(S4.numerator_def == nd) & (S4.period == per)].iloc[0]
def s7(g, ab): return S7[(S7.group == g) & (S7.age_band == ab)].iloc[0]
fl = S9.set_index('step').loc
tot = S9.iloc[4]['count']; r50 = S9.iloc[3]['count']; covn = S9.iloc[5]['count']
sp = S2.set_index('specification').percent; spn = S2.set_index('specification')
five = S2.iloc[0:5].percent
SEG20 = 'cut 2020 (a priori in v2), common slopes'; SEG22 = 'cut 2022 (post hoc, exploratory), common slopes'; SEG22G = 'cut 2022 (post hoc, exploratory), group-specific slopes'
rr24 = s4('main J20-J22', '2024'); rr24l = s4('lower bound <1 year', '2024'); rrp1 = s4('main J20-J22', '2015-2021'); rrp2 = s4('main J20-J22', '2022-2024')
rrp1l = s4('lower bound <1 year', '2015-2021'); rrp2l = s4('lower bound <1 year', '2022-2024'); rr19 = s4('main J20-J22', '2019'); rr16 = s4('main J20-J22', '2016')
g = S5b
HI15 = sum(S7[(S7.group == g_) & (S7.age_band == 'both')].iloc[0].n_2015 for g_ in ['Sepsis','Meningitis/CNS','Osteomyelitis','Septic arthritis']); HI16 = sum(S7[(S7.group == g_) & (S7.age_band == 'both')].iloc[0].n_2016 for g_ in ['Sepsis','Meningitis/CNS','Osteomyelitis','Septic arthritis'])
V = {
 'tot': n(tot), 'r50': n(r50), 'cov': n(covn), 'n15': n(S10['n_2015_total']), 'n19': n(S10['n_2019_total']), 'n24': n(S10['n_2024_total']), 'n25': n(S10['n_2025_total']),
 'sh25': f(S10['share_2025_percent']), 'pb': f(t1.loc['Bronchiolitis/lower ARI', 'pct_total']), 'pblt1': f(S10['bronchiolitis_lt1_share_of_all_lt1_percent']),
 'nb': n(t1.loc['Bronchiolitis/lower ARI', 'individuals']), 'nb1': n(t1.loc['Bronchiolitis/lower ARI', 'aged_lt1']), 'nb117': n(S10['bronchiolitis_numerator_age_1_17_n']), 'pb117': f(S10['bronchiolitis_numerator_age_1_17_share_percent']),
 'age18': n(S9.iloc[1]['count']), 'sexU': f(S9.iloc[10]['percent_of_analytic_set']), 'proc': f(S9.iloc[11]['percent_of_analytic_set']), 'auto': f(S9.iloc[12]['percent_of_analytic_set']),
 'r_main24': f(S1.loc[2024, 'rate_main_per1000'], 1), 'r_lb24': f(S1.loc[2024, 'rate_lower_bound_lt1_per1000'], 1), 'r_int24': f(S1.loc[2024, 'rate_intermediate_per1000'], 1), 'r_high24': f(S1.loc[2024, 'rate_high_per1000'], 1),
 'r_main24_2': f(S1.loc[2024, 'rate_main_per1000'], 2), 'r_lb24_2': f(S1.loc[2024, 'rate_lower_bound_lt1_per1000'], 2),
 'one_in': f(S10['one_in_X_children_high_2024'], 0), 'inv24': f(1 / rr24.rate_ratio, 0), 'inv24l': f(1 / rr24l.rate_ratio, 0),
 'rr24': f(rr24.rate_ratio, 2), 'rr24ci': ci(rr24.ci_lo_approx, rr24.ci_hi_approx, 2), 'rr24l': f(rr24l.rate_ratio, 2), 'rr24lci': ci(rr24l.ci_lo_approx, rr24l.ci_hi_approx, 2),
 'rrp1': f(rrp1.rate_ratio, 2), 'rrp1ci': ci(rrp1.ci_lo_approx, rrp1.ci_hi_approx, 2), 'rrp2': f(rrp2.rate_ratio, 2), 'rrp2ci': ci(rrp2.ci_lo_approx, rrp2.ci_hi_approx, 2),
 'rrp1l': f(rrp1l.rate_ratio, 2), 'rrp2l': f(rrp2l.rate_ratio, 2), 'rr19': f(rr19.rate_ratio, 2), 'rr16': f(rr16.rate_ratio, 2), 'fold_rr': f(rrp2.rate_ratio / rrp1.rate_ratio, 1),
 'rr_min_main': f(S4[(S4.numerator_def == 'main J20-J22') & S4.period.str.match(r'^20\d\d$') & (S4.rate_ratio > 0)].rate_ratio.min(), 2),
 'sp_lo5': f(five.min(), 0), 'sp_hi5': f(five.max(), 0), 'sp_main': f(sp.iloc[0]), 'sp_cons': f(sp.iloc[8]), 'sh_p1': f(sp.iloc[9]), 'sh_p2': f(sp.iloc[10]), 'n_p1': n(spn.iloc[9].denominator), 'n_p2': n(spn.iloc[10].denominator),
 'sh_min1': f(S10['share_min_2015_2021_percent']), 'sh_max1': f(S10['share_max_2015_2021_percent']), 'sh_min2': f(S10['share_min_2022_2024_percent']), 'sh_max2': f(S10['share_max_2022_2024_percent']),
 'bn_min': n(S10['bronchiolitis_n_min_2015_2021']), 'bn_max': n(S10['bronchiolitis_n_max_2015_2021']), 'tn_min': n(S10['total_n_min_2015_2021']), 'tn_max': n(S10['total_n_max_2015_2021']),
 'sh19': f(S3.loc[2019, 'share_percent']), 'sh20': f(S3.loc[2020, 'share_percent']), 'sh22': f(S3.loc[2022, 'share_percent']), 'sh24': f(S3.loc[2024, 'share_percent']), 'sh25b': f(S3.loc[2025, 'share_percent']), 'sh16': f(S3.loc[2016, 'share_percent']),
 'apc_high': apcs('High plausibility', 'A.'), 'apc_int': apcs('Intermediate', 'A.'), 'apc_low': apcs('Potentially low value', 'A.'), 'apc_lowlb': apcs('Potentially low value, lower-bound numerator (<1 year)', 'A.'),
 'apcB_high': apcs('High plausibility', 'B.'), 'apcB_int': apcs('Intermediate', 'B.'), 'apcB_low': apcs('Potentially low value', 'B.'),
 'apcF2_high': apcs('High plausibility', 'F2.'), 'apcF2_int': apcs('Intermediate', 'F2.'), 'apcF2_low': apcs('Potentially low value', 'F2.'), 'apcG_low': apcs('Potentially low value', 'G.'), 'apcG_int': apcs('Intermediate', 'G.'),
 'apcC_high': apcs('High plausibility', 'C.'), 'apcE_high': apcs('High plausibility', 'E.'), 'apcE_int': apcs('Intermediate', 'E.'),
 'apc_uti': apcs('UTI', 'A.'), 'apc_sa': apcs('Septic arthritis', 'A.'), 'apc_pn': apcs('Pneumonia', 'A.'), 'apc_om': apcs('Osteomyelitis', 'A.'), 'apc_men': apcs('Meningitis/CNS', 'A.'), 'apc_sep': apcs('Sepsis', 'A.'),
 'alpha_lo': f(S5[S5.specification.str.startswith('A.') & S5.series.isin(['High plausibility', 'Intermediate', 'Potentially low value'])].alpha.min(), 2), 'alpha_hi': f(S5[S5.specification.str.startswith('A.') & S5.series.isin(['High plausibility', 'Intermediate', 'Potentially low value'])].alpha.max(), 2),
 'lb_years': int(S1.loc[2016:2024].lower_bound_ge_intermediate.sum()), 'main_years_ok': bool(S1.loc[2016:2024].main_ge_intermediate.all()), 'dw_lo': f(S5[S5.specification.str.startswith('A.') & S5.series.isin(['High plausibility', 'Intermediate', 'Potentially low value'])].durbin_watson.min(), 1), 'dw_hi': f(S5[S5.specification.str.startswith('A.') & S5.series.isin(['High plausibility', 'Intermediate', 'Potentially low value'])].durbin_watson.max(), 1),
 'acf_lo': f(S5[S5.specification.str.startswith('A.') & S5.series.isin(['High plausibility', 'Intermediate', 'Potentially low value'])].acf_lag1.min(), 2), 'acf_hi': f(S5[S5.specification.str.startswith('A.') & S5.series.isin(['High plausibility', 'Intermediate', 'Potentially low value'])].acf_lag1.max(), 2),
 'gr': f(g.iloc[0].ratio_of_annual_rate_ratios, 2), 'grci': ci(g.iloc[0].lo, g.iloc[0].hi, 2), 'gr2': f(g.iloc[1].ratio_of_annual_rate_ratios, 2), 'gr2ci': ci(g.iloc[1].lo, g.iloc[1].hi, 2),
 'grlb': f(g.iloc[2].ratio_of_annual_rate_ratios, 2), 'grlbci': ci(g.iloc[2].lo, g.iloc[2].hi, 2),
 'seg20_lvl': s6(SEG20, 'level'), 'seg20_slope': s6(SEG20, 'slope'), 'seg22_lvl': s6(SEG22, 'level'), 'seg22_slope': s6(SEG22, 'slope'), 'seg22_pre': s6(SEG22, 'pre'), 'seg22g_lvl': s6(SEG22G, 'level'),
 'seg22_dw': f(S6[S6.specification == SEG22].durbin_watson.iloc[0], 1), 'seg20_dw': f(S6[S6.specification == SEG20].durbin_watson.iloc[0], 1),
 'seg_alpha': f(S6[S6.specification == SEG22].alpha.iloc[0], 2),
 'step_all': f(s7('ALL classified (excl. R50)', 'both').fold_2022_vs_2021, 1), 'step_lt1': f(s7('ALL classified (excl. R50)', '<1').fold_2022_vs_2021, 1), 'step_117': f(s7('ALL classified (excl. R50)', '1-17').fold_2022_vs_2021, 1),
 'step_r50lt1': f(s7('Unspecified fever (R50)', '<1').fold_2022_vs_2021, 1), 'n21': n(s7('ALL classified (excl. R50)', 'both').n_2021), 'n22': n(s7('ALL classified (excl. R50)', 'both').n_2022),
 'step_b_lt1': f(s7('Bronchiolitis/lower ARI', '<1').fold_2022_vs_2021, 1), 'step_b_117': f(s7('Bronchiolitis/lower ARI', '1-17').fold_2022_vs_2021, 1),
 'sepsis24': f(S10['sepsis_rate_2024_per1000'], 1), 'sepsis24pct': f(S10['sepsis_rate_2024_per1000'] / 10, 1), 'men24': f(S10['meningitis_rate_2024_per1000'], 1), 'sepsis25': f(S10['sepsis_rate_2025_per1000_provisional'], 1), 'r_high25': f(S10['high_rate_2025_per1000_provisional'], 1),
 'enc_b': f(t1.loc['Bronchiolitis/lower ARI', 'encounters_per_individual'], 2), 'enc_sa': f(t1.loc['Septic arthritis', 'encounters_per_individual'], 2), 'enc_men': f(t1.loc['Meningitis/CNS', 'encounters_per_individual'], 2),
 'pn_pct': f(t1.loc['Pneumonia', 'pct_total'] + t1.loc['Bronchiolitis/lower ARI', 'pct_total']), 'high_pct': f(t1.loc[['Sepsis', 'Meningitis/CNS', 'Osteomyelitis', 'Septic arthritis'], 'pct_total'].sum()),
 'tot24': n(S10['total_n_2015_2024']), 'hl_main': f(S11.iloc[0].percent), 'hl_lo': f(S11.iloc[0:5].percent.min(), 0), 'hl_hi': f(S11.iloc[0:5].percent.max(), 0), 'hl_inf': f(S11.iloc[5].percent),
 'rr22': f(rr_(2022).rate_ratio, 2), 'rr2224': f(min(rr_(y).rate_ratio for y in (2022,2023,2024)), 2) + '–' + f(max(rr_(y).rate_ratio for y in (2022,2023,2024)), 2), 'rr23': f(rr_(2023).rate_ratio, 2), 'rrp1b': f(s4('main J20-J22', '2017-2021').rate_ratio, 2),
 'fr_h': f(s13('High', 'fold_rate_2022_vs_2021')), 'fr_i': f(s13('Intermediate', 'fold_rate_2022_vs_2021')), 'fr_l': f(s13('Potentially', 'fold_rate_2022_vs_2021')),
 'fr24_h': f(s13('High', 'fold_rate_2024_vs_2022')), 'fr24_i': f(s13('Intermediate', 'fold_rate_2024_vs_2022')), 'fr24_l': f(s13('Potentially', 'fold_rate_2024_vs_2022')),
 'lvl_h': s14('High plausibility'), 'lvl_i': s14('Intermediate'), 'lvl_l': s14('Potentially low value'), 'c7': s14('2022 level step (rate ratio)'),
 'r50s21': f(S12.loc[2021, 'r50_share_of_counts_lt1_percent']), 'r50s22': f(S12.loc[2022, 'r50_share_of_counts_lt1_percent']),
 'h15': n(HI15), 'h16': n(HI16), 'seg21_lvl': s6(SEG21, 'level'),
 'apc_high_pt': f(a5('High plausibility', 'A.').apc), 'apcB_high_pt': f(a5('High plausibility', 'B.').apc),
 'high_den24': n(rr24.den_high), 'pn_den21': n(S8.loc[2021, 'den_Pneumonia']), 'pn_den22': n(S8.loc[2022, 'den_Pneumonia']),
 'den_sep24': n(S8.loc[2024, 'den_Sepsis']), 'den_men24': n(S8.loc[2024, 'den_Meningitis/CNS']), 'den_sa24': n(S8.loc[2024, 'den_Septic arthritis']),
 'enc_uti': f(s15('UTI', 'both'), 2), 'enc_pn': f(s15('Pneumonia', 'both'), 2), 'enc_b_lt1': f(s15('Bronchiolitis/lower ARI', '<1'), 2), 'enc_b_117': f(s15('Bronchiolitis/lower ARI', '1-17'), 2),
 'j21_2020': n(66643), 'high_n1524': n(S10['high_n_2015_2024']), 'high_n24': n(S10['high_n_per_year_2024']), 'j21_24': n(S10['J21_n_2024']),
}
def R_(t): return re.sub(r'«(\w+)»', lambda m: str(V[m.group(1)]), t)

TITLES = [
"Procalcitonin testing in Colombian children, 2015–2025: rapid growth driven by bronchiolitis, rare use in serious bacterial infections",
"One in three procalcitonin tests in Colombian children is ordered for bronchiolitis: a nationwide analysis of administrative data, 2015–2025",
"Where does procalcitonin go? Appropriateness of procalcitonin use in children in a middle-income country, 2015–2025",
"Low-value procalcitonin testing in children: nationwide trends and appropriateness indicators from Colombian administrative data",
"Potentially low-value procalcitonin testing in children: nationwide trends and appropriateness indicators from Colombian administrative data",
"Procalcitonin testing in Colombian children by associated diagnosis, 2015–2025: an exploratory analysis of potentially low-value use in national administrative data",
]
TITLES.append("Procalcitonin testing in Colombian children by associated diagnosis, 2015–2024: an exploratory analysis of potentially low-value use in national administrative data")
TITLE = TITLES[6]
MAIN_KEYS = ['intro', 'methods', 'results', 'discussion']

_S = [
('abstract', """## Abstract

**Background** Procalcitonin (PCT) is increasingly used in children, but its associated diagnoses have rarely been described outside the United States. We described PCT use in Colombian children by diagnosis and examined potentially low-value use.

**Methods** Ecological time series of aggregated national administrative data (RIPS), 2015–2025 (2025 provisional; headline figures 2015–2024). We analysed individual-cell counts of children aged 0–17 years with PCT (not de-duplicated), excluding unspecified fever. Diagnoses were grouped a priori by the plausibility that PCT adds information: high (sepsis, meningitis, osteomyelitis, septic arthritis), intermediate (pneumonia, urinary tract infection) and potentially low value (bronchiolitis and other lower respiratory infection). The primary indicator (defined post hoc) was the rate ratio of testing per 1000 individuals seen, potentially low-value versus high-plausibility diagnoses; the secondary was their proportion of testing.

**Results** Bronchiolitis or other lower respiratory infection accounted for «hl_main»% of counts in 2015–2024 («hl_lo»–«hl_hi»% across specifications) and «hl_inf»% in infants younger than 1 year. In 2024, testing per individual seen was about «inv24»-fold more frequent in high-plausibility diagnoses (rate ratio «rr24», 95% CI «rr24ci»). The ratio was stable before 2022 (pooled «rrp1») and higher from 2022 («rr2224»), consistent with a level shift.

**Conclusions** PCT testing rose steeply; between about one-seventh and one-third of it was attached to potentially low-value diagnoses, reflecting volume more than propensity to test. The rate ratio is a candidate monitoring indicator requiring validation.

**Keywords** procalcitonin; child; low-value care; bronchiolitis; administrative data; Colombia"""),

('intro', """## Introduction

Procalcitonin (PCT) rises in systemic bacterial infection and much less in viral infection. In adults with acute respiratory infections, PCT-guided initiation and discontinuation of antibiotics reduced antibiotic exposure and 30-day mortality {schuetz}. In paediatrics, its best-established role is risk stratification for invasive bacterial infection in febrile infants, where it is incorporated in current guidance {normanbruce,pantell}. Evidence in other paediatric syndromes is more limited and consists mostly of diagnostic accuracy studies. A very low PCT concentration identified children hospitalised with pneumonia at low risk of typical bacterial infection {stockmann}, and PCT has been evaluated to distinguish pyelonephritis from cystitis in children with urinary tract infection {shaikh}. In both settings PCT is an adjunct to clinical assessment, not a replacement for it. The Surviving Sepsis Campaign paediatric guideline was updated in 2026 {ssc26}. [AUTHOR TO CONFIRM: read the full text of the 2026 guideline and cite its exact statement on PCT, with section, or state that it makes none; the abstract does not mention PCT.]

Bronchiolitis is the contrast. It is a viral illness for which the American Academy of Pediatrics guideline advises against routine laboratory studies {ralston}, a position reflected in the widespread agreement on avoiding unnecessary diagnostic tests among 32 guidelines in a systematic review {kirolos}. The 2025 Australasian update states that there is no role for blood tests in managing infants presenting to hospital or hospitalised with bronchiolitis, and suggests considering biomarkers including PCT only for infants with unexpected deterioration or admitted to intensive care {borland}. PCT may have a role in selected severe cases: in infants with severe bronchiolitis admitted to intensive care, in whom invasive bacterial infection was frequent, PCT discriminated infected from non-infected infants better than C-reactive protein {alejandre}. This evidence concerns a high-risk subgroup, not the general population of children with bronchiolitis.

Testing that is unlikely to change management is a form of low-value care, that is, a service that provides little or no benefit in a given clinical scenario and may cause harm or waste. In paediatrics the concept has been developed through the Choosing Wisely campaign, whose recommendations include avoiding chest radiographs and bronchodilators in bronchiolitis {quinonez} and reducing diagnostic testing for viral respiratory tract infections in emergency care {mullan}. It has been made measurable with claims-based indicators that pair a service with a diagnosis in which guidelines do not support it {schwartz14}. Children frequently receive low-value services {chua20}, and the estimated frequency depends on whether a narrow or a broad measure specification is used {chua16}. Such indicators have been built for commonly overused services, not for PCT.

PCT use in children has been described almost exclusively in the United States. In children's hospitals, PCT testing in hospitalised children increased faster than C-reactive protein testing and varied widely between centres {cotter}. In emergency departments, PCT use rose from 0.2% of visits in 2016 to 1.8% in 2020 {dorney}, and in bronchiolitis in children aged 2–23 months it increased 14-fold between 2016 and 2022 without a hospital-level association with lower antibiotic prescribing {bakkum}. These studies show that use is growing, but none grouped the diagnoses associated with testing by the plausibility that PCT adds information, and none examined indicators of potentially low-value use. We did not conduct a documented systematic search, so we do not claim that no such study exists outside the United States; to our knowledge, little is known about this question in middle-income countries, where access, costs and national guidance on paediatric indications may differ from those of high-income countries.

In Colombia, the Individual Health Service Records (RIPS) capture procedures billed across the health system and have been used to describe health care use for paediatric respiratory diseases {buendia_ira}. We aimed to describe national trends in PCT use among children between 2015 and 2024 (2025 provisional) by the associated diagnosis, using a pragmatic grouping by the plausibility of added diagnostic information, and to examine two indicators of potentially low-value use that can be calculated from routinely collected data. The analysis is descriptive; the sensitivity and segmented analyses were added after the initial analysis and are labelled exploratory."""),

('methods', """## Methods

### Design and data source

We conducted an ecological time-series study using aggregated RIPS data obtained from the cube of the Integrated Social Protection Information System (SISPRO) {sispro}, queried in November 2026. The report follows the RECORD statement for studies using routinely collected data {record}; the completed checklist is Table S2. The study used aggregated, anonymised, publicly accessible administrative data from SISPRO-RIPS, with no individual information. Under Colombian regulation (Resolution 8430 of 1993) it is classified as research without risk and does not require ethics committee approval or informed consent {res8430}. The cube provides the number of individuals and of encounters per cell (file type, age band, sex, procedure, diagnostic group and year). Individuals cannot be followed across cells, and a PCT test cannot be linked to its result or to antibiotic use. The diagnosis is the one attached to the procedure record in RIPS [AUTHOR TO CONFIRM: whether the principal diagnosis of the procedure record or of the episode was used]. The analysis was not pre-registered. The original analyses (rates, APC and a segmented model with a cut at 2020) were specified first; the sensitivity analyses, the change of the primary indicator to the rate ratio and the models with a cut at 2022 were added afterwards and are exploratory (post hoc).

### Population and diagnosis grouping

We included individuals aged 0–17 years with at least one PCT procedure (CUPS codes 906841, automated, and 906847, manual) between 2015 and 2025. The extract also contained an age band "18", which was excluded (these were «age18» individual-cell counts), and a sex category "unknown" («sexU»% of counts), which was retained in totals. We excluded records with a diagnosis of unspecified fever (R50): this non-specific code is assigned to fevers of any cause and age, often as a provisional diagnosis, and does not identify febrile infants without a source, in whom PCT has its best-established role. Figure S1 gives the data flow.

Diagnoses were grouped by the plausibility that PCT adds diagnostic information on serious bacterial infection. High plausibility: sepsis, meningitis and other central nervous system infections, osteomyelitis and septic arthritis. Intermediate: pneumonia and urinary tract infection. Potentially low value: bronchiolitis and other acute lower respiratory infection. COVID-19 was described separately. [AUTHOR TO CONFIRM: exact ICD-10 codes used in numerator and denominator, for each group (Table S1).] This grouping is a pragmatic judgement of the authors, not guideline endorsement: to our knowledge, no guideline recommends routine PCT testing for these diagnoses outside the evaluation of febrile infants {pantell}. The levels reflect the prior probability of serious bacterial infection and of benefit from an added biomarker; they have not been validated against clinical records and label diagnoses, not individual test requests. The intermediate group may include viral pneumonia and influenza, which cannot be separated in the extract. For bronchiolitis, guidelines advise against routine blood tests in infants {ralston,kirolos,borland}; for other lower respiratory infection in older children we cite no specific guidance.

### Outcomes and indicators

The unit of count is the individual-cell count: an individual with PCT is counted once per cell of the cube (diagnostic group, year, age band, sex, file type and assay). Because cells are summed, the same person may be counted more than once within a group and year (for example with both automated and manual assays, with records in more than one file, or when turning 1 year of age within the year), across groups and across years; counts are not de-duplicated, and proportions of counts (for example by age or sex) are proportions of cell counts. The rate was the number of such counts per 1000 individuals seen in RIPS with the same diagnostic group and year (all ages 0–17, any setting), from a parallel query. For bronchiolitis and other lower respiratory infection the denominator was the total number of individuals aged 0–17 seen with acute bronchiolitis (J21) each year (2015–2024); no age-specific J21 denominator was available, and no 2025 denominator was available. The numerator is broader than the denominator because it includes other lower respiratory infections and ages 1–17. We therefore report the rate with two numerator definitions: all ages and the full numerator group (main), and infants younger than 1 year only (lower bound). The primary indicator was the rate ratio of potentially low-value to high-plausibility diagnoses; it was defined post hoc, after the initial analysis. The secondary indicator was the proportion of counts attached to potentially low-value diagnoses, for which we report five specifications restricted to 2015–2024 and the corresponding specifications with 2025 (Table 3). As an indicator of repetition we calculated encounters per individual; encounters are not tests.

### Statistical analysis

Counts were described by year, group, age (younger than 1 year vs 1–17 years), sex and file type. The cube does not identify the clinical setting (emergency department, inpatient or outpatient). The annual percentage change (APC) in the rate between 2015 and 2024 was estimated as (exp(β) − 1) × 100 from negative binomial (NB2) regression with calendar year as the covariate and the logarithm of the denominator as an offset, for each level (counts and denominators summed across its groups) and each group. Rate ratios by year have approximate 95% confidence intervals from the Poisson variance of the numerators only; these ignore overdispersion and the uncertainty of the denominators and are therefore anticonservative. We excluded 2025 from the trend models because its denominators nearly doubled in most groups (repository file S8), suggesting a change in reporting; 2025 figures are reported as provisional. Exploratory sensitivity analyses: APC for 2017–2024 (excluding years with minimal counts); APC excluding 2019, when denominators for several groups doubled; APC including 2025 where denominators exist; separate APC for 2015–2021, 2017–2021 and 2022–2024 (for 2022–2024, three points, we report only simple ratios of rates without confidence intervals); and period-pooled rates and ratios (2015–2021 vs 2022–2024) instead of single base years. A group × year interaction in a single model, comparing growth in potentially low-value with high-plausibility diagnoses, is reported as a secondary analysis; because the series has a step, it summarises the step and not an annual growth, and it mixes the J21 denominator with denominators from other queries. We report the dispersion parameter (alpha), the Durbin–Watson statistic and the lag-1 autocorrelation of Pearson residuals; with ten annual points (fewer in sub-periods) these diagnostics have little power and are reported descriptively. We fitted segmented negative binomial models for 2015–2024 with a change in level and slope, pooling the six groups with RIPS denominators (sepsis, meningitis, osteomyelitis, septic arthritis, pneumonia and urinary tract infection; bronchiolitis is therefore not included) with group fixed effects {bernal}: first with a cut at 2020, the start of the COVID-19 pandemic, and then, because the step in the data occurred in 2022, with cuts at 2022 and 2021 chosen after inspecting the data (post hoc), also with group-specific slopes. Because the cut was chosen after inspecting the data, its confidence interval and p value overstate the evidence, as they do not account for the search over break points. To address the exclusion of bronchiolitis, we fitted an additional exploratory model with all seven groups (bronchiolitis with the J21 denominator), group-specific trends and a 2022 step that was either common or specific to each plausibility level. To explore where the 2022 step occurred we compared counts by age band and the share of unspecified fever among counts in infants. Analyses were performed in Python 3 (pandas and statsmodels); code and aggregated data are in the repository listed under Data availability."""),

('results', """## Results

### General characteristics

Between 2015 and 2025 the extract contained «tot» individual-cell counts of children aged 0–17 years with PCT, excluding unspecified fever («r50» counts excluded; Figure S1). Of these, «proc»% were recorded in the procedures file of RIPS (the clinical setting cannot be identified in the extract) and «auto»% used the automated assay; 53.1% were male and 41.0% were younger than 1 year (proportions of counts). The annual number rose from «n15» in 2015 to «n19» counts in 2019, «n24» counts in 2024 and «n25» counts in 2025; the last year accounted for «sh25»% of the period (provisional). Table 1 describes all years; headline figures below use 2015–2024 («tot24» counts).

Pneumonia and bronchiolitis or other lower respiratory infection accounted for «pn_pct»% of counts (Table 1). In infants younger than 1 year, bronchiolitis or other lower respiratory infection was the most frequent associated diagnosis («hl_inf»% of counts in 2015–2024), followed by pneumonia and urinary tract infection. High-plausibility diagnoses accounted for «high_pct»% of the total. Encounters per individual ranged between «enc_b» (bronchiolitis or other lower respiratory infection) and «enc_sa» (septic arthritis) per diagnostic group.

### Rate of testing by diagnosis group

In 2024 the rate of testing was «r_high24» per 1000 individuals seen in high-plausibility diagnoses and «r_int24» in intermediate diagnoses (Table 2). In bronchiolitis or other lower respiratory infection it was between «r_lb24» (infants younger than 1 year only) and «r_main24» (main numerator) per 1000, depending on the numerator definition, similar to the intermediate group; «pb117»% of the main numerator (n = «nb117») were aged 1–17 years, ages to which bronchiolitis guidance does not apply. The main-numerator rate was at or above the intermediate rate in every year from 2016 to 2024 but not in 2015, and the lower-bound rate was at or above it in «lb_years» of 9 years from 2016 (repository file S1).

Per individual seen, testing was more frequent in high-plausibility than in potentially low-value diagnoses in every year. The rate ratio (potentially low value to high plausibility) was «rr24» in 2024 (approximate 95% CI «rr24ci»), that is, testing was about «inv24» times more frequent per child seen in high-plausibility diagnoses; with the infant-only numerator it was «rr24l» («rr24lci»), about «inv24l» times. The rate ratio was stable before 2022 (pooled «rrp1» in 2015–2021 and «rrp1b» in 2017–2021) and higher and stable from 2022 («rr22», «rr23» and «rr24» in 2022, 2023 and 2024; pooled «rrp2», «rrp2ci»), a «fold_rr»-fold difference between periods (infant-only numerator: «rrp1l» to «rrp2l»), consistent with a level shift rather than a continuing trend. Single years before 2022 vary widely (from «rr_min_main» to «rr24» in the main numerator, 2016–2024, with «bn_min»–«bn_max» counts per year in bronchiolitis before 2022) and the ratio in 2016 («rr16») was higher than in 2019 («rr19»), so we do not use single base years. The group × year interaction (secondary analysis; Table 4) was «gr» (95% CI «grci»; «grlb» («grlbci») with the infant-only numerator; «gr2» («gr2ci») for 2017–2024); it summarises the step, not an annual growth.

### Proportion of testing attached to potentially low-value diagnoses

In 2015–2024, bronchiolitis or other lower respiratory infection accounted for «hl_main»% of counts (main specification) and between «hl_lo»% and «hl_hi»% across five specifications (Table 3); the lowest value («hl_lo»%) used the infant-only numerator and included unspecified fever in the denominator. Including 2025 (provisional), the main specification gave «pb»%. The proportion was unstable before 2022 («sh_min1»–«sh_max1»%, based on «bn_min»–«bn_max» counts per year in bronchiolitis and «tn_min»–«tn_max» in total) and «sh_min2»–«sh_max2»% from 2022 to 2024 (pooled: «sh_p1»% in 2015–2021 vs «sh_p2»% in 2022–2024). It was «sh20»% in 2020, when the number of individuals seen with J21 fell to «j21_2020».

### Trends and the 2022 step

Between 2015 and 2024 the APC was «apc_high» for high-plausibility diagnoses, «apc_int» for intermediate diagnoses and «apc_low» for bronchiolitis or other lower respiratory infection («apc_lowlb» with the infant-only numerator). By group it ranged from «apc_sep» for sepsis to «apc_uti» for urinary tract infection (pneumonia «apc_pn», meningitis «apc_men», osteomyelitis «apc_om», septic arthritis «apc_sa»). Excluding 2015–2016 reduced the APC for high-plausibility diagnoses from «apc_high_pt»% to «apcB_high_pt»% (2017–2024; intermediate «apcB_int», potentially low value «apcB_low»); before the step (2017–2021) it was «apcF2_high», so the full-period APC mainly reflects the 2022 step and the minimal early counts («h15» and «h16» counts in high-plausibility diagnoses in 2015 and 2016). Excluding 2019 gave «apcC_high» for high plausibility, and including 2025, «apcE_high». Dispersion was moderate (alpha «alpha_lo»–«alpha_hi» across the three levels); the lag-1 autocorrelation of residuals ranged from «acf_lo» to «acf_hi» (Durbin–Watson «dw_lo»–«dw_hi»; Table 4), which with ten points are descriptive only. The log-linear model is a coarse summary because of the visible step in 2022.

Counts rose in all groups in 2022: the total number of individual-cell counts increased from «n21» in 2021 to «n22» in 2022 (×«step_all»), by ×«step_lt1» in infants younger than 1 year and ×«step_117» in children aged 1–17 years; for bronchiolitis or other lower respiratory infection the factors were ×«step_b_lt1» and ×«step_b_117», respectively (repository file S7). The rise in rates differed by level: from 2021 to 2022 the rate rose ×«fr_h» in high-plausibility, ×«fr_i» in intermediate and ×«fr_l» in potentially low-value diagnoses (repository file S13). In an exploratory model with all seven groups, group-specific trends and a level-specific 2022 step, the rate ratio for the change in level was «lvl_h» in high-plausibility, «lvl_i» in intermediate and «lvl_l» in potentially low-value diagnoses (common step, seven groups: «c7»; repository file S14). In infants younger than 1 year, counts with unspecified fever rose ×«step_r50lt1» from 2021 to 2022, less than in classified diagnoses (×«step_lt1»), and the share of unspecified fever among counts in this age group fell from «r50s21»% in 2021 to «r50s22»% in 2022 (repository file S12). From 2022 to 2024 the rate changed by ×«fr24_h» (high plausibility), ×«fr24_i» (intermediate) and ×«fr24_l» (potentially low value); we give no confidence intervals for these three-point changes. Before the step, growth in high-plausibility diagnoses was small when years with minimal counts were excluded (2017–2021: «apcF2_high»), while the intermediate and potentially low-value groups grew from a very low base («apcF2_int»; «apcF2_low»).

In the a priori segmented model with a cut at 2020 (six groups with RIPS denominators; bronchiolitis not included), no change was detected in level (rate ratio «seg20_lvl») or slope («seg20_slope»), but the intervals were wide. In the post hoc model with a cut at 2022 (exploratory), the level rose (rate ratio «seg22_lvl») with no detectable change in slope («seg22_slope»); the result was similar with group-specific slopes (level «seg22g_lvl»). With a cut at 2021, no change in level was detected («seg21_lvl»), consistent with a step in 2022 and not in 2021.

### Serious bacterial infections

In 2024, the rate was «sepsis24» per 1000 individuals seen with sepsis («sepsis24pct»%) and «men24» with meningitis; overall, one in «one_in» children seen with a high-plausibility diagnosis had a PCT counted («r_high24» per 1000). In 2025 (provisional) the corresponding rates were «sepsis25» for sepsis and «r_high25» overall.""")
]
_DISC = """## Discussion

In this nationwide analysis of administrative data, PCT testing in Colombian children grew from «n15» individual-cell counts in 2015 to «n24» counts in 2024. Bronchiolitis or other lower respiratory infection accounted for «hl_main»% of counts in 2015–2024 («hl_lo»–«hl_hi»% across specifications; «hl_inf»% in infants younger than 1 year). This share mainly reflects the large number of children seen with these diagnoses («j21_24» seen with J21 alone in 2024, against «high_den24» seen with high-plausibility diagnoses), not a higher propensity to test them. Per child seen, testing in 2024 was about «inv24» times more frequent in high-plausibility diagnoses than in bronchiolitis or other lower respiratory infection (rate ratio «rr24»), and about «inv24l» times with an infant-only numerator. The ratio was stable before 2022 and higher and stable from 2022, so the gap was smaller from 2022 onwards, as a level shift and not as a continuing trend. We therefore do not conclude that testing is not concentrated in the diagnoses where it is most plausible; per patient it is. What the data show is a large absolute volume of testing attached to diagnoses for which routine blood testing is not advised in infants {ralston,borland}.

Counts rose in all groups in 2022, but the rise in rates was larger in respiratory diagnoses (×«fr_i» and ×«fr_l») than in high-plausibility diagnoses (×«fr_h»), and this differential step explains most of the narrower gap. The a priori model with a cut at 2020 did not detect a change, but its intervals were wide (level rate ratio «seg20_lvl»), so it neither supports nor excludes an effect of the pandemic. The cut at 2022 was chosen after inspecting the data, so its interval overstates the evidence; with a cut at 2021 no change was detected («seg21_lvl»). A rise in all groups suggests, at least in part, a factor acting on testing; its larger size in respiratory diagnoses suggests that respiratory-specific factors also contributed. We offer four hypotheses, none of which we tested. First, the American Academy of Pediatrics guideline for well-appearing febrile infants aged 8 to 60 days, published in August 2021, incorporated PCT {pantell}. The data give this hypothesis limited support: the step was similar in children aged 1–17 years (×«step_117») and in infants (×«step_lt1»), and testing in infants with unspecified fever, the code expected for a febrile infant with a negative evaluation, rose less (×«step_r50lt1») than in classified diagnoses, so that its share of infant counts fell from «r50s21»% in 2021 to «r50s22»% in 2022. This pattern is also compatible with a shift in coding from unspecified fever to specific respiratory diagnoses, which would itself enlarge the potentially low-value group. We found no evidence on whether this US guideline was adopted in Colombia, the guideline applies to well-appearing infants aged 8–60 days with stated exclusions {pantell}, and our age bands do not isolate them. Second, wider availability of automated PCT assays in laboratories and hospitals after the pandemic. Third, changes in contracting, tariffs or coding of procedures. Fourth, a rebound of respiratory infections after the pandemic, together with greater familiarity with PCT as a respiratory biomarker during COVID-19, which would fit a larger step in respiratory than in invasive diagnoses; the number of children seen with pneumonia rose from «pn_den21» in 2021 to «pn_den22» in 2022. These explanations are not mutually exclusive and cannot be separated with aggregated data. The 2025 figures, which account for «sh25»% of all counts, coincided with the phased adoption of RIPS as a mandatory support of the electronic invoice [AUTHOR TO CONFIRM: Resolution 2275 of 2023 of the Ministry of Health and its amendments, with operation dates between October 2024 and April 2025; verify the official text and add it as a normative reference] and with a near doubling of denominators in almost all groups (repository file S8); we treat them as provisional and base our headline figures on 2015–2024.

The bronchiolitis finding needs careful interpretation. The diagnosis attached to a procedure record may be the reason for the order or a diagnosis assigned at billing; we cannot tell which. A febrile infant may have PCT measured to exclude invasive bacterial infection and receive a diagnosis of bronchiolitis once a viral cause is evident; the test would then have been reasonable. Encounters with PCT per individual were lower in bronchiolitis or other lower respiratory infection («enc_b») than in meningitis («enc_men») or septic arthritis («enc_sa»), but similar to urinary tract infection («enc_uti») and pneumonia («enc_pn»), and slightly higher in infants («enc_b_lt1») than in older children («enc_b_117»); this measure therefore does not distinguish a single screening test from repeated testing. Some use may also correspond to severe bronchiolitis with suspected bacterial coinfection {alejandre}. The numerator also includes other lower respiratory infections and ages 1–17 («pb117»%), and the rate depends on the numerator definition («r_lb24_2» to «r_main24_2» per 1000 in 2024, similar to intermediate diagnoses, «r_int24»). We therefore describe the use as potentially low value; the indicators measure the share of testing attached to diagnoses for which routine tests are not advised, not the share of tests that were unjustified, and we cannot estimate what fraction is truly unnecessary.

Our results are consistent in direction with US studies, in which PCT use rose faster than C-reactive protein with wide variation between hospitals, and febrile young infants had the highest proportion tested (18%), a group that our analysis excluded {cotter}; bronchiolitis was among the conditions with the highest testing in emergency departments {dorney}, and in children aged 2–23 months with bronchiolitis testing rose 14-fold without an association between hospital-level PCT use and antibiotic prescribing {bakkum}. Levels are not comparable: for sepsis, 15% of US hospitalisations had PCT in 2017–2018 {cotter}, against «sepsis24pct»% of individuals seen with sepsis in any setting in Colombia in 2024.

Testing in serious bacterial infections is descriptive and should not be read as under-use. In 2024 one in «one_in» children seen with a high-plausibility diagnosis had a PCT counted. Guidelines do not make PCT mandatory in these diagnoses, other tests may be used instead (cerebrospinal fluid analysis, C-reactive protein), availability outside large urban centres may matter, and PCT may be billed under other codes. Importantly, PCT performed during hospital admissions and billed within packages, stays or global payments may not appear as an individual procedure; this would under-estimate testing in sepsis and meningitis more than in outpatient diagnoses and would bias the rate ratio of potentially low-value to high-plausibility diagnoses upwards, that is, towards a smaller apparent gap; the true per-patient concentration in high-plausibility diagnoses may therefore be larger than observed, and changes in packaging over time could contribute to the apparent narrowing. We cannot quantify this.

The rate ratio and the proportion can be calculated from the RIPS cube without individual-level data, but the proportion depends on the number of children seen with each diagnosis and on the intensity of the respiratory syncytial virus season (it was «sh20»% in 2020, when J21 diagnoses fell sharply) and varied from «hl_lo»% to «hl_hi»% by specification, and the rate ratio depends on denominators that are not equivalent between groups. Neither has been validated or measures appropriateness, in line with claims-based low-value care measures, whose estimates depend on specification {schwartz14,chua16}. Validation could review a sample of records of infants with bronchiolitis and PCT, for example the proportion followed by antibiotic initiation. We suggest using the indicators for monitoring and for targeting audit, not for judging clinicians or institutions.

### Strengths and limitations

RIPS covers the health system, and the analysis is reproducible from the aggregated data. First, the unit of count is the individual-cell count, so the same person may be counted more than once; the cube did not allow unique individuals to be obtained. Second, we could not establish that numerator and denominator queries use identical code lists [AUTHOR TO CONFIRM: see Table S1]; rates are interpretable only if they do, and with denominators of «den_sep24», «den_men24» and «den_sa24» children in 2024 for sepsis, meningitis and septic arthritis, a mismatch would inflate the high-plausibility rate. Third, the diagnosis is the one attached to the procedure record, possibly assigned after the test or at billing, and not necessarily the one that prompted the request; the clinical setting (emergency, inpatient, outpatient) cannot be identified, and low value means potentially low value. Fourth, the grouping is a pragmatic judgement not validated against clinical records; the intermediate group includes viral pneumonia and influenza, and for osteomyelitis and septic arthritis the high-plausibility label rests on clinical reasoning more than on guideline text. Fifth, PCT cannot be linked to its result, antibiotic use or outcomes. Sixth, the bronchiolitis rate uses a broader numerator than denominator, the denominator is not age-specific and 2025 is missing; procedures billed within hospital packages may be missed. Seventh, by excluding unspecified fever («r50» counts) we did not assess use in febrile infants, where the best-supported indication lies. Eighth, the series starts with very small counts («n15» in 2015) and has a step in 2022 that a log-linear trend summarises poorly; the models with a cut at 2022, the period comparisons and the 7-group model were not planned and are exploratory, rate-ratio confidence intervals are anticonservative, and 2025 is provisional. Ninth, the findings come from one country and one payment system and may not transfer to other middle-income settings.

## Conclusions

PCT testing in Colombian children rose steeply between 2015 and 2024, with a step in 2022 in all diagnosis groups that was larger in respiratory diagnoses. Between about one-seventh and one-third of testing (14–32% depending on specification) was attached to bronchiolitis or other lower respiratory infection, for which routine blood testing is not advised in infants; this reflects the volume of children seen with these diagnoses more than a higher propensity to test them, since per child seen testing remained about «inv24» to «inv24l» times more frequent in high-plausibility diagnoses, although the gap was smaller from 2022 onwards. Because diagnoses may be recorded after the test, this use is potentially, not definitely, low value. The rate ratio and the proportion are candidate indicators for monitoring that require validation against clinical records. The influence of the 2021 febrile infant guidance, test availability, respiratory infection rebound and changes in reporting on the 2022 step should be examined with data that separate infants aged 8–60 days and with record-level linkage."""

_DECL = """## Declarations

**Ethics approval and consent to participate** This study used aggregated, anonymised, publicly accessible administrative data from SISPRO-RIPS. Under Colombian regulation (Resolution 8430 of 1993), it is classified as research without risk and does not require ethics committee approval or informed consent {res8430}.

**Author contributions** JAB conceived the study, obtained and analysed the data and wrote the manuscript.

**Funding** This study received no external funding. It was carried out at the Universidad de Antioquia.

**Conflicts of interest** [AUTHOR TO CONFIRM; proposed text for the author to review and correct: The author received no funding for this study, which was carried out at the Universidad de Antioquia. The author has given a talk on procalcitonin sponsored by Thermo Fisher Scientific (December 2026); this sponsorship is unrelated to the funding of this study. Between March 2024 and March 2025 the author worked as an independent contractor health economics modeller for AbbVie, in work not related to procalcitonin. The author declares no other financial relationships with industry in the last 36 months.]

**Data availability** The aggregated data used in the analysis are embedded in the analysis script, which, with the sensitivity analysis script and outputs, will be deposited in a public repository with a DOI [AUTHOR TO CONFIRM: repository and DOI (OSF or Zenodo)]. The original data are public in the SISPRO cube.

**Use of artificial intelligence** Large language model tools were used to assist with data analysis code, translation and language editing. The author reviewed and verified all analyses and text and takes full responsibility for the content."""

S = [(k, R_(md)) for k, md in _S] + [('discussion', R_(_DISC)), ('declarations', R_(_DECL))]
# keep section order: abstract, intro, methods, results, discussion(+conclusions), declarations
S = [x for x in S if x[0] in ('abstract', 'intro', 'methods', 'results')] + [x for x in S if x[0] == 'discussion'] + [x for x in S if x[0] == 'declarations']

TITLEPAGE = {'lines': [
 "Jefferson Antonio Buendía Rodríguez, MD, MSc, PhD",
 "Faculty of Medicine, Universidad de Antioquia, Medellín, Colombia",
 "Correspondence: Jefferson Antonio Buendía Rodríguez, Faculty of Medicine, Universidad de Antioquia, Medellín, Colombia; [AUTHOR TO COMPLETE: email]",
 "ORCID: [AUTHOR TO COMPLETE: ORCID]",
 "Running title: Procalcitonin use in Colombian children",
], 'counts': "Tables: 4. Figures: 1. Supplementary: Tables S1–S2, Figure S1."}

def _g(name): return t1.loc[name]
_rows1 = []
for name, lab, lv in [('Pneumonia', 'Pneumonia', 'Intermediate'), ('Bronchiolitis/lower ARI', 'Bronchiolitis and other lower respiratory infection', 'Potentially low value'), ('UTI', 'Urinary tract infection', 'Intermediate'),
                      ('Sepsis', 'Sepsis', 'High'), ('COVID-19', 'COVID-19', 'Described separately'), ('Meningitis/CNS', 'Meningitis and other CNS infections', 'High'),
                      ('Osteomyelitis', 'Osteomyelitis', 'High'), ('Septic arthritis', 'Septic arthritis', 'High')]:
    r = _g(name); _rows1.append([lab, lv, n(r.individuals), f(r.pct_total), n(r.aged_lt1), f(r.encounters_per_individual, 2)])
_rows1.append(["**Total**", "", f"**{V['tot']}**", "**100**", f"**{n(t1.aged_lt1.sum())}**", ""])
_rows2 = []
for y in range(2015, 2026):
    if y <= 2024:
        r = S1.loc[y]; rrm = S4[(S4.numerator_def == 'main J20-J22') & (S4.period == str(y))].iloc[0]; rrl = S4[(S4.numerator_def == 'lower bound <1 year') & (S4.period == str(y))].iloc[0]
        _rows2.append([str(y), f(r.rate_high_per1000, 2), f(r.rate_intermediate_per1000, 2), f"{r.rate_lower_bound_lt1_per1000:.2f}–{r.rate_main_per1000:.2f}", f"{rrm.rate_ratio:.2f} ({rrm.ci_lo_approx:.2f}–{rrm.ci_hi_approx:.2f})", f(rrl.rate_ratio, 2)])
    else:
        _rows2.append([f"{y} (provisional)", f(t2.loc[y, 'High'], 2), f(t2.loc[y, 'Intermediate'], 2), "—", "—", "—"])
for lab, per in [('2015–2021 (pooled)', '2015-2021'), ('2022–2024 (pooled)', '2022-2024')]:
    m_ = s4('main J20-J22', per); l_ = s4('lower bound <1 year', per)
    _rows2.append([lab, f(m_.rate_high_per1000, 2), "", f"{l_.rate_low_per1000:.2f}–{m_.rate_low_per1000:.2f}", f"{m_.rate_ratio:.2f} ({m_.ci_lo_approx:.2f}–{m_.ci_hi_approx:.2f})", f(l_.rate_ratio, 2)])
_rows3 = [[r.specification, n(r.numerator), n(r.denominator), f(r.percent)] for r in S11.itertuples()] + [[r.specification + ' [with 2025]' if i < 9 else r.specification, n(r.numerator), n(r.denominator), f(r.percent)] for i, r in enumerate(S2.itertuples())]
_rows4 = []
for ser, lab in [('High plausibility', 'High plausibility'), ('Intermediate', 'Intermediate'), ('Potentially low value', 'Potentially low value (main numerator)')]:
    for sp_, sl in [('A.', '2015–2024'), ('B.', '2017–2024'), ('C.', '2015–2024 excl. 2019'), ('E.', '2015–2025'), ('F2.', '2017–2021'), ('G.', '2022–2024')]:
        rr = S5[(S5.series == ser) & S5.specification.str.startswith(sp_)]
        if rr.empty: continue
        r = rr.iloc[0]; _rows4.append([lab, sl, f(r.apc), ('n/e' if sp_ == 'G.' else (ci(r.lo, r.hi) if pd.notna(r.lo) else 'n/e')), f(r.alpha, 2), f(r.durbin_watson, 1), f(r.acf_lag1, 2)])
for sp_, lab in [(SEG20, 'Segmented, cut 2020 (a priori): level'), (SEG22, 'Segmented, cut 2022 (post hoc, exploratory): level')]:
    r = S6[(S6.specification == sp_) & S6.term.str.startswith('level')].iloc[0]; rs = S6[(S6.specification == sp_) & S6.term.str.startswith('slope')].iloc[0]
    _rows4.append([lab, 'rate ratio', f"{r.rate_ratio:.2f}", ci(r.lo, r.hi, 2), f(r.alpha, 2), f(r.durbin_watson, 1), f(r.acf_lag1, 2)])
    _rows4.append([lab.replace('level', 'slope'), 'rate ratio/year', f"{rs.rate_ratio:.2f}", ci(rs.lo, rs.hi, 2), '', '', ''])
_rows4.append(['Group × year interaction (secondary; summarises a step, not a trend)', '2015–2024', f(S5b.iloc[0].ratio_of_annual_rate_ratios, 2), ci(S5b.iloc[0].lo, S5b.iloc[0].hi, 2), f(S5b.iloc[0].alpha, 2), '', ''])
TABLES = [
{'caption': "Table 1 Individual-cell counts with procalcitonin by diagnostic group and plausibility level, Colombia 2015–2025 (all years; 2025 provisional)",
 'header': ["Diagnostic group", "Level", "Counts with PCT", "% of total", "Aged <1 year", "Encounters per individual"],
 'widths': [0.32, 0.18, 0.13, 0.11, 0.12, 0.14], 'rows': _rows1,
 'footnote': "ARI, acute respiratory infection; CNS, central nervous system; PCT, procalcitonin. Counts are not de-duplicated across groups or years. «r50» counts with unspecified fever (R50) were excluded. ICD-10 codes by group: Table S1.".replace('«r50»', V['r50'])},
{'caption': "Table 2 Counts with procalcitonin per 1000 individuals seen, by plausibility level, and rate ratio (primary indicator)",
 'header': ["Year", "High plausibility", "Intermediate", "Potentially low value (range*)", "Rate ratio, low value/high (approx. 95% CI)", "Rate ratio, infant-only numerator"],
 'widths': [0.17, 0.14, 0.13, 0.19, 0.22, 0.15], 'rows': _rows2,
 'footnote': "*Range between the infant-only numerator (<1 year) and the main numerator (bronchiolitis and other lower respiratory infection, 0–17 years); denominator: individuals seen with J21 (all ages, no 2025 data). Confidence intervals use the Poisson variance of numerators only. Single years with minimal counts (2015–2017) are imprecise. 2025 is provisional."},
{'caption': "Table 3 Proportion of counts with procalcitonin attached to bronchiolitis or other lower respiratory infection: sensitivity to specification (exploratory)",
 'header': ["Specification", "Numerator", "Denominator", "%"], 'widths': [0.6, 0.14, 0.14, 0.12], 'rows': _rows3,
 'footnote': "Main specification (2015–2024) in the first row; the last rows include 2025 (provisional) or give period-pooled values. Numerator is bronchiolitis and other lower respiratory infection unless stated. R50, unspecified fever."},
{'caption': "Table 4 Annual percentage change (APC) in the rate of testing, segmented regression and group × year interaction: sensitivity and diagnostics (exploratory)",
 'header': ["Series / model", "Period / scale", "APC % or rate ratio", "95% CI", "Alpha", "Durbin–Watson", "ACF lag 1"], 'widths': [0.28, 0.17, 0.12, 0.15, 0.08, 0.1, 0.1], 'rows': _rows4,
 'footnote': "Negative binomial (NB2) models with log(denominator) offset. n/e, not estimable. 2022–2024 estimates rest on three points and are given without confidence intervals. Durbin–Watson and ACF are descriptive with so few points. Segmented models pool six groups with RIPS denominators, group fixed effects, 2015–2024; the cut at 2022 is post hoc."},
]
TABLES_SUPP = [
{'caption': "Table S1 ICD-10 code lists used in numerator (PCT cube) and denominator (RIPS cube) queries, by diagnostic group (template; to be completed by the author)",
 'header': ["Diagnostic group", "Numerator ICD-10 codes", "Denominator ICD-10 codes", "Identical lists? (Y/N)", "Query date"],
 'widths': [0.28, 0.24, 0.24, 0.12, 0.12],
 'rows': [[g_, "[AUTHOR TO CONFIRM]", "[AUTHOR TO CONFIRM]", "[AUTHOR TO CONFIRM]", "[AUTHOR TO CONFIRM]"] for g_ in
          ["Sepsis", "Meningitis and other CNS infections", "Osteomyelitis", "Septic arthritis", "Pneumonia", "Urinary tract infection", "Bronchiolitis and other lower respiratory infection (numerator); acute bronchiolitis J21 (denominator)", "COVID-19", "Unspecified fever (R50), excluded"]],
 'footnote': "Rates are interpretable only if numerator and denominator use the same code list. The ICD-10 ranges stated in earlier versions (blocks A30–A49, G00–G09, M00–M25, M80–M94, J09–J18, N30–N39, J20–J22) are not consistent with the size of the denominators and have been removed pending confirmation."},
{'caption': "Table S2 RECORD checklist: items addressed in this manuscript",
 'header': ["RECORD / STROBE item", "Addressed?", "Location or comment"], 'widths': [0.4, 0.14, 0.46],
 'rows': [
  ["1.1 Type of data used stated in title or abstract", "Yes", "Title and Abstract (national administrative data)"],
  ["1.2 Geographical location and timeframe", "Yes", "Abstract, Methods (Colombia, 2015–2025)"],
  ["1.3 Whether the study included linkage", "Yes", "Methods: no linkage; aggregated cube"],
  ["2 Background and rationale", "Yes", "Introduction"],
  ["3 Objectives and hypotheses", "Partly", "Introduction: descriptive aim; no pre-specified hypotheses"],
  ["4 Study design", "Yes", "Methods: ecological time series"],
  ["5 Setting, dates of data collection", "Yes", "Methods: SISPRO cube queried November 2026"],
  ["6.1 Population selection, codes and algorithms", "No", "ICD-10 code lists pending author confirmation (Table S1)"],
  ["6.2 Validation of codes or algorithms", "No", "Not performed; stated as limitation"],
  ["6.3 Linkage details", "Not applicable", "No linkage"],
  ["7.1 Codes and algorithms for exposure, outcomes, confounders", "Partly", "CUPS codes given; ICD-10 lists pending (Table S1)"],
  ["8 Data sources and measurement", "Yes", "Methods"],
  ["9 Bias", "Partly", "Discussion: diagnosis after test, billing within packages, unit of count"],
  ["10 Study size", "Yes", "Results; Figure S1"],
  ["11 Quantitative variables", "Yes", "Methods: rates, rate ratio, proportion, APC"],
  ["12 Statistical methods, sensitivity analyses", "Yes", "Methods; Tables 3–4; repository files S1–S10"],
  ["12.1 Data cleaning methods", "Partly", "Methods: age band 18 excluded, sex unknown retained"],
  ["12.2 Linkage methods", "Not applicable", "No linkage"],
  ["13 Participants (numbers at each stage)", "Yes", "Figure S1 (counts, not unique persons)"],
  ["14 Descriptive data", "Yes", "Results, Table 1"],
  ["15 Outcome data", "Yes", "Tables 2–4"],
  ["16 Main results", "Yes", "Results"],
  ["17 Other analyses", "Yes", "Tables 3–4"],
  ["18 Key results", "Yes", "Discussion"],
  ["19 Limitations incl. misclassification", "Yes", "Discussion, Strengths and limitations"],
  ["20 Interpretation", "Yes", "Discussion"],
  ["21 Generalisability", "Yes", "Limitation ten"],
  ["22.1 Access to data and code", "Pending", "Repository and DOI pending author confirmation"],
  ["22 Funding", "Yes", "Declarations: no external funding"]],
 'footnote': "Items marked No or Pending are open and listed in the author checklist."},
]
FIGURES = [
 {'label': 'Figure 1', 'legend': 'Rate of procalcitonin use by diagnosis group (a, logarithmic scale; the shaded band for potentially low value spans the infant-only and main numerators; 2025 shaded as provisional), rate ratio of potentially low-value to high-plausibility diagnoses with approximate 95% CI (b; primary indicator; 2015 omitted because of a single count in high-plausibility diagnoses; 2015–2017 rest on 9–63 counts) and proportion of counts attached to bronchiolitis or other lower respiratory infection (c; secondary indicator, with n counts per year; 2025 provisional), Colombia 2015–2025.', 'path': None, 'ratio': 1071 / 2756 * 0.75, 'w_in': 6.5},
]
FIGURES_SUPP = [{'label': 'Figure S1', 'legend': 'Data flow of individual-cell counts (not unique persons): ' + '; '.join(f"{a} {b:,}".replace(',', ' ') for a, b in S9.iloc[[0, 1, 2, 3, 4, 5]][['step', 'count']].itertuples(index=False)) + '. [Diagram to be drawn from outputs/S9_flow_counts.csv]', 'path': None}]

# =====================================================================================================
# 4. NUMERACION VANCOUVER (parentesis, orden de primera aparicion) y preparacion del manuscrito
#    (logica de build.py y prep.py del proyecto, incorporada aqui)
# =====================================================================================================
def compress(nums):
    nums = sorted(set(nums)); out = []; i = 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1: j += 1
        out.append(str(nums[i]) if j == i else (f"{nums[i]},{nums[j]}" if j == i + 1 else f"{nums[i]}–{nums[j]}")); i = j + 1
    return ','.join(out)

CITE = re.compile(r'\{([a-z0-9_,]+)\}')

def prepare():
    order = []
    def scan(t):
        for m in CITE.finditer(t):
            for k in m.group(1).split(','):
                if k not in R: raise SystemExit('missing ref ' + k)
                if k not in order: order.append(k)
    for _, md in S: scan(md)                      # text first, then tables (as in prep.py)
    for T in TABLES:
        for row in T['rows']:
            for c in row: scan(c)
    num = {k: i + 1 for i, k in enumerate(order)}
    sub = lambda t: CITE.sub(lambda m: '(' + compress([num[k] for k in m.group(1).split(',')]) + ')', t)

    def wc(t):
        t = re.sub(r'\([\d,–]+\)', '', t); t = re.sub(r'^#+.*$', '', t, flags=re.M)
        t = re.sub(r'^\*\*(Figure|Table)[^\n]*', '', t, flags=re.M); return len(t.split())

    blocks = []
    for key, md in S:
        md = sub(md)
        for para in [p for p in md.split('\n\n') if p.strip()]:
            if para.startswith('### '): blocks.append(('h2', para[4:], key))
            elif para.startswith('## '): blocks.append(('h1', para[3:], key))
            elif para.startswith('- '):
                for li in para.split('\n'): blocks.append(('li', li[2:], key))
            else: blocks.append(('p', para, key))
    main = sum(wc(sub(md)) for k, md in S if k in MAIN_KEYS)
    abs_md = sub(dict(S).get('abstract', ''))
    abs_wc = wc(abs_md.split('**Keywords**')[0])
    tables = [{**T, 'rows': [[sub(c) for c in r] for r in T['rows']]} for T in TABLES]
    refs = [R[k] for k in order]
    # verificacion de orden: las citas numericas deben aparecer en orden ascendente de primera aparicion
    seen = 0; bad = 0
    for _, md in S:
        for m in re.finditer(r'\((\d{1,2}(?:[,–]\d{1,2})*)\)', sub(md)):
            for part in m.group(1).split(','):
                a = int(part.split('–')[0])
                if a > seen + 1: bad += 1
                seen = max(seen, int(part.split('–')[-1]))
    if bad or len(order) != len(R):
        raise SystemExit(f'citation order problems: {bad}; refs used {len(order)} of {len(R)}')
    return dict(blocks=blocks, refs=refs, tables=tables, main=main, abs_wc=abs_wc, order=order)

# =====================================================================================================
# 5. FIGURA 1 (regenerada con matplotlib a partir de los datos embebidos)
# =====================================================================================================
def make_figure(path):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    r = S1.reset_index(); s4all = S4.copy(); s3 = S3.reset_index()
    fig, ax = plt.subplots(1, 3, figsize=(10.6, 3.4), gridspec_kw={'wspace': 0.42})
    yrs = r.year.values
    ax[0].plot(t2.index, t2['High'], marker='o', ms=3, color='#1b6ca8', label='High plausibility')
    ax[0].plot(t2.index, t2['Intermediate'], marker='o', ms=3, color='#e08a00', label='Intermediate')
    lo_ = r.rate_lower_bound_lt1_per1000.replace(0, np.nan)
    ax[0].fill_between(yrs, lo_, r.rate_main_per1000, color='#c0392b', alpha=0.25, lw=0)
    ax[0].plot(yrs, r.rate_main_per1000, color='#c0392b', marker='o', ms=3, label='Potentially low value\n(band: <1 y numerator to main)')
    ax[0].set_yscale('log'); ax[0].set_xlabel('Year'); ax[0].set_ylabel('Counts with PCT per 1000\nindividuals seen'); ax[0].set_title('Rate of use', loc='left', fontsize=9)
    ax[0].axvspan(2024.5, 2025.5, color='grey', alpha=0.12); ax[0].set_ylim(0.01, 400)
    ax[0].legend(fontsize=5.5, frameon=False, loc='upper left', ncol=1)
    q = s4all[s4all.period.isin([str(t) for t in range(2016, 2025)])]
    for nd, c, lab in [('main J20-J22', '#c0392b', 'main numerator'), ('lower bound <1 year', '#7b241c', 'lower bound (<1 y)')]:
        z = q[q.numerator_def == nd]; z = z[z.rate_ratio > 0]
        ax[1].plot(z.period.astype(int), z.rate_ratio, marker='o', ms=3, color=c, label=lab)
        ax[1].fill_between(z.period.astype(int), z.ci_lo_approx, z.ci_hi_approx, color=c, alpha=0.12, lw=0)
    ax[1].set_yscale('log'); ax[1].set_xlabel('Year (2015 omitted)'); ax[1].set_ylabel('Rate ratio, potentially low value /\nhigh plausibility'); ax[1].set_title('Primary indicator', loc='left', fontsize=9)
    ax[1].legend(fontsize=6, frameon=False, loc='lower right')
    sh = s3.set_index('year').share_percent; nn = s3.set_index('year').n_total_classified_plus_covid
    ax[2].bar(sh.index, sh.values, color=['#c0392b' if t < 2025 else '#e6b0aa' for t in sh.index], width=0.7)
    for t in sh.index: ax[2].text(t, sh[t] + 1, f'n={int(nn[t])}', ha='center', fontsize=4.6, rotation=90)
    ax[2].set_xlabel('Year'); ax[2].set_ylabel('% of counts with PCT'); ax[2].set_title('Share (secondary; 2025 provisional)', loc='left', fontsize=9); ax[2].set_ylim(0, 60)
    for a_, l in zip(ax, 'abc'):
        a_.spines[['top', 'right']].set_visible(False); a_.text(-0.2, 1.05, l, transform=a_.transAxes, fontweight='bold', fontsize=10); a_.set_xticks(range(2015, 2026, 2))
    fig.savefig(path, dpi=300, bbox_inches='tight'); plt.close(fig)

# =====================================================================================================
# 6. GENERACION DEL DOCX (python-docx; equivalente a ms/en/render.js: A4, Times New Roman 12 pt,
#    doble espacio, numeracion de lineas continua, tablas en seccion horizontal, figura al final)
# =====================================================================================================
def build_docx(out_path):
    import tempfile
    from docx import Document
    from docx.shared import Pt, Inches, Twips, RGBColor, Emu
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
    from docx.enum.section import WD_ORIENT, WD_SECTION
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement

    P_ = prepare(); FONT = 'Times New Roman'
    doc = Document()
    for sname in ('Normal', 'Heading 1', 'Heading 2'):
        st = doc.styles[sname]; st.font.name = FONT; st.font.color.rgb = RGBColor(0, 0, 0)
        rpr = st.element.get_or_add_rPr(); rf = rpr.find(qn('w:rFonts'))
        if rf is None: rf = OxmlElement('w:rFonts'); rpr.append(rf)
        for a in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'): rf.set(qn(a), FONT)
        for a in ('w:asciiTheme', 'w:hAnsiTheme', 'w:eastAsiaTheme', 'w:cstheme'):
            if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
    doc.styles['Normal'].font.size = Pt(12)
    h1s, h2s = doc.styles['Heading 1'], doc.styles['Heading 2']
    h1s.font.size = Pt(14); h1s.font.bold = True; h2s.font.size = Pt(12); h2s.font.bold = True; h2s.font.italic = True

    def add_runs(par, text, size=12, bold=None, italics=None):
        pos = 0
        for m in re.finditer(r'(\*\*[^*]+\*\*|\*[^*]+\*)', text):
            if m.start() > pos: _run(par, text[pos:m.start()], size, bold, italics)
            t = m.group(0)
            if t.startswith('**'): _run(par, t[2:-2], size, True, italics)
            else: _run(par, t[1:-1], size, bold, True)
            pos = m.end()
        if pos < len(text): _run(par, text[pos:], size, bold, italics)
    def _run(par, t, size, bold, italics):
        r = par.add_run(t); r.font.name = FONT; r.font.size = Pt(size)
        r._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'), FONT)
        if bold: r.bold = True
        if italics: r.italic = True
    def fmt(par, line=2.0, after=6, before=0, keep=False, left=None, hanging=None, align=None):
        pf = par.paragraph_format; pf.line_spacing = line; pf.space_after = Pt(after); pf.space_before = Pt(before)
        if keep: pf.keep_with_next = True
        if left is not None: pf.left_indent = Twips(left)
        if hanging is not None: pf.first_line_indent = Twips(-hanging)
        if align is not None: par.alignment = align
    def P(text, line=2.0, after=6, size=12, **kw):
        par = doc.add_paragraph(); add_runs(par, text, size); fmt(par, line, after, **kw); return par
    def pagebreak():
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    def H(text, level):
        par = doc.add_paragraph(style='Heading 1' if level == 1 else 'Heading 2')
        r = par.add_run(text); r.font.name = FONT; r.bold = True; r.font.size = Pt(14 if level == 1 else 12)
        if level == 2: r.italic = True
        r._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'), FONT)
        fmt(par, 2.0, 6 if level == 1 else 4, 12 if level == 1 else 10, True)

    sec = doc.sections[0]
    sec.page_width, sec.page_height = Twips(11906), Twips(16838)
    for a in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'): setattr(sec, a, Twips(1440))
    # title page
    par = doc.add_paragraph(); _run(par, TITLE, 16, True, None); fmt(par, 1.5, 12)
    for line in TITLEPAGE['lines']: P(line, 1.5, 4)
    P(f"Word count (main text): {P_['main']}. Abstract: {P_['abs_wc']} words." + (' ' + TITLEPAGE['counts'] if TITLEPAGE.get('counts') else ''), 1.5)
    pagebreak()
    for kind, x, key in P_['blocks']:
        if kind == 'h1':
            if key in ('intro', 'introduction', 'refs'): pagebreak()
            H(x, 1)
        elif kind == 'h2': H(x, 2)
        elif kind == 'li':
            par = doc.add_paragraph(style='List Bullet'); add_runs(par, x); fmt(par, 2.0, 0)
        else: P(x)
    pagebreak(); H('References', 1)
    for i, rtxt in enumerate(P_['refs']):
        par = doc.add_paragraph(); add_runs(par, f'{i + 1}. {rtxt}'); fmt(par, 1.5, 3, left=480, hanging=480)

    # tables: landscape section
    s2 = doc.add_section(WD_SECTION.NEW_PAGE); s2.orientation = WD_ORIENT.LANDSCAPE
    s2.page_width, s2.page_height = Twips(16838), Twips(11906)
    def set_border(cell, **edges):
        tcPr = cell._tc.get_or_add_tcPr(); b = OxmlElement('w:tcBorders')
        for e in ('top', 'left', 'bottom', 'right'):
            el = OxmlElement(f'w:{e}')
            if edges.get(e): el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), '4'); el.set(qn('w:color'), '000000')
            else: el.set(qn('w:val'), 'nil')
            b.append(el)
        tcPr.append(b)
    TOTAL = 13680
    for ti, T in enumerate(P_['tables']):
        if ti: pagebreak()
        par = doc.add_paragraph(); add_runs(par, T['caption'], 10, True); fmt(par, 1.0, 6, keep=True)
        ncol = len(T['header']); widths = [round(w * TOTAL) for w in T['widths']]
        tbl = doc.add_table(rows=1 + len(T['rows']), cols=ncol); tbl.autofit = False; tbl.alignment = WD_TABLE_ALIGNMENT.LEFT
        for gc, wd in zip(tbl._tbl.tblGrid.findall(qn('w:gridCol')), widths): gc.set(qn('w:w'), str(wd))
        tblPr = tbl._tbl.tblPr
        tw = tblPr.find(qn('w:tblW'))
        if tw is None: tw = OxmlElement('w:tblW'); tblPr.append(tw)
        tw.set(qn('w:w'), str(TOTAL)); tw.set(qn('w:type'), 'dxa')
        lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
        for ri in range(len(T['rows']) + 1):
            row = tbl.rows[ri]; cells = T['header'] if ri == 0 else T['rows'][ri - 1]
            if ri == 0:
                trPr = row._tr.get_or_add_trPr(); th = OxmlElement('w:tblHeader'); trPr.append(th)
            for ci_, txt in enumerate(cells):
                c = row.cells[ci_]; c.width = Twips(widths[ci_])
                tcPr = c._tc.get_or_add_tcPr(); mar = OxmlElement('w:tcMar')
                for e, v in (('top', 40), ('left', 80), ('bottom', 40), ('right', 80)):
                    el = OxmlElement(f'w:{e}'); el.set(qn('w:w'), str(v)); el.set(qn('w:type'), 'dxa'); mar.append(el)
                set_border(c, top=(ri == 0), bottom=(ri == 0 or ri == len(T['rows'])))   # tcBorders antes de tcMar (orden del esquema)
                tcPr.append(mar)
                cp = c.paragraphs[0]; add_runs(cp, txt, 9, bold=(ri == 0)); fmt(cp, 1.0, 0)
                mk = cp._p.get_or_add_pPr().get_or_add_rPr() if hasattr(cp._p.get_or_add_pPr(), 'get_or_add_rPr') else None
                if mk is None:
                    mk = OxmlElement('w:rPr'); cp._p.get_or_add_pPr().append(mk)
                sz_ = OxmlElement('w:sz'); sz_.set(qn('w:val'), '18'); mk.append(sz_)
        if T.get('footnote'):
            par = doc.add_paragraph(); add_runs(par, T['footnote'], 9); fmt(par, 1.0, 6, before=2)

    # figure legends + figure: portrait section
    s3 = doc.add_section(WD_SECTION.NEW_PAGE); s3.orientation = WD_ORIENT.PORTRAIT
    s3.page_width, s3.page_height = Twips(11906), Twips(16838)
    H('Figure legends', 1)
    for f_ in FIGURES: P(f"**{f_['label']}** {f_['legend']}")
    with tempfile.TemporaryDirectory() as td:
        for f_ in FIGURES:
            pagebreak(); png = os.path.join(td, 'figure1.png'); make_figure(png)
            w = f_.get('w_in', 6.3); h = w * f_['ratio']
            doc.add_paragraph().add_run().add_picture(png, width=Emu(round(w * 96) * 9525), height=Emu(round(h * 96) * 9525))
            P(f"**{f_['label']}**", 1.15)
    # margins, line numbers (first section), footers with page number
    for i, s in enumerate(doc.sections):
        for a in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'): setattr(s, a, Twips(1440))
        if i == 0:
            ln = OxmlElement('w:lnNumType'); ln.set(qn('w:countBy'), '1'); ln.set(qn('w:restart'), 'continuous'); s._sectPr.find(qn('w:pgMar')).addnext(ln)
        s.footer.is_linked_to_previous = False
        fp = s.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = fp.add_run(); r.font.size = Pt(10); r.font.name = FONT
        for typ, txt in (('begin', None), (None, ' PAGE '), ('end', None)):
            if typ: e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), typ)
            else: e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = txt
            r._r.append(e)
    # como render.js (docx-js): w:line sin w:lineRule (el valor por defecto de la especificacion es 'auto')
    for body_part in [doc.element.body] + [s_.footer._element for s_ in doc.sections]:
        for sp in body_part.iter(qn('w:spacing')):
            if sp.get(qn('w:lineRule')) == 'auto': del sp.attrib[qn('w:lineRule')]
    doc.core_properties.title = TITLE; doc.core_properties.author = ''
    doc.save(out_path)
    return P_

if __name__ == '__main__':
    ap = argparse.ArgumentParser(description='Reproduce MS3 v5 (.docx) from data embedded in this file.')
    ap.add_argument('--out', default='MS3_v5_autonomo.docx', help='output .docx path')
    a = ap.parse_args()
    P_ = build_docx(a.out)
    print(f"OK {a.out}: {len(P_['refs'])} references, main text {P_['main']} words, abstract {P_['abs_wc']} words")
