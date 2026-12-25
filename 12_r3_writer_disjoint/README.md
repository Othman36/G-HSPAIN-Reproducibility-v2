# G-HSPAIN — BJML-2026-0113.R3 reproducibility materials

**Version: v3.0.0-rc2 (local, frozen review candidate; not a verified published release).**

The bundle consolidates the maximum available original evidence without training or changing the scientific protocol. It does **not** assert possession of missing predictions or a completed public repository. The separate historical archive asset contains the original AHCD/HIJJA checkpoints and result archives.

## Contents and evidence hierarchy

| Directory | Content and scope |
| --- | --- |
| `writer_disjoint/executed/` | Five executed R3 grouped-writer fold notebooks, executed Notebook 07 and Notebook 08; original protocol ZIP. |
| `writer_disjoint/frozen_protocol/` | Exact protocol ZIP contents: 14,740 images, 82 writers, 18 Regular forms, all writer roles, each writer tested once, 14,740 SHA-256 values, fixed configuration. |
| `writer_disjoint/notebook_displayed_tables/` | Tables from the executed outputs: 40 fold/seed results, gate grouping and numerical checks, pooled per-seed outcomes, corruption metrics, paired statistics, Notebook 08 primary printed result. These are display-precision tables, not raw prediction files. |
| `analysis/` | Offline audit and replay scripts. Notebook 07 and 08 code use the same analysis and parameters with a local-path adapter. Full replay needs the original fold output archives. |
| `historical_evidence/` | Original research notebooks, canonical AHCD/HIJJA raw shard CSV/JSON and merged results, independent corruption-analysis files, HMBD and Dhad notebook-output tables, historical partition-export notebooks, invariance mapping and statistical audit. |
| `provenance/` | Fresh manifest/summary/source-image hash audit; exact rational stencil recheck; HMBD decision recheck; archive inventory; status and remaining inputs. |
| `editorial/` | Truthful response for Comment 4 and conditional final-release wording, not a claim of publication. |

Do not mix the legacy Regular18 or 65-form runs with the revised R3 grouped-source-gate runs. The old repository is retained strictly for provenance. The separate AHCD/HIJJA corruption-trained gate outputs are not new primary evaluations.

## RC2: exact recorded evidence and recovery without training

The five original executed notebooks contain eight complete stdout result blocks each. RC2 preserves all 40 printed clean-metric and exact-planar certification dictionaries at their original printed precision, plus 80 original synthetic dyadic Float32/Float64 audit records. These were checked against the Notebook 07 tables. Notebook 07 also printed 40 **truncated SHA-256 prefixes** (46 hexadecimal digits each); these now anchor recovery of the original run JSONs. They are not full recovered hashes. The frozen source configuration and byte hashes are reconstructed from the provided protocol ZIP and literal notebook settings, not presented as recovered GPU-runtime manifests. The image-level partition expansion contains 73,700 image/fold membership rows (14,740 images in each of five outer folds), with no new assignment decisions.

New files: `writer_disjoint/exact_notebook_evidence/`, `analysis/extract_exact_notebook_evidence.py`, `analysis/collect_saved_outputs.py`, `analysis/test_collection_safety.py`, and `analysis/09_AHAWP_R3_RECOVER_EXISTING_OUTPUTS_NO_TRAINING.ipynb`.
The offline extraction also verifies that the five model implementation cells are identical (configuration differs only by fold index), maps source fragments to the mathematical assumptions, and records exact original audit maxima. This is a static source audit plus original logged execution evidence, not newly executed model inference. See `docs/R3_RC2_AUDIT.md` at repository root.

```bash
python analysis/extract_exact_notebook_evidence.py --output /path/to/new_evidence
python analysis/test_collection_safety.py
python analysis/collect_saved_outputs.py --inputs /path/to/saved_outputs --output /path/to/recovered_outputs
```

The collector is also supplied as standalone Notebook 09: attach the existing successful Kaggle outputs, select CPU, and run only the collector. It preserves original ZIP bytes when present, verifies all declared artifact hashes, validates run identity against the 46-digit historical prefixes and original clean/certification dictionaries, rejects conflicting files, and records missing inputs. For a complete recovery, the 07 full run hashes and the 08 input hashes are cross-checked. The original archival status is still pending until the actual files have been collected. The full statistical replay then requires no training and now matches recovered run identities to the historical displayed prefixes and stdout before replaying the 50,000-draw calculation.

## Inspect without GPU or training

From the extracted package root (Python 3.12 used for local analysis checks):
```bash
python -m pip install -r requirements-analysis.txt
python analysis/verify_package.py
python analysis/audit_available_evidence.py
python historical_evidence/provenance/check_exact_stencils.py
python historical_evidence/statistical_audit/hmbd_check.py
```
Optional: verify all 14,740 original image bytes with the authorized original archive:
```bash
python analysis/audit_available_evidence.py --images /path/to/AHAWP_REGULAR_TEST.zip --receipt /path/to/receipt.json
```
The executed local audit has already verified the original available source ZIP `AHAWP_REGULAR_TEST(2).zip` against all stored hashes, with no source images redistributed. Reported per-seed and family/severity tables have been cross-checked arithmetically. The rational stencil test verifies algebra, not Torch execution. The displayed 40/40 finite discrete audits are the original executed tests, not a new inference certification.

## Complete the raw R3 replay (no training)

1. Download the five completed fold outputs from Kaggle (the output of each exact original successful notebook version, not a newly run notebook).
2. Put the five ZIP archives or direct result-folder trees in an external directory, e.g. `/path/to/r3_folds`. For every fold the original `runs/`, `predictions/`, `partitions/`, `checkpoints/`, and `protocol_manifest.json` and all other declared artifact files must be retained.
3. Download and retain the original exported Notebook 07 and 08 ZIPs separately; these are provenance for the previously executed results.
4. Replay:
```bash
python analysis/replay_and_compare.py --inputs /path/to/r3_folds --output /path/to/r3_replay
```
This reads saved artifacts, rejects conflicts, checks all declared SHA-256 digests, requires exactly 40 complete fold/seed runs, verifies the held-out writer and sample alignment, computes the original statistics and 50,000-draw primary bootstrap, verifies frozen manifest equality, and compares the new primary result to the exact printed Notebook 08 reference. No network access, checkpoint loading or fitting is needed. The notebooks' original scientific code is retained. The path adapter and empty-input error were tested; full data-path replay has not been executed here because the raw inputs were not supplied.

If the original 07 ZIP alone is available, Notebook 08's primary analysis can be replayed from it independently:
```bash
python analysis/08_primary_bootstrap_without_training.py --inputs /path/to/07_output --output /path/to/08_replay
```
This does not replace the all-fold verification. Do not mark the result repository complete based on this step alone.

## Historical evidence

The four original frozen AHCD/HIJJA shard outputs were recovered, and the 48 clean-variant/seed records and 4,032 stress records match the merged CSVs. The supplementary archive `G_HSPAIN_R3_Historical_Raw_Archives.zip` contains the exact four shards, two original separate corruption-analysis ZIPs and two original gate-sensitivity archives (including available checkpoints). All eight manuscript sensitivity figures match the recovered original archive bytes; sensitivity notebooks and raw tables are included in historical_evidence/gate_sensitivity. Its constituent archive hashes are recorded in `provenance/historical_raw_archive_inventory.json`. Do not load untrusted PyTorch pickle checkpoints; use trusted authors' copies only.

HMBD remains statistically inconclusive at the unchanged two-sided exact signed-rank p=0.125. The historical executed notebooks and displayed tables are included; they are not substitutes for the unavailable original seed-level endpoint and result archives. Dhad remains retrospective. The historical partition exporter notebooks reconstruct deterministic partitions when given the exact original dataset snapshots; they do not train. Match the snapshots before claiming exact historical partition reproducibility.

## Stable public version

See `editorial/PUBLISH_RELEASE.md`. This archive is a checksum-frozen local release candidate. The intended repository is https://github.com/Othman36/G-HSPAIN-Reproducibility-v2 ; availability of that repository and reviewer access are not asserted. The full R3 result archives, original analysis archives and historical gaps must be resolved and checked before creating the final stable public `v3.0.0` tag. Check dataset provider terms before redistributing manifests or assets.
