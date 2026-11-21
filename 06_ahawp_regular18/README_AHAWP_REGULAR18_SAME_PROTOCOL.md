# AHAWP-Regular18 — G-HSPAIN writer-disjoint experiment

## Task definition

- 14,740 images
- 82 pseudonymous writer identifiers
- 18 observed isolated alphabet forms
- `variation_name == regular`
- Five outer writer-disjoint folds
- Four partitions within each fold: train, validation, gate holdout, test
- Eight predeclared seeds: `42, 123, 2026, 7, 999, 314, 777, 2024`
- Planned total: 5 × 8 = 40 fold-seed runs
- Gate threshold: `tau = 0.50`

This is a **separate 18-form task**. Do not call it a canonical 28-letter experiment, merge its metrics with AHCD/HIJJA/HMBD, or pool it with the separate AHAWP 65-form task.

## Files

- `01_AHAWP_REGULAR18_GHSPAIN_FOLD_1.ipynb` through `05_..._FOLD_5.ipynb`: one outer fold per notebook.
- `06_AHAWP_REGULAR18_GHSPAIN_FINAL_ANALYSIS.ipynb`: completeness validation and final aggregation.
- `ahawp_regular18_image_manifest.csv`: image filenames, form labels and writer IDs; paths have been made relative for portability.
- `ahawp_regular18_writer_partition_manifest.csv`: frozen writer partition assignments.
- `ahawp_regular18_outer_writer_folds.csv`: outer-fold assignments.
- `ahawp_regular18_fold_diagnostics.csv`: class-coverage and writer-count diagnostics.
- `ahawp_regular18_protocol.json`: frozen task/protocol description.

## Dataset access

The original image archive is not included in this repository. In Kaggle, attach the original AHAWP Regular dataset archive as one input and this repository's Regular18 audit package (or a ZIP of `06_ahawp_regular18/`) as another input. The notebooks look for the expected dataset markers and can search the mounted input directories. Review the first configuration cell if your Kaggle dataset slugs differ.

Do not redistribute the original image archive unless its provider's terms explicitly permit redistribution.

## Execution procedure

1. Run each fold notebook on a GPU-enabled Kaggle session.
2. Start with a smoke test. A smoke test is only a software/integration check.
3. After the smoke test passes, change only `SEEDS = [42]` to `SEEDS = ALL_SEEDS.copy()` in that fold notebook, then rerun the training cell. The canonical seed list is in each notebook's `ALL_SEEDS` variable.
4. Preserve each fold's run outputs and checkpoint-recovery archive. Do not overwrite completed fold/seed outputs.
5. Run the final analysis notebook only after attaching all five fold outputs.
6. Confirm `all_runs_complete = true`, all 40 fold/seed pairs are present, and out-of-fold predictions cover all 82 writers for each seed before reporting final results.

## Reporting safeguards

- Do not report final performance from a smoke test or incomplete set of folds/seeds.
- Do not treat the 40 fold-seed runs as 40 independent writer samples.
- Test writers must not be used for training, early stopping, gate fitting, threshold selection, or model selection.
- Keep this 18-form experiment separate from the 65-form AHAWP task and all other datasets.
