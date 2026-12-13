import importlib.util
spec = importlib.util.spec_from_file_location('r2', '/home/claude/pct-program/ms3/refs_ms3_en_v2.py'); r2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(r2)
R = dict(r2.R)
# v3: references removed because the source does not support what v2 attributed to it (response to R1, section 4):
#   tchou (no recommendation on tests in respiratory illness), aaputi (guideline does not address PCT),
#   harris (BTS 2011), bradley (IDSA/PIDS 2011), vandebeek (ESCMID 2016): positions on PCT not verified in full text -> not cited.
for k in ('tchou', 'aaputi', 'harris', 'bradley', 'vandebeek'):
    R.pop(k, None)
# Cotter: add pages (Hosp Pediatr 2022;12(1):e4-?) not returned by PubMed; PMID 34964049, DOI 10.1542/hpeds.2021-005992 verified 2026-12-13.
