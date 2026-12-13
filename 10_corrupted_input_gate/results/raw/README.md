# Raw corrupted-input exports (Section 5.3, Tables XI–XII)

| Folder | Source run | Notebook |
|---|---|---|
| `AHCD/` | Kaggle output archive `results (13)` | `../../notebooks/G_HSPAIN_CORRUPTED_INPUT_GATE_AHCD_8SEED.ipynb` |
| `HIJJA/` | Kaggle output archive `results (14)` | `../../notebooks/G_HSPAIN_CORRUPTED_INPUT_GATE_HIJJA_8SEED.ipynb` |

Verification (performed for this release): recomputing the 32 family × severity rows from each `stress_long.csv`
reproduces `Comment6_corrupted_gate_behavior_table.csv` exactly, and both tables match
`../Comment6_corrupted_gate_behavior_all_conditions.csv` exactly (maximum absolute difference 0).

The archive `results (12)` is an older AHCD run with different values; it is deliberately not included.

Files per dataset: `stress_long.csv` (one row per seed × family × severity, 256 rows), `stress_draw_level.csv`
(one row per draw, 672 rows), `gate_training_diagnostics.csv`, `clean_gate_behavior.csv`, and per-seed training
histories for the anchor and proposal. The corresponding checkpoints are distributed separately; see
`../../docs/CHECKPOINTS_SHA256.csv`.
