import importlib.util
spec = importlib.util.spec_from_file_location('r3', '/home/claude/pct-program/ms3/refs_ms3_en_v3.py'); r3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(r3)
R = dict(r3.R)
# v4 (response to R2): Weiss 2020 removed (abstract does not mention PCT; superseded by the 2026 update); SSC 2026 added (PMID 41869844, DOI 10.1097/PCC.0000000000003927; verified in PubMed 2026-12-13).
# Pantell: correction added (PMID 34716222). Full-text statements on PCT in SSC 2026 and the bronchiolitis exclusion of Pantell were NOT verified (no PMC full text) -> not asserted.
R.pop('weiss', None)
R['ssc26'] = "Weiss SL, Peters MJ, Oczkowski SJW, Belley-Cote E, Buysse C, Choong KLM, et al. Surviving Sepsis Campaign international guidelines for the management of sepsis and septic shock in children 2026. Pediatr Crit Care Med. 2026;27(4):379-434. doi:10.1097/PCC.0000000000003927"
R['pantell'] = R['pantell'].rstrip() + " Erratum in: Pediatrics. 2021;148(5):e2021054063. doi:10.1542/peds.2021-054063"
# v5: ethics regulation
R['res8430'] = "Ministerio de Salud de Colombia. Resolución 8430 de 1993, por la cual se establecen las normas científicas, técnicas y administrativas para la investigación en salud. Bogotá: Ministerio de Salud; 1993."
