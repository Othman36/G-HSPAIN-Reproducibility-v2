# Raw gate-sensitivity outputs (Section 5.4, Table XIII, Figures 4–7)

Per dataset: the complete validation grid (`*_gate_sensitivity_validation.csv`, 1,512 rows = 8 seeds × 27 weightings × 7 thresholds),
the per-configuration validation summary (189 rows), the weight sensitivity at τ = 0.50, the validation-selected configurations,
frozen held-out test results and stress results, the protocol manifest, training histories and figures.

Verified: the frozen test macro-F1 per seed matches `../Comment4_frozen_test_seed_results.csv` (maximum difference 5 × 10⁻⁷,
i.e. the rounding of that file). Checkpoints are a separate release asset; see `../../docs/CHECKPOINTS_SHA256.csv`.
