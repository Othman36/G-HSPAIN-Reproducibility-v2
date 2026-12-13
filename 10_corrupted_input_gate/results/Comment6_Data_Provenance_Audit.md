# BJML Comment 6 — verification of the manuscript tables and run provenance

## Outcome

**The manuscript CSV tables match the printed aggregate tables in the two executed eight-seed notebooks exactly at the displayed precision.** The earlier concern arose because `results (12).zip` is a different AHCD run and is not the source of the current manuscript tables. It must not be mixed with the current notebook outputs.

## Current source notebooks checked

| Dataset | Notebook | Execution start (UTC) | Execution end (UTC) | Completed stress rows | Group-safe split code | Fixed threshold |
|---|---|---|---|---:|---|---|
| AHCD | `bjml-editor-comment-6-ahcd.ipynb` | 2026-11-28T21:11:08.392095Z | 2026-11-28T21:50:38.830085Z | 672 (8 seeds × 84) | present | 0.50 |
| HIJJA | `bjml-editor-commentaire-6.ipynb` | 2026-11-28T19:35:37.809773Z | 2026-11-28T21:19:38.937206Z | 672 (8 seeds × 84) | present | 0.50 |


For each dataset, the printed summary contains 32 family-by-severity rows (8 corruption families × 4 severities), each marked as an eight-seed aggregate. The notebook logs show all eight seeds completing 84 stress rows each, for 672 stress evaluations per dataset.

## Numerical comparison

The following fields were compared row-by-row for all 64 rows (32 AHCD + 32 HIJJA):

- intervention-rate mean and standard deviation;
- beneficial-count mean and standard deviation;
- harmful-count mean and standard deviation;
- net-correction mean and standard deviation;
- final-accuracy mean and standard deviation;
- seed count.

**Result: zero mismatches** between `Comment6_corrupted_gate_behavior_all_conditions.csv` and the corresponding printed tables in the executed notebooks.

## Why the older archive appeared inconsistent

The separate archive `results (12).zip` contains an AHCD table with different values. For clipped-planar corruption at severity 0.25:

- current executed AHCD notebook / manuscript CSV: beneficial mean = 80.250, harmful mean = 13.250, intervention rate = 1.3523%;
- older archive table: beneficial mean = 35.875, harmful mean = 5.625, intervention rate = 0.7264%.

The archive's `stress_long.csv` has 256 records and includes an `n_draws` field; its gate diagnostics show severe positive-label scarcity. Those records do not numerically reproduce the current notebook output table. Therefore, the archive is classified as an **older/different run**, not as the authoritative raw output for the manuscript's current tables. The prior audit based on that archive should not be used to invalidate the current aggregate tables, but the archive should be retained separately and clearly labelled as superseded.

## Methodological checks visible in the current notebook source

The executed AHCD and HIJJA notebooks contain a gate-training routine that:

1. retains the original source-image IDs for all transformed views;
2. creates the fit/calibration split by original image group, not by augmented row;
3. checks for positive-benefit source groups before fitting;
4. checks that fit and calibration groups have zero overlap;
5. fixes `GATE_TAU = 0.50` and does not select it from corrupted test outcomes.

The notebooks completed all eight seeds. This is consistent with the code's guard that stops a run if the number of positive source-image groups is below its minimum. However, the per-seed `gate_training_diagnostics.csv`, `stress_long.csv`, and `stress_draw_level.csv` generated in the Kaggle output directories were not present as standalone local files for both current runs. Consequently, this audit verifies the manuscript CSV against the notebook's executed aggregate output, and verifies the group-safe procedure in source code, but it does **not** independently recompute all means/SDs from the current raw per-seed files.

## Remaining limitations to retain in the manuscript

- Corrupted-input gate analysis is available for AHCD and HIJJA only; do not extend these claims to Dhad or HMBD.
- Neutral accepted interventions are defined but not included in the current manuscript CSV summary. Do not report neutral totals from the older archive as if they belonged to the current run.
- The family-severity totals are repeated-condition summaries, not unique test images or inferential sample sizes.
- The analysis is descriptive and should not be framed as statistical proof of superiority.
- Severe Gaussian noise on AHCD and severe gamma corruption on HIJJA materially reduce final accuracy; state that the gate does not remove the underlying corruption sensitivity.

## Required final reproducibility step

Download and retain the current Kaggle output folders `BJML_COMMENT6_AHCD` and `BJML_COMMENT6_HIJJA`, especially `stress_long.csv`, `stress_draw_level.csv`, `gate_training_diagnostics.csv`, `clean_gate_behavior.csv`, and the generated summary CSVs. Then rerun this audit from those raw files. Until those outputs are archived, the manuscript aggregate tables are traceable to the executed notebook outputs but not fully independently reproducible from local raw records.

## Decision

**Comment 6 is substantively addressed and its current aggregate tables are internally consistent with the executed AHCD/HIJJA notebook outputs.** It is suitable to retain in the manuscript with the stated scope and limitations. For a strict reproducibility sign-off, archive the two current Kaggle output folders and perform the final raw-CSV recomputation. Do not use `results (12).zip` as the source for the current manuscript values.
