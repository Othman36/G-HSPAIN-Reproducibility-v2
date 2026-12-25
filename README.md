# G-HSPAIN — Reproducibility Repository

Reproducibility materials for **G-HSPAIN**, a protected selective-intervention framework for Arabic handwritten character recognition under photometric and planar variation.

**R5 public reproducibility snapshot: [v3.0.0-rc3](https://github.com/Othman36/G-HSPAIN-Reproducibility-v2/tree/v3.0.0-rc3)**, accessible without signing in as verified on 25 December 2026. Exact tagged commit: [`ba0f5900d589213900dbdd3ab67bdff2f4cc82aa`](https://github.com/Othman36/G-HSPAIN-Reproducibility-v2/commit/ba0f5900d589213900dbdd3ab67bdff2f4cc82aa).

This post-publication documentation update records the public tag without changing the tagged snapshot. See the [R5 availability and verification record](docs/R5_AVAILABILITY.md), [current manuscript evidence map](docs/R5_MANUSCRIPT_MAP.md), and [historical Windows CMD publishing instructions](docs/R5_PUBLISH_WINDOWS.md). The R3 rc2 evidence is preserved below; the table and section numbers in the historical map are not current R5 numbers. No experimental values or source notebooks were changed.

**Historical R3 release candidate: v3.0.0-rc2.** The R3 additions are in [12_r3_writer_disjoint/](12_r3_writer_disjoint/README.md). See [R3 integration and integrity report](docs/R3_INTEGRATION.md). This candidate is not a claim that every original raw result archive is available.

This repository groups the experiments by their evidential role. It contains source notebooks, frozen experiment settings, task manifests where applicable, and documentation. Dataset images are **not redistributed** here; obtain them from their original providers and comply with their terms.

## Repository map

| Directory | Contents | Evidential role | Manuscript |
|---|---|---|---|
| `01_development/` | AHCD and HIJJA pilot notebooks (3 seeds) | Development / exploratory | Section 4.1 |
| `02_final_ahcd_hijja/` | Eight-seed shards, merge/statistics notebook, merged and per-shard result exports, figures | Expanded development-informed evaluation | Tables IV, VI–VIII, X, XIV, XV; Section 5.9 |
| `03_dhad_motivation/` | HSPAIN-Static vs. Laplacian replication on Dhad, with result tables | Retrospective motivation / diagnostic context | Table XVI; Section 5.7 |
| `04_dhad_repair/` | G-HSPAIN Dhad retrospective repair experiment (8 seeds), with result tables | Retrospective repair evidence | Tables VI–VIII, X, XVI |
| `05_hmbd_external/` | HMBD isolated-letter external evaluation (8 seeds), with result tables | Held-out image-level external evaluation | Tables VI–VIII, X; Section 5.8 |
| `06_ahawp_regular18/` | Earlier fold and aggregation notebook versions; original manifests | Historical Regular18 protocol, superseded for R3 | Retained for provenance; use folder 12 for R3 |
| `07_comparative_baselines/` | Six additional baselines on AHCD and HIJJA (8 seeds), seed-level results | Descriptive clean-performance reference | Table IX; Section 5.2 |
| `08_gate_sensitivity/` | Gate weight/threshold sensitivity, full validation grid, frozen test results | Validation-only sensitivity analysis | Table XIII; Figures 4–7; Section 5.4 |
| `09_computational_complexity/` | Parameter, FLOP and latency profiling | Deployment cost | Table XVII; Section 6.9 |
| `10_corrupted_input_gate/` | Beneficial/harmful interventions under corrupted inputs, raw per-seed exports | Descriptive gate diagnostics | Tables XI, XII; Section 5.3 |
| `11_supplementary_hmbd_augmix/` | Matched AugMix-LaplacianNorm-CNN baseline on HMBD (8 seeds) | Supplementary comparator, not reported in the manuscript | — |
| `12_r3_writer_disjoint/` | Executed 5 folds, executed analyses 07/08, frozen partitions, checksums, results and no-training replay scripts | R3 writer-disjoint evaluation on 18 forms, 82 writers; conditional/exploratory inference | R3 Sections 4/5 (writer-disjoint protocol and completed evaluation) |
| `docs/` | Experiment map, status, manuscript map, known discrepancies, checksums | Documentation / integrity | — |
| `LICENSE` | Repository software license | Code licensing | — |
| `CITATION.cff` | Citation metadata | Software citation | — |

The historical table-by-table and figure-by-figure map is in `docs/MANUSCRIPT_MAP.md`; use `docs/R5_MANUSCRIPT_MAP.md` for the revised manuscript. Open issues between the repository and the manuscript are listed in `docs/KNOWN_DISCREPANCIES.md`.

## Checkpoints

Trained checkpoints are not stored in Git. The previous release inventory lists archives in `docs/RELEASE_ASSETS_SHA256.csv`; live release accessibility was not checked during this integration. Historical checkpoint assets can also be recovered independently from the inventory in folder 12; every individual checkpoint is listed with its SHA-256 in `docs/CHECKPOINTS_SHA256.csv` (64 for the main evaluation, 48 for gate sensitivity, 48 for the corrupted-input analysis, 96 baseline Keras models).

## Important scientific distinctions

1. **AHCD and HIJJA** are development-informed evaluations. Their multi-seed summaries should not be presented as independent confirmatory evidence.
2. **Dhad** is a retrospective repair experiment. It is not an untouched external confirmation set.
3. **HMBD** uses a predeclared set of 28 isolated-letter folders and an image-level train/development/test split. It is **not writer-disjoint**. The reported exact paired signed-rank result is statistically inconclusive (`p = 0.125`); describe the observed effect cautiously and do not claim statistical significance.
4. **AHAWP-Regular18** is a separate 18-form writer-disjoint task. It is not a canonical 28-class task and must not be pooled with AHCD, HIJJA, HMBD, or the separate 65-form AHAWP task.

## AHAWP-Regular18 R3 status

The revised protocol `R3-grouped-v1` has five outer writer-disjoint folds and eight seeds (40 fold-seed evaluations). All 14,740 source-image hashes and the 82 writer assignments were checked; the executed Notebook 07 reports 40 complete runs and verified out-of-fold alignment. Executed Notebook 08 reports the predeclared 50,000-draw writer-cluster bootstrap conditional on the fitted models. The 18 observed forms are a separate classification task, not equivalent to a 28-class canonical dataset. The primary improvement is descriptive, not a confirmatory superiority claim.

[Folder 12](12_r3_writer_disjoint/README.md) contains the executed notebooks, frozen writer/image manifests, recorded per-seed and corruption results, analysis scripts and audit receipts. The 40 original raw fold result files and the original 07/08 output archives still need to be recovered for a full independent replay from saved predictions; historical raw Dhad/HMBD outputs and exact historical split exports also remain outstanding. The evidence is recorded and verifiable to the stated scope, not a complete archive of all original experimental artifacts.

The earlier folder 06 is retained unchanged for provenance. Do not substitute its runs or the separate 65-form AHAWP experiment for the revised R3 runs. No images or new checkpoints are redistributed here.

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

Run notebooks in the order indicated by `docs/EXPERIMENT_MAP.md`. The analyses in folders 07–10 respond to the R2 editorial comments and load trained checkpoints where noted. For AHCD/HIJJA, run the relevant shards and then the merge/statistics notebook. For Dhad and HMBD, follow the notebook's frozen protocol and preserve the saved outputs. For the revised AHAWP-Regular18 results, first use the no-training audit and, when the original output archives are recovered, replay the exact original 07/08 analysis in folder 12. No new fitting is required for this recovery.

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
- The executed R3 Notebook 07 reports all 40 fold-seed runs and required writer coverage. Distinguish the completed experiment from the outstanding raw-artifact/repository verification; do not treat fold-seed runs as 40 independent observations.

## Integrity verification

`docs/SHA256SUMS.txt` contains SHA-256 hashes for the repository files covered by the manifest. After downloading or cloning, verify the listed files with:

```bash
python scripts/verify_checksums.py
```

## Scope of this release

The public R5 tagged snapshot is the checksum-frozen package of code, protocols, manifests and available experimental evidence. The local candidate passed verification of 936 manifest-listed files before publication; a fresh checkout of the published commit should be checked with the commands above. It is not a guarantee that every experiment has been rerun from a clean environment, nor that all generated run outputs are already included. Check the status statements above and the individual notebook manifests before making claims about completion.
