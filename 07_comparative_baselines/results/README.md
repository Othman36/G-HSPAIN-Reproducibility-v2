# Additional clean-recognition baselines (Section 5.2, Table IX)

Seed-level exports of the executed baseline runs (`../notebooks/*_90_10.ipynb`,
90/10 train/validation split of the supplied training data, official test partition, TensorFlow/Keras).

| File | Content |
|---|---|
| `{AHCD,HIJJA}/clean_test_results.csv` | 48 rows each: 6 methods × 8 seeds, test accuracy and macro-F1 |
| `{AHCD,HIJJA}/training_validation_results.csv` | Validation results per run |
| `{AHCD,HIJJA}/matched_ghspain_corruption_seed_level.csv` | 4,032 rows each; G-HSPAIN-*inspired* stress suite, not verified as identical to the canonical suite |
| `{AHCD,HIJJA}/training_logs/` | Per-run training histories |
| `baseline_clean_summary_90_10_split.csv` | Mean ± SD per method, recomputed from `clean_test_results.csv` |

The trained models (96 `.keras` files) are a separate release asset; see `../../docs/CHECKPOINTS_SHA256.csv`.
**Table IX in the manuscript does not match these data**; see `../../docs/KNOWN_DISCREPANCIES.md`.
