# Reproducibility and evidence hierarchy

## Evidence hierarchy

| Dataset / experiment | Role | Key limitation |
|---|---|---|
| AHCD | Development-informed evaluation | Not independent external confirmation |
| HIJJA | Development-informed evaluation | Not independent external confirmation |
| Dhad HSPAIN-Static replication | Retrospective diagnostic motivation | Informed the mechanism's development |
| Dhad G-HSPAIN repair | Retrospective repair evaluation | Must remain labelled retrospective |
| HMBD isolated-28 | Held-out external image-level evaluation | Image-level split, not writer-disjoint; exact paired test p=0.125 |
| AHAWP-Regular18 | Separate writer-disjoint exploratory task | 18 observed forms; report only after all 40 fold-seed runs complete |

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
