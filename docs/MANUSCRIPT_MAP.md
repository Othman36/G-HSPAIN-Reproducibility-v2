# Manuscript-to-repository map

Numbering follows the R2 manuscript. All values listed as "verified" were recomputed or read from the repository files and agree with the manuscript.

## Tables

| Table | Source | Status |
|---|---|---|
| I, II, V | Manuscript text | Descriptive |
| III | `02_final_ahcd_hijja/results/merged/dataset_protocol_merged.csv`, `0{3,4,5}_*/results/dataset_protocol.csv` | Complete |
| IV | `02_final_ahcd_hijja/results/merged/parameter_budget_merged.csv` | Complete |
| VI, VII | `02_final_ahcd_hijja/results/merged/method_scorecard.csv`; `04_dhad_repair/results/method_scorecard.csv`; `05_hmbd_external/results/method_scorecard.csv` | Verified |
| VIII | `02_final_ahcd_hijja/results/merged/paired_8seed_statistics_descriptive.csv`; `04_dhad_repair/results/paired_statistics_descriptive.csv`; `05_hmbd_external/results/primary_external_test.csv`, `paired_statistics_secondary.csv` | Verified |
| IX | `07_comparative_baselines/results/{AHCD,HIJJA}/clean_test_results.csv` | **Does not match**; see `KNOWN_DISCREPANCIES.md` |
| X | `02_final_ahcd_hijja/results/merged/gate_behavior_summary.csv`; `04_dhad_repair/results/gate_behavior_summary.csv`; `05_hmbd_external/results/gate_behavior_summary.csv` | Verified |
| XI, XII | `10_corrupted_input_gate/results/` and `raw/` | Verified (recomputed from raw exports) |
| XIII | `08_gate_sensitivity/results/` and `raw/` | Verified |
| XIV | `02_final_ahcd_hijja/results/merged/family_retention_deltas.csv` | Verified |
| XV | `02_final_ahcd_hijja/results/merged/method_scorecard.csv` | Verified |
| XVI | `03_dhad_motivation/results/method_scorecard.csv`, `04_dhad_repair/results/method_scorecard.csv` | Verified |
| XVII | `09_computational_complexity/results/latency_summary_reported_in_manuscript.csv` | Summary only; the executed notebook gives different values |

## Figures

| Figure | Source | Status |
|---|---|---|
| 1 | TikZ in the manuscript | — |
| 2 | Data in the scorecards of folders 02, 04, 05 | Composed figure file not included |
| 3 | Data in the gate-behaviour summaries of folders 02, 04, 05 | Composed figure file not included |
| 4–7 | `08_gate_sensitivity/figures/` | Complete |
| 8 | Data in `02_final_ahcd_hijja/results/merged/family_retention_deltas.csv` | Composed figure file not included |
| 9 | `02_final_ahcd_hijja/figures/*_retention.png` | Source curves included |
| 10 | Plots saved in `03_dhad_motivation/` and `04_dhad_repair/` notebooks | Composed figure file not included |
| 11 | Plots saved in the `05_hmbd_external/` notebook | Composed figure file not included |
