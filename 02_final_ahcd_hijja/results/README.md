# Main AHCD/HIJJA eight-seed results

Official exports of `../G_HSPAIN_FINAL_8SEED_MERGE_AND_STATS.ipynb` (in `merged/`)
(protocol `G_HSPAIN_FROZEN_8SEED_V1`, 48 dataset × variant × seed records; see `manifest.json`).
Values are proportions; the manuscript reports differences ×100 as percentage points.

| File | Content | Manuscript |
|---|---|---|
| `seed_level_endpoints.csv` | Per-seed endpoints for every dataset × variant | Source of Tables VII, VIII, XV |
| `clean_results_merged.csv` | Per-seed clean metrics, certification checks and gate counts | Tables VII, X |
| `method_scorecard.csv` | Eight-seed means | Tables VII, XV |
| `paired_8seed_statistics_descriptive.csv` | Paired differences, bootstrap 95% CIs, exact signed-rank p-values | Table VIII (AHCD/HIJJA rows) |
| `family_retention_deltas.csv`, `retention_auc_by_seed_family.csv` | Family-level Retention-AUC | Table XIV, Figure 8 |
| `severity_seed_curves.csv`, `stress_long_merged.csv` | Raw stress evaluations and retention curves | Figure 9 |
| `gate_behavior_summary.csv`, `gate_diagnostics_merged.csv`, `gate_behavior_under_stress.csv` | Gate behaviour | Table X |
| `exact_planar_audit_merged.csv`, `exact_planar_summary.csv`, `nonzero_float32_planar_flip_conditions.csv` | Float32 exact-planar audit | Section 5.9 |
| `FROZEN_CRITERIA_8SEED.csv`, `FINAL_EXPANDED_8SEED_DECISION.csv` | Frozen progression criteria; AHCD pass, HIJJA fail | Section 5.6 |
| `parameter_budget_merged.csv` | Parameter counts | Table IV |
| `dataset_protocol_merged.csv` | Split sizes and split seed | Table III |

Figures produced by the same notebook are in `../figures/`. Raw per-shard outputs are in `shards/`.
The eight-seed p-values are descriptive: AHCD and HIJJA were used in the three-seed development pilot.
