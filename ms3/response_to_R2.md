# Response to review R2 — Manuscript 3 (v4)

Files: `ms3_en_sections_v4.py`, `refs_ms3_en_v4.py`, `MS3_v4.docx`. New and re-run analyses: `code/ms3_sensitivity.py` (v3 script kept as `code/ms3_sensitivity_v3.py`), outputs in `outputs_v4/` (S1–S10 re-generated with identical numbers; new S11–S16; `figure1_v4.png`). v3 outputs and files are untouched. Every figure in the text is read from these CSV files at build time. Reference order checked with `check_v4.py` (22 references, 0 order problems).

## Editorial decision, five reasons

1. **Table S1 (code lists), [F], depends on the author.** Not resolvable without the SISPRO queries. Marker `[AUTHOR TO CONFIRM]` kept in Methods, Table S1 and Limitation 2; the limitation now states that, with 2024 denominators of 1474 (sepsis), 1807 (meningitis) and 1380 (septic arthritis), a code-list mismatch would inflate the high-plausibility rate. Open.
2. **Direction of the packaging bias.** Agreed and corrected (A1). The error was introduced in v3 (our answer to R1.8 inverted the reviewer's correct statement). Response to R1.8 in `response_to_R1.md` is superseded by this one; that file is left unchanged.
3. **2022 step not homogeneous.** Agreed (A2, A3). Rate step described by level; exploratory 7-group model added; "narrowing" rewritten as a level shift.
4. **AAP 2021 hypothesis and electronic invoicing.** Rewritten (B1, B2).
5. **Headline period.** Headline figures now 2015–2024 everywhere; 2025 given as sensitivity (A10, A11, A12). Title changed to 2015–2024.

## Reviewer A

| # | Response | Change | Where |
|---|---|---|---|
| A1 | Agreed. Sentence replaced by the suggested one (bias upwards, towards a smaller apparent gap; packaging changes over time could contribute to the narrowing). | Discussion p5; Limitation 6 | Discussion |
| A2 | Agreed. (i) Added S13 (rate step 2021→2022: ×2.7 high, ×5.9 intermediate, ×5.6 potentially low value) and S14 (7 groups, J21 denominator for bronchiolitis, group-specific trends): level step 1.98 (1.28–3.05), 1.66 (1.11–2.48), 3.59 (2.03–6.32); common step 2.06 (1.55–2.74). The reviewer's common-step value (2.09, 1.32–3.31) comes from a different specification and could not be reproduced exactly; ours is reported. (ii) "by a similar factor" replaced by the by-level rate steps. (iii) "across all groups at once" replaced in Abstract and Conclusions by "in all groups, larger in respiratory diagnoses". (iv) Methods state that the segmented model excludes bronchiolitis. | Abstract; Methods; Results "Trends"; Discussion p1–2; Conclusions | S13, S14 |
| A3 | Agreed. Interaction moved to a secondary analysis (Table 4 row; "summarises the step, not an annual growth"). Text: ratio stable before 2022 (pooled 0.05 in 2015–2021 and 2017–2021) and 0.16–0.18 from 2022. "Closing/narrowed" replaced by "smaller from 2022 onwards". | Results; Discussion p1; Conclusions | S4, S5b |
| A4 | Agreed. 2022–2024 changes reported as simple rate ratios (×1.8, ×1.6, ×1.8) without CI; Table 4 shows n/e for the G rows; the "19.4 to 47.9" interval is gone. | Methods; Results; Table 4 | S13 |
| A5 | Agreed. "Similar" removed; text gives 42.6% → 33.9% when excluding 2015–2016 and 4.5% (−7.2 to 17.5) for 2017–2021, and 1 and 8 counts in 2015–2016. | Results | S5, S7 |
| A6 | Agreed. DW/ACF kept in Table 4 and described as having little power with ten points; the "coarse summary" is now justified by the visible step. | Methods; Results | S5 |
| A7 | Agreed. Methods and Discussion state that the cut was chosen after inspecting the data and that its CI and p value overstate the evidence; cut at 2021 detected no level change (0.89, 0.49–1.63). | Methods; Results; Discussion p2 | S6 |
| A8 | Agreed. Unit redefined as an individual-cell count (once per cell of the cube: group, year, age band, sex, file type, assay), with the reviewer's explanation of double counting; proportions by age and sex described as proportions of counts. "Person-diagnosis-year" removed everywhere. | Abstract; Methods; Results; Tables; Limitation 1 | |
| A9 | Agreed. "Procedures" described as the RIPS file type; clinical setting cannot be identified (also a limitation); "setting" removed from the listed breakdowns. | Methods; Results; Limitation 3 | |
| A10 | Agreed (option 1). New S11: 2015–2024 main 30.7% (1890/6158); infants 48.4% (1140/2356). Five 2015–2024 specifications: 30.7, 32.5, 18.5, 23.3, 14.1%. | Abstract; Results; Discussion; Table 3 | S11 |
| A11 | Agreed. Now "157 649 seen with J21 alone in 2024, against 7988 seen with high-plausibility diagnoses" (read from S4). | Discussion p1 | S4 |
| A12 | Agreed, with a correction: the reviewer's 2015–2024 range (19.6–32.5%) omitted the most conservative combination (infant-only numerator and R50 included), which gives 14.1%. The range is therefore "about one-seventh to one-third (14–32%)" in Abstract and Conclusions. | Abstract; Conclusions | S11 |
| A13 | Agreed. CI described as ignoring overdispersion and denominator uncertainty (anticonservative); added to limitations. | Methods; Limitation 8 | |
| A14 | Agreed. Figure 1 regenerated (`figure1_v4.png`): axis "Counts with PCT per 1000 individuals seen", "Potentially low value / high plausibility", "% of counts with PCT", n above each bar, 2015 omitted in panel b (one count), legend moved off the data. Panel b ends in 2024, so no provisional shading is needed there. Legend text updated. | Figure 1 | |
| A15 | Done for all files generated by `ms3_sensitivity.py` (outputs_v4: "plausibility", "Potentially low value"). The original `ms/code/ms3_outputs/table1_by_group.csv` was not modified; a renamed copy is `S16_table1_by_group_plausibility.csv`. The original script `ms3_rips_pct_analysis.py` still carries the old terms; it was not touched (author decision before deposit). | outputs_v4 | S16 |

## Reviewer B

| # | Response | Change |
|---|---|---|
| B1 | Agreed. Suggested paragraph adopted: limited support (step ×4.8 in 1–17 years vs ×5.5 in infants; R50 in infants ×2.7, share of infant counts 30.7% in 2021 to 17.7% in 2022; compatible with a coding shift from R50 to respiratory diagnoses); no evidence of adoption in Colombia; age bands do not isolate 8–60 days. R50 share by year added as S12. The exclusion of clinical bronchiolitis in Pantell 2021 could not be verified (no full text in PubMed Central), so it is not asserted. |
| B2 | Agreed. Electronic invoicing removed from the 2022 hypotheses; attached to the 2025 figures. Resolution 2275 of 2023 and its amendments could not be verified from PubMed or the official text in this session: kept as `[AUTHOR TO CONFIRM]`, not added to the reference list. Open. |
| B3 | Agreed. Fourth hypothesis added (post-pandemic respiratory rebound, PCT familiarity during COVID-19); the number of children seen with pneumonia rose from 82 012 to 162 919 (2021–2022, S8). Causal sentence reformulated as suggested. |
| B4 | Agreed. Encounters per individual: bronchiolitis 1.42, meningitis 2.05, septic arthritis 2.11, UTI 1.48, pneumonia 1.59; infants 1.45 vs 1.37 in 1–17 years (S15). "Compatible with a single screening test" deleted; text says the measure does not distinguish single from repeated testing. |
| B5 | Weiss 2020 removed. SSC 2026 (PMID 41869844, doi 10.1097/PCC.0000000000003927; Pediatr Crit Care Med 2026;27(4):379-434) verified in PubMed and cited, but its abstract does not mention PCT and the full text is not available to me, so no statement on PCT is attributed to it; `[AUTHOR TO CONFIRM]` marks where the exact statement (or its absence) must go. "Leaves the role of PCT as a research priority" and "discussed PCT only in relation to de-escalation" deleted. Pantell: correction (PMID 34716222) added to the reference. |
| B6 | Abstract now "have rarely been described outside the United States"; Introduction states that no documented search was done. |
| B7 | Methods: field used marked `[AUTHOR TO CONFIRM]`; Discussion: the diagnosis may be the reason for the order or assigned at billing. |
| B8 | One sentence on validation (proportion of PCT in bronchiolitis followed by antibiotic initiation, in a sample of records). |
| B9 | Added: in Cotter, febrile young infants had the highest proportion tested (18%; PubMed abstract), a group this analysis excluded. Denominator caution kept. Bakkum population (2–23 months) now stated. |
| B10 | "(defined after peer review)" added in Abstract and Methods. |
| B11 | Discussion with Limitations and Conclusions cut from 1754 to about 1700 words; this is still above the suggested length because the new content (A1–A7, B1–B4) is required. A further cut (US comparison, limitations) is left to the author's judgement. Main text is about 4800 words by the pipeline count. |

## References (section 4 of the review)
Verified in PubMed on 13 December 2026: SSC 2026 (new), Pantell correction (new in the citation), Cotter (authors, 18% in febrile infants). Removed: Weiss 2020. Total 22 references. Not verified and not cited: Resolution 2275 of 2023.

## Items not resolved (author)
See `W3_pendientes_autor.md`.
