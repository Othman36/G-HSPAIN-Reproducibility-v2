# G-HSPAIN — Reproducibility Repository

Reproducibility materials for **G-HSPAIN**, a protected selective-intervention framework for Arabic handwritten character recognition under photometric and planar variation.

This repository groups the experiments by their evidential role. It contains source notebooks, frozen experiment settings, task manifests where applicable, and documentation. Dataset images are **not redistributed** here; obtain them from their original providers and comply with their terms.

## Repository map

| Directory | Contents | Evidential role | Manuscript |
|---|---|---|---|
| `01_development/` | AHCD and HIJJA pilot notebooks (3 seeds) | Development / exploratory | Section 4.1 |
| `02_final_ahcd_hijja/` | Eight-seed shards, merge/statistics notebook, merged and per-shard result exports, figures | Expanded development-informed evaluation | Tables IV, VI–VIII, X, XIV, XV; Section 5.9 |
| `03_dhad_motivation/` | HSPAIN-Static vs. Laplacian replication on Dhad, with result tables | Retrospective motivation / diagnostic context | Table XVI; Section 5.7 |
| `04_dhad_repair/` | G-HSPAIN Dhad retrospective repair experiment (8 seeds), with result tables | Retrospective repair evidence | Tables VI–VIII, X, XVI |
| `05_hmbd_external/` | HMBD isolated-letter external evaluation (8 seeds), with result tables | Held-out image-level external evaluation | Tables VI–VIII, X; Section 5.8 |
| `06_ahawp_regular18/` | Five outer-fold notebooks, aggregation notebook, protocol and writer manifests | Separate exploratory writer-disjoint task | Not reported as complete |
| `07_comparative_baselines/` | Six additional baselines on AHCD and HIJJA (8 seeds), seed-level results | Descriptive clean-performance reference | Table IX; Section 5.2 |
| `08_gate_sensitivity/` | Gate weight/threshold sensitivity, full validation grid, frozen test results | Validation-only sensitivity analysis | Table XIII; Figures 4–7; Section 5.4 |
| `09_computational_complexity/` | Parameter, FLOP and latency profiling | Deployment cost | Table XVII; Section 6.9 |
| `10_corrupted_input_gate/` | Beneficial/harmful interventions under corrupted inputs, raw per-seed exports | Descriptive gate diagnostics | Tables XI, XII; Section 5.3 |
| `11_supplementary_hmbd_augmix/` | Matched AugMix-LaplacianNorm-CNN baseline on HMBD (8 seeds) | Supplementary comparator, not reported in the manuscript | — |
| `docs/` | Experiment map, status, manuscript map, known discrepancies, checksums | Documentation / integrity | — |
| `LICENSE` | Repository software license | Code licensing | — |
| `CITATION.cff` | Citation metadata | Software citation | — |

A table-by-table and figure-by-figure map is in `docs/MANUSCRIPT_MAP.md`. Open issues between the repository and the manuscript are listed in `docs/KNOWN_DISCREPANCIES.md`.

## Checkpoints

Trained checkpoints are not stored in Git. They are attached to the GitHub release as the archives listed in `docs/RELEASE_ASSETS_SHA256.csv`; every individual checkpoint is listed with its SHA-256 in `docs/CHECKPOINTS_SHA256.csv` (64 for the main evaluation, 48 for gate sensitivity, 48 for the corrupted-input analysis, 96 baseline Keras models).

## Important scientific distinctions

1. **AHCD and HIJJA** are development-informed evaluations. Their multi-seed summaries should not be presented as independent confirmatory evidence.
2. **Dhad** is a retrospective repair experiment. It is not an untouched external confirmation set.
3. **HMBD** uses a predeclared set of 28 isolated-letter folders and an image-level train/development/test split. It is **not writer-disjoint**. The reported exact paired signed-rank result is statistically inconclusive (`p = 0.125`); describe the observed effect cautiously and do not claim statistical significance.
4. **AHAWP-Regular18** is a separate 18-form writer-disjoint task. It is not a canonical 28-class task and must not be pooled with AHCD, HIJJA, HMBD, or the separate 65-form AHAWP task.

## AHAWP-Regular18 status 

The AHAWP-Regular18 folder contains the five fold-specific training notebooks, a final aggregation notebook, and frozen manifests for the 18-form / 82-writer task. The predeclared design is **5 outer writer folds × 8 seeds = 40 fold-seed runs**.

The fold notebooks are configured as supplied for smoke-test / full-run workflow. A smoke test is a software check, **not a scientific result**. The final analysis notebook must report completeness only after all 40 fold-seed runs have been collected. Do not report final Regular18 performance from the protocol manifests or from a partial run. Do not describe 40 fold-seed runs as 40 independent writers.

The original AHAWP image archive is not included. The notebook expects the original dataset as a Kaggle input and the audit package/manifests as a second input. See `06_ahawp_regular18/README_AHAWP_REGULAR18_SAME_PROTOCOL.md`.

## Quick start

### 1. Environment

Use Python with a compatible PyTorch build for your CPU/GPU environment.

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# Linux/macOS:
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
```

The notebooks were developed primarily for Kaggle GPU execution. CUDA-enabled PyTorch installation depends on the host's CUDA/driver configuration. The requirements file lists packages but does not yet pin every transitive version; for an exact rerun, record the package versions from the actual execution environment.

### 2. Datasets

Attach or download each dataset from its original provider. Do not assume that this repository grants rights to redistribute AHCD, HIJJA, Dhad, HMBD, or AHAWP images. The notebooks include dataset discovery logic and/or expected input paths. Check each notebook's first configuration section before execution.

### 3. Run the experiments

Run notebooks in the order indicated by `docs/EXPERIMENT_MAP.md`. The analyses in folders 07–10 respond to the R2 editorial comments and load trained checkpoints where noted. For AHCD/HIJJA, run the relevant shards and then the merge/statistics notebook. For Dhad and HMBD, follow the notebook's frozen protocol and preserve the saved outputs. For AHAWP-Regular18, run one notebook per outer fold and then the final aggregation notebook.

### 4. Preserve outputs

For each run, retain the per-seed JSON/CSV files, predictions, stress-test summaries, checkpoints needed for recovery, and generated manifests. Do not retain only aggregate means. Each experiment folder now includes a `results/` directory with the seed-level exports or, where only notebook outputs were available, tables exported from the saved outputs (marked `*_displayed_columns.csv` when pandas truncated wide tables).

## Statistical reporting safeguards

- Report absolute changes in **percentage points (pp)** where comparing percentages.
- Preserve paired seed-level observations when reporting paired statistics.
- Do not interpret a bootstrap confidence interval as overriding a non-significant exact test.
- Do not claim statistical significance for HMBD (`p = 0.125`).
- Do not claim writer-disjoint generalization from HMBD.
- Keep retrospective Dhad evidence distinct from held-out HMBD evidence.
- Do not present the comparative baselines (folder 07) or the AugMix HMBD baseline (folder 11) as paired comparisons with G-HSPAIN: their protocol equivalence is not verified.
- Do not report AHAWP-Regular18 as complete until the final analysis notebook confirms all 40 fold-seed runs and the required out-of-fold writer coverage.

## Integrity verification

`docs/SHA256SUMS.txt` contains SHA-256 hashes for the repository files covered by the manifest. After downloading or cloning, verify the listed files with:

```bash
python scripts/verify_checksums.py
```

## Scope of this release

This is a reproducibility package for code, protocols, and manifests. It is not a guarantee that every experiment has been rerun from a clean environment, nor that all generated run outputs are already included. Check the status statements above and the individual notebook manifests before making claims about completion.
