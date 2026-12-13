# Response to review R1 — Manuscript 3 (v3)

Files: `ms3_en_sections_v3.py`, `refs_ms3_en_v3.py`; new analyses `code/ms3_sensitivity.py` (reads the embedded data of `ms/code/ms3_rips_pct_analysis.py` without running or modifying it) with outputs `outputs/S1…S10*.csv` and `figure1_v3.png`. Every figure in v3 is read from those CSVs at build time. Locations refer to v3 sections. "Open" = needs the author (see `W2_decisiones_autor.md`).

## Editor

**E1. Data contradict the central message (concentration in serious infections; "one third" = volume, not propensity).** Agreed. Removed "has not been concentrated where its support is strongest" and "tests are not being concentrated…". Rate ratio (potentially low value / high plausibility) is now the primary indicator (2024: 0.17, about 6-fold higher per child seen in high-plausibility diagnoses; 0.10 with infant-only numerator), narrowing from 0.05 (2015–2021) to 0.17 (2022–2024). The one-third is framed as volume. Title, Abstract, Conclusions rewritten. Location: Title; Abstract; Results "Rate of testing"; Discussion p1; Conclusions. Output S1, S4.

**E2. Numerator "bronchiolitis" is not bronchiolitis.** Done. Rate reported as a range by numerator definition (2024: 2.5–4.4 per 1000), the 34.6% aged 1–17 stated, claim "exceeded pneumonia and UTI" deleted. Methods corrected: J21 denominator is annual total 0–17, not by age. Group renamed "bronchiolitis and other lower respiratory infection". Location: Methods "Outcomes"; Results; Discussion p3; Table 2. Output S1.

**E3. ICD-10 codes do not match denominator sizes.** Not resolvable from the script (it contains group labels only, no code lists). All code ranges removed from text, Table 1 and Table headers; Methods carries `[AUTHOR TO CONFIRM: exact ICD-10 codes used in numerator and denominator]`; Table S1 is a template with those fields. Open (urgent). Location: Methods; Table S1; Limitations (2nd).

**E4. Time series cannot support the model/inference.** Done: log-linear APC presented as coarse summary; APC 2017–2024, excl. 2019, incl. 2025, 2015–2021, 2017–2021, 2022–2024; alpha, Durbin–Watson, ACF; segmented cut at 2020 (a priori) and 2022 (post hoc, exploratory, also group-specific slopes); period-pooled instead of base years; "pandemic does not explain it" deleted. Location: Methods "Statistical analysis"; Results "Trends and the 2022 step"; Table 4. Output S5, S5b, S6.

**E5. Appropriateness construct unsupported; guidelines misattributed.** Reframed as "plausibility that PCT adds diagnostic information"; "No guideline recommends…" sentence added (hedged "to our knowledge"); "appropriateness indicators" dropped from title. Location: Title; Methods "Diagnosis grouping".

**E6. Placeholders / RECORD.** Funding completed per author (no funding; Universidad de Antioquia). Ethics, COI, email, ORCID, repository DOI left as visible `[AUTHOR …]` markers. RECORD completed as Table S2 (only items the manuscript does). Open: ethics, COI, ICD codes, DOI.

## Reviewer 1

| # | Response | Change | Location |
|---|---|---|---|
| R1.1 | Cannot establish codes; see E3. | Markers + Table S1 template | Methods; Table S1 |
| R1.2 | Agreed. Lower bound `<1`/J21 = 2.53 vs main 4.37 in 2024; 2015 false statement removed (main ≥ intermediate in 2016–2024 only). | Range in Methods/Results/Discussion/Table 2 | Results; Table 2; S1 |
| R1.3 | Agreed. Five-specification table (22–35%; most conservative 17.6%) plus period-pooled; numbers recomputed (match reviewer's). | Table 3; "22–35%" in Abstract | Table 3; S2 |
| R1.4 | Agreed. Rate ratio primary, proportion secondary; 2020 dip explained by J21 collapse; suggested sentence adopted in substance. | Discussion p1, p6; Figure 1b/c | Discussion; Figure 1 |
| R1.5 | Done (i)–(iv). 2022 level RR 1.95 (1.15–3.33), exploratory; cut at 2020 CI wide. | Table 4; text | Methods; Results; Table 4; S5, S6 |
| R1.6 | Period averages and ranges replace base years; 2016 acknowledged. | Results | Results "Proportion"; S3, S4 |
| R1.7 | Unit redefined "person-diagnosis-year / individual-cell counts (not de-duplicated)" everywhere. Unique persons not obtainable from the extract (stated). | Abstract; Methods; Limitation 1 | throughout |
| R1.8 | Declared as bias of known direction (rate ratio biased towards larger apparent gap). | Discussion p5; Limitation 9 | Discussion |
| R1.9 | Headline figures moved to 2024; 2025 marked provisional; "fewer than 1 in 20" replaced by "1 in 38" (2024). RIPS electronic-invoicing transition named as hypothesis with `[AUTHOR TO CONFIRM: regulatory instrument and dates]`; I could not verify resolution number/dates, so none cited. | Abstract; Discussion p2 | |
| R1.10 | Age band 18 (258 counts) and sex U (1.6%) reported; flow numbers in S9; Figure S1 listed (diagram itself not drawn). | Methods; Figure S1 | S9 |
| R1.11 | Reworded as ratio of annual rate ratios (interaction), mixing denominators noted; 1.21 (1.05–1.40) retained, plus sensitivities (1.17 infant-only; 1.37 for 2017–2024). | Methods; Results | S5b |
| R1.12 | Declared (mild outpatient diagnoses dilute intermediate rate; no severity denominator). | Discussion p5 | |
| R1.13 | Data/code statement rewritten; deposit with DOI pending (open). | Declarations | |

## Reviewer 2

| # | Response | Change |
|---|---|---|
| R2.1 | Argument deleted. AAP 2021 febrile-infant guidance presented as first alternative hypothesis. Analysis done: the 2022 step is similar in <1 y (×5.5) and 1–17 y (×4.8); bronchiolitis ×8.7 vs ×7.7; R50 <1 y ×2.7. So the age pattern neither supports nor excludes it; cube does not separate <90 days (stated). Output S7. | Discussion p2 |
| R2.2 | SSC 2020 now cited only for what it says (PCT only for de-escalation, insufficient evidence). Tchou, AAP-UTI 2011, BTS 2011, IDSA/PIDS 2011, ESCMID removed (not verified to say what was attributed). Levels reframed as prior plausibility. SSC 2026 update (PMID 41869844, Pediatr Crit Care Med 2026;27(4):379-434) exists; I could not verify its PCT statements, so not cited (open). | Intro; Methods |
| R2.3 | Declared (viral pneumonia/influenza in intermediate group; not separable). | Methods; Limitation 4 |
| R2.4 | Claim narrowed to infants; no guidance cited for older children. | Abstract; Methods; Conclusions |
| R2.5 | Borland quoted accurately (verified in PMC12397848: "no role for blood tests…"; biomarkers considered only for unexpected deterioration/ICU). Cited with Ralston. | Intro p2; Methods |
| R2.6 | "Low coverage" reframed as descriptive; removed "tests are not being concentrated…". Alternative tests (CSF, CRP/ESR) mentioned. | Discussion p5 |
| R2.7 | Repetition used as supporting (not proof) evidence for single screening tests. | Discussion p3 |
| R2.8 | "Potentially" everywhere; "low value" appears unqualified only inside the established term "low-value care" and as defined group label. | throughout |
| R2.9 | "not specific to Colombia" deleted; Cotter comparison: US 15% of sepsis hospitalisations (abstract) vs 7.0% of individuals seen with sepsis in Colombia 2024 (different denominators; the reviewer's ~2.6% could not be reproduced from the data). | Discussion p4 |

## Audit items (section 3)
- 3a: "99.1% automated" now computed (S9). Figure 1 regenerated from the same data (`figure1_v3.png`, labels updated, panel b = rate ratio); old figure path no longer used.
- 3b: "first nationwide study in Latin America" removed (no documented search). Methods claim for high-plausibility without citation replaced (hedged).
- 3c/3d: 2025 removed from headline; wording consistent ("potentially low value"); causal wording ("driven by", "acts on the test" as conclusion, "pandemic does not explain") removed.
- 3f RECORD: addressed in Table S2 (6.1, 6.2, 22.1 remain open).

## References (section 4)
Removed: tchou, aaputi, harris, bradley, vandebeek. Narrowed: chua20 (children frequently receive low-value services), quinonez (chest radiograph and bronchodilators in bronchiolitis), weiss, borland, bakkum ("hospital-level"). Chua 2020 no longer cited for narrow/broad specification (chua16 only). 22 references; order check `check_v3.py`: 0 problems.
