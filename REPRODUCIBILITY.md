# Reproducibility and evidence hierarchy

## Evidence hierarchy

| Dataset / experiment | Role | Key limitation |
|---|---|---|
| AHCD | Development-informed evaluation | Not independent external confirmation |
| HIJJA | Development-informed evaluation | Not independent external confirmation |
| Dhad HSPAIN-Static replication | Retrospective diagnostic motivation | Informed the mechanism's development |
| Dhad G-HSPAIN repair | Retrospective repair evaluation | Must remain labelled retrospective |
| HMBD isolated-28 | Held-out external image-level evaluation | Image-level split, not writer-disjoint; exact paired test p=0.125 |
| AHAWP-Regular18 | Separate writer-disjoint exploratory task | 18 observed forms; 40 recorded R3 evaluations; conditional/exploratory inference, original raw archives pending |

## Reproduction checklist

- Record Python, PyTorch, CUDA, NumPy, pandas, SciPy, scikit-learn, Matplotlib and Pillow versions.
- Record GPU model, driver/CUDA runtime, seed, dataset version and source.
- Preserve split manifests and dataset checksums where permitted.
- Preserve per-seed outputs and paired differences.
- Preserve all notebook outputs and the generated run manifest.
- Do not overwrite completed outputs during recovery.
- Keep development, retrospective and external evidence separate.

## Dataset redistribution

Dataset images are intentionally excluded from this repository. Obtain each dataset from its original provider and follow the corresponding license, access and consent conditions. The presence of a manifest does not grant rights to redistribute the underlying images.

## R3 verification without training

Start with [the R3 candidate](12_r3_writer_disjoint/README.md). The executed notebook reports all 40 runs; the independent audit verifies 14,740 image hashes and 82 writer assignments. A full saved-result replay is available once the original Kaggle outputs are recovered. Earlier Regular18 notebooks remain historical. HMBD remains statistically inconclusive at p=0.125.

RC2 adds exact original stdout records, 80 logged synthetic audits, 40 original run-hash prefixes, and all 73,700 image-fold assignments. See [audit](docs/R3_RC2_AUDIT.md).
