# Conversion COP -> USD 2026 (MS4)

Files: TF_v8_USD.docx (Tables 1-3, Figures 1-3), SUPP_v8_USD.docx (Tables S1-S13, Figures S1-S2). Log: ../conversion_log.csv (~530 rows, per value). Code: ../code/ (build_tablas.py, build_figuras.py modified; apply_usd.py applies the changes to the v7 docx).

Method. The unmodified generators reproduce the v7 docx exactly (1,797 table body cells compared, 0 differences; the 5 figures are pixel-identical to the embedded images; all notes/panel labels equal). So the v7 docx were edited in place (formatting kept) with text from the regenerated USD specs; figures were regenerated from the CSV and swapped into the docx. Conversion: unrounded CSV value / 3,468.37 / 1,000 = thousand 2026 USD; absolute COP / 3,468.37 = USD (2 decimals). Author/last-modified-by set to Jefferson Antonio Buendia Rodriguez; title/comments empty.

Verification: a search for "COP" in all paragraphs and table cells finds only the exchange-rate sentence "Costs in thousand 2026 US dollars (COP 3,468.37 per US$)" (added to every table/figure note with costs, Table 1B currency row, CHEERS item 15). Figure images contain no COP; Figure S1 (model diagram) has no monetary values and is unchanged.

Ambiguities / decisions to confirm
1. Tables S3A, S3B, S3C and S11 (price sweep) already had a USD column beside the COP column. The COP column was deleted (structural change), the USD column kept and relabeled "2026 USD"; S3C USD values (lifetime cost) are the cost-utility USD values, not re-derived. S3A/B USD now computed from the unrounded COP.
2. Ratio "deaths per COP 1,000 million avoided" became "per USD 288.3 thousand avoided": numeric values unchanged (not in log as value rows).
3. "USD 46.7" (existing USD text in Fig 3, S11 and a note) left as is; Table 1B and S4 now show USD 46.71 (162,000/3,468.37), range 28.02-65.39. Both are the same price.
4. Note of S11: rounding-of-price difference was "COP 0.03 million", now "USD 0.0086 thousand" (4 decimals needed).
5. Table 3B/S7 price rows labeled in USD (28.02/65.39; bed tariff see Table S7).
6. National totals (S13) shown with 0 decimals in thousand USD, as the original had 0 decimals in COP million.
7. Break-even row in S11 shows cost 0.0; USD 383.15 text unchanged, "(COP 1,328,920)" removed.
8. Regenerated Fig 1 and Fig 3 differ in pixel size by <0.3% (2256 vs 2251; 2145 vs 2149) from layout of the new tick labels; the docx image extents were not altered (negligible distortion).

Cells not converted: none. Tables with placeholders [AUTHOR TO COMPLETE] were not touched.
Not done: the manuscript text (main document, Abstract/Results) still contains COP values if any; out of scope (only tables, figures, supplement).
