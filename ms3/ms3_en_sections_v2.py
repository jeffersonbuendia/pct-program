TITLES = [
"Procalcitonin testing in Colombian children, 2015–2025: rapid growth driven by bronchiolitis, rare use in serious bacterial infections",
"One in three procalcitonin tests in Colombian children is ordered for bronchiolitis: a nationwide analysis of administrative data, 2015–2025",
"Where does procalcitonin go? Appropriateness of procalcitonin use in children in a middle-income country, 2015–2025",
"Low-value procalcitonin testing in children: nationwide trends and appropriateness indicators from Colombian administrative data",
]
TITLES.append("Potentially low-value procalcitonin testing in children: nationwide trends and appropriateness indicators from Colombian administrative data")
TITLE = TITLES[4]
MAIN_KEYS = ['intro', 'methods', 'results', 'discussion']

S = [
('abstract', """## Abstract

**Background** Procalcitonin (PCT) is increasingly used in children, but the appropriateness of the diagnoses associated with its use has not been described, and no indicators of potentially low-value use have been proposed, particularly in middle-income countries. We described PCT use in Colombian children between 2015 and 2025 by the appropriateness of the associated diagnosis and proposed two indicators.

**Methods** Ecological time-series study using aggregated national administrative data (RIPS). We counted individuals aged 0–17 years with PCT by diagnostic group and year, excluding unspecified fever (R50). Diagnoses were classified as high appropriateness (sepsis, meningitis, osteomyelitis, septic arthritis), intermediate (pneumonia, urinary tract infection) or potentially low value (bronchiolitis and lower respiratory infection). Rates per 1000 individuals seen with the same diagnosis and the annual percentage change (APC) were estimated with negative binomial regression.

**Results** Overall, 13 156 individuals had PCT, 53.2% of them in 2025. Bronchiolitis accounted for 33.5% of the total and 53.4% in infants younger than 1 year, and its share rose from 22.7% in 2019 to 34.1% in 2024. Between 2015 and 2024, the APC was 42.6% (95% CI 29.6–56.9) for high-appropriateness diagnoses, 70.1% (55.7–85.9) for intermediate diagnoses and 73.0% (55.7–92.2) for bronchiolitis. In 2024, the rate in bronchiolitis (4.4 per 1000) exceeded that in pneumonia and urinary tract infection (2.4), whereas the rate in high-appropriateness diagnoses was 26.3.

**Conclusions** PCT use in children is growing rapidly in Colombia, and one-third is associated with bronchiolitis or lower respiratory infection, diagnoses for which guidelines do not recommend routine testing. Because the diagnosis may be recorded after the test, this use is potentially, not definitely, low value. The proportion of potentially low-value use and its rate ratio relative to high-appropriateness diagnoses are practical indicators for monitoring appropriateness.

**Keywords** procalcitonin; child; low-value care; bronchiolitis; Colombia"""),

('intro', """## Introduction

Procalcitonin (PCT) rises in systemic bacterial infection and much less in viral infection. In adults with acute respiratory infections, PCT-guided initiation and discontinuation of antibiotics reduced antibiotic exposure and 30-day mortality {schuetz}. In paediatrics, its best-established role is risk stratification for invasive bacterial infection in febrile infants younger than 90 days, where it is incorporated in current guidance {normanbruce,pantell}. Evidence in other paediatric syndromes is more limited and consists mostly of diagnostic accuracy studies. A very low PCT concentration identified children hospitalised with pneumonia at low risk of typical bacterial infection {stockmann}, and PCT has been evaluated to distinguish pyelonephritis from cystitis in children with urinary tract infection {shaikh}. In both settings PCT is an adjunct to clinical assessment, not a replacement for it.

Guidelines define where serious bacterial infection must be sought or treated promptly: sepsis {weiss}, bacterial meningitis {vandebeek}, community-acquired pneumonia {bradley,harris} and urinary tract infection {aaputi}. The place of PCT within these guidelines differs by condition and is rarely mandatory, so these diagnoses are better described as settings where a test may plausibly add information than as indications for routine testing. Bronchiolitis is the contrast. It is a viral illness for which the American Academy of Pediatrics guideline advises against routine laboratory studies {ralston}, a position reflected in the widespread agreement on avoiding unnecessary diagnostic tests among 32 guidelines in a systematic review {kirolos}. The 2025 Australasian update addresses biomarkers in relation to unexpected deterioration or admission to intensive care {borland}. PCT may have a role in selected severe cases: in infants with severe bronchiolitis admitted to intensive care, in whom invasive bacterial infection was frequent, PCT discriminated infected from non-infected infants better than C-reactive protein {alejandre}. This evidence concerns a high-risk subgroup, not the general population of children with bronchiolitis.

Testing that is unlikely to change management is a form of low-value care, that is, a service that provides little or no benefit in a given clinical scenario and may cause harm or waste. In paediatrics the concept has been developed through the Choosing Wisely campaign, whose recommendations for hospital and emergency care target tests and treatments in respiratory illness among other areas {quinonez,tchou,mullan}. It has been made measurable with claims-based indicators that pair a service with a diagnosis in which guidelines do not support it {schwartz14,chua16}. These indicators were developed in the United States, and they show that the estimated frequency of low-value use depends on whether the specification is broad or narrow {chua16,chua20}. Such indicators have been built for commonly overused services, not for PCT.

PCT use in children has been described almost exclusively in the United States. In children's hospitals, PCT testing in hospitalised children increased faster than C-reactive protein testing and varied widely between centres {cotter}. In emergency departments, PCT use rose from 0.2% of visits in 2016 to 1.8% in 2020 {dorney}, and in bronchiolitis it increased 14-fold between 2016 and 2022 without an association with lower antibiotic prescribing {bakkum}. These studies show that use is growing, but none classified the diagnoses associated with testing by their appropriateness, and none proposed indicators of potentially low-value use. To our knowledge, nothing is known about this question in middle-income countries, where access, costs and national guidance on paediatric indications may differ from those of high-income countries.

In Colombia, the Individual Health Service Records (RIPS) capture procedures billed across the entire health system and have been used to describe health care use for paediatric respiratory diseases {buendia_ira}. We aimed to describe national trends in PCT use among children between 2015 and 2025 by the appropriateness of the associated diagnosis, using a classification informed by guidelines and the literature, and to propose two indicators of potentially low-value use that can be calculated from routinely collected data."""),

('methods', """## Methods

### Design and data source

We conducted an ecological time-series study using aggregated RIPS data obtained from the cube of the Integrated Social Protection Information System (SISPRO) {sispro}. The report follows the RECORD statement for studies using routinely collected data {record}. The data are public and aggregated, with no individual information, and therefore did not require ethics committee approval [confirm with the institutional committee]. The cube provides the number of individuals and of encounters per cell (setting, age, sex, procedure, chapter, block and ICD-10 diagnosis code, and year). Individuals cannot be followed across cells, and a PCT test cannot be linked to its result or to antibiotic use.

### Population and appropriateness classification

We included individuals aged 0–17 years with at least one PCT procedure (CUPS codes 906841, automated, and 906847, manual) between 2015 and 2025. We excluded records with a diagnosis of unspecified fever (R50): this non-specific code is assigned to fevers of any cause and age, often as a provisional diagnosis, and does not identify febrile infants without a source, in whom PCT is indicated.

The remaining diagnoses were classified into three levels of appropriateness. High appropriateness: sepsis (A30–A49), meningitis and other central nervous system infections (G00–G09), osteomyelitis (M80–M94) and septic arthritis (M00–M25), in which PCT supports the diagnosis or monitoring of a serious bacterial infection. Intermediate appropriateness: pneumonia (J09–J18) and urinary tract infection (N30–N39), in which it may inform decisions in selected cases. Low value: bronchiolitis and acute lower respiratory infection (J20–J22), viral infections in which guidelines advise against routine tests {ralston,kirolos}. COVID-19 (U07) was described separately. This classification is a pragmatic judgement by the authors, informed by clinical practice guidelines and the diagnostic literature cited in the Introduction; it has not been validated against clinical records, and it labels diagnoses, not individual test requests.

### Outcomes and indicators

The main outcome was the annual number of individuals with PCT by appropriateness level. The denominator was the number of individuals seen with the same diagnostic group in RIPS, from a parallel query with the same structure. For bronchiolitis we used individuals seen with acute bronchiolitis (J21) between 2015 and 2024, from a RIPS query by year and age; because the numerator includes J20–J22, this rate partly overestimates use. We defined two appropriateness indicators: the proportion of individuals with PCT whose diagnosis was low value, and the ratio of the rate of use in low-value diagnoses to that in high-appropriateness diagnoses. As an indicator of test repetition, we calculated the ratio of encounters to individuals with PCT.

### Statistical analysis

Counts were described by year, group, age (younger than 1 year vs 1–17 years), sex and setting. The APC in the rate between 2015 and 2024 was estimated as (exp(β) − 1) × 100 from negative binomial (NB2) regression fitted by maximum likelihood, with calendar year as the covariate and the logarithm of the denominator as an offset, for each appropriateness level (counts and denominators summed across its groups) and each group. The slope for low-value use was compared with that for high-appropriateness diagnoses with a level × year interaction term in a single model. We excluded 2025 from the APC because that year's increase coincided with an increase in denominators suggesting a change in reporting. To assess the effect of the COVID-19 pandemic, we fitted a segmented negative binomial regression for 2015–2024 with a change in level and slope from 2020, pooling the six groups with RIPS denominators and including group fixed effects {bernal}. Analyses were performed in Python 3 (pandas and statsmodels)."""),

('results', """## Results

### General characteristics

Between 2015 and 2025, 13 156 individuals aged 0–17 years had PCT recorded, excluding unspecified fever. Overall, 99.9% of records corresponded to the procedures setting and 99.1% to the automated assay; 53.1% were male and 41.0% (5394) were younger than 1 year. The annual number rose from 9 in 2015 to 229 in 2019, 2018 in 2024 and 6998 in 2025; the last year accounted for 53.2% of the period.

Pneumonia and bronchiolitis accounted for 73.3% of individuals with PCT (table 1). In infants younger than 1 year, bronchiolitis was the most frequent associated diagnosis (53.4%), followed by pneumonia (25.8%) and urinary tract infection (12.2%). High-appropriateness diagnoses accounted for 10.6% of the total. Each individual had on average between 1.42 (bronchiolitis) and 2.11 (septic arthritis) encounters with PCT.

### Low-value use

The proportion of individuals with PCT associated with bronchiolitis rose from 22.7% in 2019 to 29.4% in 2022, 34.1% in 2024 and 36.0% in 2025 (figure 1). The rate of use in bronchiolitis rose from 0.01 per 1000 individuals seen in 2015 to 0.22 in 2019 and 4.37 in 2024, an APC of 73.0% (95% CI 55.7–92.2). In every year, the rate in bronchiolitis was equal to or higher than that in pneumonia and urinary tract infection (table 2). The ratio of the rate in bronchiolitis to that in high-appropriateness diagnoses almost tripled, from 0.06 in 2019 to 0.17 in 2024. Annual growth in bronchiolitis was 1.21 times that in high-appropriateness diagnoses (95% CI 1.05–1.40).

### Trends by appropriateness level

Between 2015 and 2024, the APC was 42.6% (95% CI 29.6–56.9) for high-appropriateness diagnoses and 70.1% (55.7–85.9) for intermediate diagnoses. By group, it was 92.7% for urinary tract infection (74.7–112.6), 82.2% for septic arthritis (54.1–115.4), 71.0% for pneumonia (59.2–83.6), 59.0% for osteomyelitis (34.7–87.7), 43.7% for meningitis (29.6–59.3) and 27.9% for sepsis (16.4–40.7). In segmented regression of the groups with RIPS denominators, the rate increased by 67% per year (rate ratio 1.67, 95% CI 1.37–2.04), with no change in level (0.63, 0.32–1.24) or slope (1.05, 0.83–1.34) from 2020. In 2025, the highest rates were in sepsis (100.8 per 1000) and meningitis (66.3); overall, fewer than 1 in 20 children with a high-appropriateness diagnosis had PCT (47.8 per 1000)."""),

('discussion', """## Discussion

In this nationwide analysis of administrative data, PCT use in Colombian children grew from 9 individuals in 2015 to 6998 in 2025, and one in three individuals tested had a diagnosis of bronchiolitis or lower respiratory infection. In infants younger than 1 year this proportion exceeded half. Throughout the period the rate of use in bronchiolitis was equal to or higher than that in pneumonia and urinary tract infection, and it grew faster than in the diagnoses with the clearest indications. At the same time, in 2025 fewer than 1 in 20 children with sepsis, meningitis, osteomyelitis or septic arthritis had a PCT test recorded. The expansion of the test has not been concentrated where its support is strongest.

The growth was steady until 2021 and then stepped up in 2022 in all appropriateness levels at once, including high-appropriateness diagnoses. Segmented regression found no change in level or slope at 2020, so the pandemic itself does not explain it. A simultaneous rise across unrelated diagnoses points to a cause that acts on the test rather than on any one disease. We offer three hypotheses, none of which we tested. First, wider availability of automated PCT assays in laboratories and hospitals after the pandemic. Second, a change in how procedures are billed or coded in RIPS, for example through contracting or tariff changes. Third, a change in clinician habits, as PCT was incorporated into febrile infant guidance {pantell} and general awareness of biomarkers increased. These explanations are not mutually exclusive and cannot be separated with aggregated data. The 2025 figure, which accounts for more than half of all individuals in the series, coincided with an increase in denominators in almost all groups. It may partly reflect better capture or reporting in RIPS, which is why we excluded it from the trend estimates and why its absolute level should be read with caution.

The bronchiolitis finding needs careful interpretation. RIPS records the diagnosis assigned at the encounter, which is often completed after the test was requested. A young febrile infant may have PCT measured to exclude invasive bacterial infection and receive a final diagnosis of bronchiolitis once a viral cause is evident. In that case the test was a reasonable request whose recorded diagnosis made it look inappropriate. Some PCT use may also correspond to severe bronchiolitis with suspected bacterial coinfection, where PCT has shown discrimination for bacterial infection {alejandre}. For these reasons we describe the use as potentially low value, and the indicators measure the share of testing attached to diagnoses for which guidelines do not recommend routine tests {ralston,kirolos}, not the share of tests that were unjustified. Two observations argue against explaining the whole pattern by this mechanism. The share of bronchiolitis rose from 22.7% in 2019 to 34.1% in 2024, which is difficult to reconcile with a stable group of febrile infants, and bronchiolitis was the most frequent diagnosis in infants younger than 1 year. Even so, we cannot estimate what fraction is truly unnecessary.

Our results are consistent in direction with US studies. PCT use in children's hospitals increased faster than C-reactive protein, with wide variation between hospitals {cotter}. In emergency departments, PCT testing rose ninefold between 2016 and 2020, and bronchiolitis was among the conditions with the highest testing relative to blood counts {dorney}. In a study restricted to bronchiolitis, testing increased 14-fold in six years, without an association between hospital-level PCT use and antibiotic prescribing {bakkum}. Colombian growth is steeper in relative terms, which is expected when starting from near zero in 2015, and our denominators are individuals seen in all settings, so absolute levels are not comparable with those studies. What differs is the question: previous work described volume and variation, whereas we classified the diagnoses attached to the test. The pattern of growth outside the best-supported indications is nevertheless similar in a high-income health system with a different payment model, which suggests that it is not specific to Colombia.

The low coverage in serious bacterial infections also needs qualification. Guidelines for sepsis, meningitis and pneumonia {weiss,vandebeek,bradley} do not make PCT mandatory, so a low proportion tested is not in itself under-use, and other markers such as C-reactive protein may be used instead. Costs, availability outside large urban centres and the fact that laboratories may report PCT under other billing codes could also contribute. We cannot distinguish these explanations, and RIPS does not capture tests performed in settings that do not bill individual procedures. The result does indicate that the tests are not being concentrated in the patients in whom a rapid biomarker is most plausibly useful.

The two indicators are the proportion of individuals with PCT whose diagnosis is potentially low value and the ratio of the rate of use in low-value diagnoses to that in high-appropriateness diagnoses. Both can be calculated from the RIPS cube without individual-level data, using the structure we describe, and both can be tracked after a guideline, a tariff change or a stewardship intervention. This follows the logic of claims-based low-value care measures, which link a service to a diagnosis in which guidelines do not support it {schwartz14,chua16}. As with those measures, the estimate depends on specification {chua16,chua20}, and our indicators lean towards sensitivity: they capture most potentially low-value use at the cost of including some justified tests. We recommend that they be used for monitoring and for targeting audit, for example by reviewing records of infants with bronchiolitis and PCT in a sample of hospitals, and not for judging individual clinicians or institutions.

### Strengths and limitations

To our knowledge, this is the first nationwide study of PCT use in children in a Latin American country and the first to classify it by the appropriateness of the associated diagnosis. RIPS covers the entire health system and allows trends to be described over 11 years. The limitations are those of aggregated data and of the classification itself. First, an individual may appear in several cells, so totals may count the same person more than once. Second, the diagnosis is the one recorded at the encounter, often assigned after the test, and not necessarily the one that prompted the request; the denominator is therefore conditioned by the result of the work-up, and low value means potentially low value. Third, the classification of appropriateness is a pragmatic judgement informed by guidelines and the literature, which do not validate it; it was not tested against clinical records or against alternative groupings, and for osteomyelitis and septic arthritis it rests on clinical reasoning more than on guideline text. Fourth, we cannot link PCT to its result, to antibiotic use or to outcomes, so we cannot say whether any test changed management. Fifth, the bronchiolitis rate uses a broader numerator than denominator (J20–J22 vs J21), which overestimates it, and lacks 2025 data. Sixth, by excluding unspecified fever (3246 individuals) we did not assess use in febrile infants, where the best-supported indication lies, and the share of low-value use should be read as a share of classified tests only. Seventh, RIPS under-reporting varies across regions and years, and the 2025 increase may be an artefact of reporting. Eighth, the findings come from one country and one payment system and may not transfer to other middle-income settings.

## Conclusions

PCT use in children is growing rapidly in Colombia, and one-third of it, more than half in infants younger than 1 year, is associated with bronchiolitis or lower respiratory infection, diagnoses for which guidelines do not recommend routine testing. At the same time, the test remains infrequent in serious bacterial infections. The proportion of potentially low-value use and its rate ratio relative to high-appropriateness diagnoses can be monitored from routine data. National recommendations on paediatric indications for PCT, and studies that link tests to clinical records, are needed to establish how much of this use is truly unnecessary."""),

('declarations', """## Declarations

**Author contributions** JAB conceived the study, obtained and analysed the data and wrote the manuscript.

**Funding** None. [Confirm]

**Conflicts of interest** [To be completed by the author.]

**Data availability** The data are publicly available from the SISPRO cube; derived tables and code are available from the author on request.

**Use of artificial intelligence** Large language model tools were used to assist with data analysis code, translation and language editing. The author reviewed and verified all analyses and text and takes full responsibility for the content."""),
]

TITLEPAGE = {'lines': [
 "Jefferson Antonio Buendía Rodríguez, MD, MSc, PhD",
 "Faculty of Medicine, Universidad de Antioquia, Medellín, Colombia",
 "Correspondence: Jefferson Antonio Buendía Rodríguez, Faculty of Medicine, Universidad de Antioquia, Medellín, Colombia; [email]",
 "ORCID: [ORCID]",
 "Running title: Procalcitonin use in Colombian children",
], 'counts': "Tables: 2. Figures: 1."}

TABLES = [
{'caption': "Table 1 Individuals with procalcitonin by diagnostic group and appropriateness level, Colombia 2015–2025",
 'header': ["Diagnostic group", "Appropriateness", "Individuals with PCT", "% of total", "Aged <1 year", "Encounters per individual"],
 'widths': [0.32, 0.16, 0.14, 0.12, 0.12, 0.14],
 'rows': [
 ["Pneumonia (J09–J18)", "Intermediate", "5233", "39.8", "1394", "1.59"],
 ["Bronchiolitis and lower ARI (J20–J22)", "Low value", "4406", "33.5", "2880", "1.42"],
 ["Urinary tract infection (N30–N39)", "Intermediate", "1697", "12.9", "656", "1.48"],
 ["Sepsis (A30–A49)", "High", "611", "4.6", "169", "1.74"],
 ["COVID-19 (U07)", "Described separately", "431", "3.3", "164", "1.54"],
 ["Meningitis and other CNS infections (G00–G09)", "High", "387", "2.9", "120", "2.05"],
 ["Osteomyelitis (M80–M94)", "High", "238", "1.8", "9", "1.80"],
 ["Septic arthritis (M00–M25)", "High", "153", "1.2", "2", "2.11"],
 ["**Total**", "", "**13 156**", "**100**", "**5394**", ""],
 ],
 'footnote': "ARI, acute respiratory infection; CNS, central nervous system; PCT, procalcitonin. 3246 individuals with unspecified fever (R50) were excluded."},
{'caption': "Table 2 Individuals with procalcitonin per 1000 individuals seen, by appropriateness level",
 'header': ["Year", "High appropriateness", "Intermediate", "Low value (bronchiolitis)", "Ratio low value/high"],
 'widths': [0.12, 0.22, 0.2, 0.24, 0.22],
 'rows': [
 ["2015", "0.14", "0.01", "0.01", "0.08"],
 ["2016", "1.46", "0.08", "0.15", "0.10"],
 ["2017", "3.84", "0.06", "0.07", "0.02"],
 ["2018", "6.05", "0.12", "0.22", "0.04"],
 ["2019", "3.81", "0.20", "0.21", "0.06"],
 ["2020", "4.90", "0.27", "0.34", "0.07"],
 ["2021", "5.48", "0.26", "0.44", "0.08"],
 ["2022", "14.91", "1.53", "2.45", "0.16"],
 ["2023", "21.80", "2.23", "3.83", "0.18"],
 ["2024", "26.29", "2.41", "4.37", "0.17"],
 ["2025", "47.82", "5.89", "—", "—"],
 ],
 'footnote': "High appropriateness: sepsis, meningitis and other CNS infections, osteomyelitis and septic arthritis. Intermediate: pneumonia and urinary tract infection. Low value: numerator J20–J22 and denominator J21, no 2025 data."},
]

FIGURES = [
 {'label': 'Figure 1', 'legend': 'Rate of procalcitonin use by appropriateness level (a, logarithmic scale) and proportion of individuals with procalcitonin whose diagnosis was bronchiolitis or lower respiratory infection (b), Colombia 2015–2025.', 'path': '/home/claude/results/rips_fig1_appropriateness_en.png', 'ratio': 1225 / 2512, 'w_in': 6.3},
]
