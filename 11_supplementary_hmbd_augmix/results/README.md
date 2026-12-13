# Supplementary: matched AugMix-LaplacianNorm-CNN baseline on HMBD (not reported in the manuscript)

Notebook: `../notebooks/MATCHED_AUGMIX_LAPLACIAN_HMBD_8SEED.ipynb` (executed, 8 seeds, 672 stress evaluations).
Protocol: the predeclared 28 isolated-letter HMBD folders, image-level split 8,658 / 1,082 / 1,083 (reserved gate holdout) / 2,706 test,
split seed 42, same 84-condition stress suite and parameter budget as the anchor (1,052,948 parameters). Not writer-disjoint.

| Model (HMBD, 8 seeds) | Clean macro-F1 | Worst-family Retention-AUC |
|---|---|---|
| AugMix-LaplacianNorm-CNN (this notebook) | 0.93964 | 0.94115 |
| LaplacianNorm-CNN anchor (manuscript Table VII) | 0.93650 | 0.89390 |
| G-HSPAIN (manuscript Table VII) | 0.93777 | 0.90724 |

The G-HSPAIN and anchor rows are copied from the manuscript; the HMBD G-HSPAIN notebook is not yet in this repository,
so the comparison is descriptive and has not been checked for identical test partitions.
